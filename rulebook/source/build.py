"""Build the Harvard-ish rulebook (EN/DE) from its markup source into HTML, then PDF via Chromium."""
import re, sys, html, json
from pathlib import Path

LANG = {
 "en": dict(title="Harvard-ish · Rulebook 1.1", kicker="HARVARD-ISH · RULEBOOK",
   h1="Harvard references in Cite Them Right style", sub="Our own set of rules with invented examples",
   follow="Following the 13th edition of Cite Them Right (2025), as used at Anglia Ruskin University",
   ver="Version 1.1 · December 2026 · for the harvard-ish plugin {v}", contents="Contents",
   disc=[("Independent project.", "This rulebook is not affiliated with, endorsed by or reviewed by Bloomsbury Publishing, the authors of Cite Them Right, Harvard University, Anglia Ruskin University or any other university. “Harvard” names the author-date referencing style."),
         ("Our own version.", "All rules are written in our own words and arranged independently; our § numbers are our own. No text or examples from the book are reproduced: all example sources are invented, including persons, works, publishers, organisations, dates, numbers, DOIs and online addresses."),
         ("No warranty.", "For authoritative guidance, consult Cite Them Right Online or the book; the requirements of your module and university take precedence.")]),
 "de": dict(title="Harvard-ish · Regelwerk 1.1", kicker="HARVARD-ISH · REGELWERK",
   h1="Harvard-Angaben im Stil von Cite Them Right", sub="Ein eigenes Regelwerk mit erfundenen Beispielen",
   follow="Nach der 13. Auflage von Cite Them Right (2025), wie an der Anglia Ruskin University verwendet",
   ver="Version 1.1 · Dezember 2026 · für das Plugin harvard-ish {v}", contents="Inhalt",
   disc=[("Unabhängiges Projekt.", "Dieses Regelwerk steht in keiner Verbindung zu Bloomsbury Publishing, den Autorinnen und Autoren von Cite Them Right, der Harvard University, der Anglia Ruskin University oder einer anderen Hochschule und wurde von ihnen weder geprüft noch gebilligt. „Harvard“ bezeichnet den Autor-Jahr-Zitierstil."),
         ("Eigene Fassung.", "Alle Regeln sind mit eigenen Worten formuliert und eigenständig gegliedert; die §-Nummern sind unsere eigenen. Texte oder Beispiele aus dem Buch werden nicht wiedergegeben: Alle Beispielquellen sind erfunden, einschließlich Personen, Werke, Verlage, Organisationen, Daten, Nummern, DOIs und Webadressen."),
         ("Keine Gewähr.", "Maßgeblich sind Cite Them Right Online oder das Buch; die Vorgaben deines Moduls und deiner Hochschule haben Vorrang.")]),
}
EXAMPLE = {"Example", "Beispiel"}

CSS = """
@page { size: A4; margin: 18.8mm 20.4mm 14.5mm 20.4mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Liberation Serif', serif; font-size: 10.2pt; line-height: 1.47; color: #222; margin: 0; }
code { font-family: 'Liberation Mono', monospace; font-size: 8.6pt; color: #333; }
.cover { page-break-after: always; padding-top: 140pt; }
.kicker { font: bold 9pt 'Liberation Sans', sans-serif; letter-spacing: .12em; color: #7a2a3a; }
.cover h1 { font: bold 30pt/1.1 'Liberation Serif', serif; color: #7a2a3a; margin: 22pt 0 16pt; }
.cover .sub { font-size: 14pt; margin: 0 0 8pt; }
.cover .follow { margin: 0; }
.cover .ver { font: 9.5pt 'Liberation Sans', sans-serif; color: #666; margin: 28pt 0 36pt; }
.disc { border-left: 2.5pt solid #7a2a3a; padding: 2pt 0 2pt 14pt; font-size: 9pt; }
.disc p { margin: 0 0 8pt; }
.toc { page-break-after: always; }
.toc h2 { font: bold 15.3pt 'Liberation Sans', sans-serif; color: #7a2a3a; margin: 0 0 18pt; border: 0; padding: 0; }
.toc .cols { column-count: 2; column-gap: 28pt; font-size: 8.6pt; line-height: 1.3; }
.toc .part { font: bold 7.8pt 'Liberation Sans', sans-serif; color: #7a2a3a; text-transform: uppercase; letter-spacing: .06em; margin: 12pt 0 4pt; break-after: avoid; }
.toc .part:first-child { margin-top: 0; }
.toc .e { margin: 0 0 3.5pt; break-inside: avoid; }
h2 { font: bold 15pt 'Liberation Sans', sans-serif; color: #7a2a3a; border-bottom: 0.8pt solid #7a2a3a; padding-bottom: 6pt; margin: 22pt 0 10pt; break-after: avoid; }
h3 { font: bold 10.5pt 'Liberation Sans', sans-serif; margin: 12.5pt 0 5pt; break-after: avoid; }
p { margin: 0 0 3.8pt; }
section.s:has(.row) { break-inside: avoid; }
.row { display: flex; margin: 0 0 4pt; break-inside: avoid; }
.row .lab { flex: 0 0 56.6pt; font: bold 8pt 'Liberation Sans', sans-serif; color: #777 !important; padding-top: 1.5pt; }
.row .c { flex: 1; }
.row.ex .c { padding-left: 17pt; text-indent: -17pt; }
ul { margin: 0 0 5pt; padding-left: 14pt; }
li { margin: 0 0 3pt; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; line-height: 1.4; margin: 6pt 0 8pt; }
th { font: bold 8.6pt 'Liberation Sans', sans-serif; color: #7a2a3a; text-align: left; }
th, td { border-top: 0.6pt solid #ddd; border-bottom: 0.6pt solid #ddd; padding: 5pt 4pt; vertical-align: top; }
td:first-child, th:first-child { width: 31%; }
tr { break-inside: avoid; }
h3 + .row, h3 + p { break-before: avoid; }
"""

