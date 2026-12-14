# Rulebook source

The two PDFs in `rulebook/` are built from these files, so a rule change is a text edit plus a rebuild, never a patch on the PDF.

- `rulebook-en.txt`, `regelwerk-de.txt`: the text from Part I onwards, one block per line. `## Part`, `### § n Heading`, `P:` paragraph, `@Template:`/`@Example:`/`@Note:` (German `@Vorlage:`/`@Beispiel:`/`@Hinweis:`) rows, `LI:` list item, `TH:`/`TR:` table rows with ` | ` between columns. Inline: `<i>`, `<b>`, `<code>`.
- `build.py`: turns a source file into HTML with the cover, the contents (built from the headings) and the body.
- `pdf.js`: prints the HTML to A4 with headless Chromium (Playwright) and adds the footer.

```
python3 build.py en rulebook-en.txt /tmp/en.html 1.1.19
node pdf.js /tmp/en.html ../harvard-ish-rulebook-1.1-en.pdf "Harvard-ish · Rulebook 1.1"
python3 build.py de regelwerk-de.txt /tmp/de.html 1.1.19
node pdf.js /tmp/de.html ../harvard-ish-regelwerk-1.1.pdf "Harvard-ish · Regelwerk 1.1"
```

The fourth argument of `build.py` is the plugin version shown on the cover. The fonts are Liberation Serif, Sans and Mono.