def build(lang, src, out_html, version):
    L = LANG[lang]
    lines = Path(src).read_text(encoding="utf-8").splitlines()
    body, toc = [], []
    i = 0; in_ul = False; in_tab = False
    def close():
        nonlocal in_ul, in_tab
        if in_ul: body.append("</ul>"); in_ul = False
        if in_tab: body.append("</table>"); in_tab = False
    for ln in lines:
        if not ln.strip(): continue
        if ln.startswith("## "):
            close(); t = ln[3:]; body.append(f"</section><h2>{t}</h2><section>"); toc.append(("part", t)); continue
        if ln.startswith("### "):
            close(); t = ln[4:]; body.append(f"</section><section class=\"s\"><h3>{t}</h3>"); toc.append(("e", t)); continue
        m = re.match(r"@([^:]+): ?(.*)", ln)
        if m:
            close(); lab, c = m.groups()
            cls = "row ex" if lab in EXAMPLE else "row"
            body.append(f'<div class="{cls}"><div class="lab">{lab}</div><div class="c">{c}</div></div>'); continue
        k, _, c = ln.partition(": ")
        if k == "LI":
            if in_tab: body.append("</table>"); in_tab = False
            if not in_ul: body.append("<ul>"); in_ul = True
            body.append(f"<li>{c}</li>"); continue
        if k in ("TH", "TR"):
            if in_ul: body.append("</ul>"); in_ul = False
            a, _, b = c.partition(" | ")
            if not in_tab: body.append("<table>"); in_tab = True
            tag = "th" if k == "TH" else "td"
            body.append(f"<tr><{tag}>{a.strip()}</{tag}><{tag}>{b.strip()}</{tag}></tr>"); continue
        if k == "P":
            close(); body.append(f"<p>{c}</p>"); continue
        raise ValueError(ln)
    close()
    tochtml = []
    for kind, t in toc:
        plain = re.sub(r"<[^>]+>", "", t)
        tochtml.append(f'<div class="{kind}">{plain}</div>')
    disc = "".join(f"<p><b>{a}</b> {b}</p>" for a, b in L["disc"])
    doc = f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{L['title']}</title><style>{CSS}</style></head><body>
<section class="cover"><div class="kicker">{L['kicker']}</div><h1>{L['h1']}</h1><p class="sub">{L['sub']}</p><p class="follow">{L['follow']}</p>
<p class="ver">{L['ver'].format(v=version)}</p><div class="disc">{disc}</div></section>
<section class="toc"><h2>{L['contents']}</h2><div class="cols">{''.join(tochtml)}</div></section>
<main><section>{''.join(body)}</section></main></body></html>"""
    Path(out_html).write_text(doc, encoding="utf-8")

if __name__ == "__main__":
    lang, src, out_html, version = sys.argv[1:5]
    build(lang, src, out_html, version)
