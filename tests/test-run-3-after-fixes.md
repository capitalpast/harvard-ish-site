# Test run 3: corrected skill (after PR 2) against the Cite Them Right 13th edition

Date: 8 December 2026 · Access date in all examples: 8 December 2026
Skill tested: `skill/harvard-cite-them-right-aru/SKILL.md` as merged in PR 2. Authority: Pears and Shields (2025) *Cite them right*, 13th edn, Section G.
Method: (a) the same 31 sources as run 2; (b) 16 new sources that were not used to write the fixes, so the score is not just a re-check of what was tuned. Each expected result was checked against the book.

**Legend:** ✓ the skill gives the book's format · ⚠ usable, but the skill leaves a choice open or the book has no template · ✗ wrong or no template

## Score

| Set | Run 2 (before PR 2) | Run 3 (after PR 2) |
|---|---|---|
| Original 31 sources | 10 ✓ · 21 ✗ | **29 ✓ · 2 ⚠ · 0 ✗** |
| 16 new sources | – | **7 ✓ · 2 ⚠ · 7 ✗** |
| All 47 | – | **36 ✓ · 4 ⚠ · 7 ✗** |

All 7 remaining errors are source types the skill has no row for yet: niche visual and print types (G1.12, G1.13, G19.10, G19.11, G19.14, G25.3, G25.5). The fixes are below and in PR 3.

## A. The original 31 sources

All rows from run 2 now match the book (see `test-run-2-ctr13-book.md` for the full entries). The two ⚠:

| # | Source | Result | Why ⚠ |
|---|---|---|---|
| 12 | YouTube comment | Commenter (Year) 'Comment text' [YouTube comment] Day Month. Available at: URL (Accessed: date). | CTR 13 has no template for comments; the skill marks it ⚠ itself. |
| 20 | Painting seen in a gallery | van Gogh, V. (1888) *Sunflowers* [Oil on canvas]. National Gallery, London (Viewed: 8 December 2026). | The skill says to copy the author's own form of the name. That gives `van Gogh, V.`, but the book's `Beauvoir, S. de` pattern would give `Gogh, V. van`. Both are defensible; the skill should pick one for Dutch/German particles. |

Spot checks on rows that were wrong in run 2:
- #2 `pp. 436–444` (en dash) ✓
- #8 `'her' [X] 13 May.` ✓
- #11 `(jawed, 2005, 0:05)` ✓
- #25 `'Coasts' (2023) *Planet Earth III*, series 1, episode 1. BBC Studios. Available at: BBC iPlayer (Accessed: 8 December 2026).` ✓
- #28 dataset in single quotation marks, no `[Dataset]` ✓
- #31 `'Instagram egg' (2026) *Wikipedia*.` ✓

## B. 16 new sources

| # | Source | Book | Correct reference (CTR 13) | In-text | Skill result |
|---|---|---|---|---|---|
| N1 | GIF sent on WhatsApp | G19.7 | Walters, F. (2024) WhatsApp message to John Stephens, 6 June. | (Walters, 2024) | ⚠ the personal communication row fits, but the skill doesn't say that GIFs go there. A model is likely to treat a GIF as an online image. |
| N2 | Interactive chart / infographic online | G19.8 | Our World in Data (2024) *Annual CO₂ emissions* [Infographic]. Available at: https://ourworldindata.org/… (Accessed: 8 December 2026). | (Our World in Data, 2024) | ✓ via the online image template. `[Infographic]` and `[Wordcloud]` are missing from the medium list. |
| N3 | Stock image in Canva or Microsoft 365 | G19.10 | *Students in a lecture hall* (no date) [Canva stock image]. (Accessed: 8 December 2026). | (*Students in a lecture hall*, no date) | ✗ the skill demands a URL, so the output would be `[MISSING: URL]`. Stock images have none. |
| N4 | Figure adapted from an online image | G19.11 | Brown, G. (2024) *Red blood cells and why they are important* [Image]. Available at: www.humanbody.org/red-blood-cells (Accessed: 15 May 2024). Caption: *Fig. 1 Red blood cells. Adapted from Brown (2024).* | Adapted from Brown (2024) | ✗ no "Adapted from" caption, no `[Image]` label |
| N5 | Museum display board | G25.5 | *The Rosetta Stone* (no date) Display board at British Museum, London, 8 December 2026. | (*The Rosetta Stone*, no date) | ✗ no template |
| N6 | Leaflet picked up at a GP surgery | G25.3 | NHS England (no date) *Help us help you* [Leaflet]. 8 December 2026. | (NHS England, no date) | ✗ no template |
| N7 | Bible | G1.12 | King James Bible (1989) National Council of Churches. | (King James Bible, 1989, Matthew 5: 3–12) | ✗ the skill would italicise the title, but the book prints sacred-text titles **not** in italics. Chapter:verse locator is not covered. |
| N8 | Manga (writer and artist differ) | G1.13 | Arakawa, N. (artist) and Tsujimura, M. (author) (2021) *A school frozen in time* (4 vols). Kodansha USA. | (Arakawa and Tsujimura, 2021) | ✗ roles in brackets and `(n vols)` are not covered |
| N9 | Market research report (Mintel) | G9.5 | Mintel (2024) *Convenience stores – UK*. Available at: https://clients.mintel.com/ (Accessed: 8 December 2026). | (Mintel, 2024, section 3) | ✓ via the report template |
| N10 | LinkedIn post | G26.2 (by analogy) | Author (Year) 'Text of post' [LinkedIn] Day Month. Available at: URL (Accessed: date). | (Author, Year) | ✓ the book's list doesn't name LinkedIn, but the same pattern applies |
| N11 | Microsoft Copilot, private chat | G33.1 | Microsoft (2026) Copilot response to Jane Smith, 8 December. | When asked …, Copilot (Microsoft, 2026) responded … | ✓ |
| N12 | AI-generated video, shared link | G33.3d | invideo (2024) AI-generated video by Invideo AI with the prompt 'Create a 30 second video of a brown Labrador dog chasing a tennis ball', 28 May. Available at: https://ai.invideo.io/watch/fwTA2vZK3Yc (Accessed: 31 May 2024). | (invideo, 2024) | ✓ |
| N13 | Banksy graffiti (goat, Kew Bridge, 2024) | G19.14 | Banksy (2024) *Goat on a ledge* [Graffiti]. Kew Bridge, London (Viewed: 8 December 2026). | (Banksy, 2024) | ✗ no graffiti template; the artwork row would give `[Sculpture]`-style output without the `[Graffiti]` label |
| N14 | Early printed book with no publisher | G1.11 | Adam, R. (1764) *Ruins of the palace of the Emperor Diocletian at Spalatro in Dalmatia*. London: Printed for the author. | (Adam, 1764) | ⚠ the global rule allows the place, but the `Place: printing statement` form isn't shown |
| N15 | Sculpture seen in person | G19.2 | Gormley, A. (1998) *Angel of the North* [Sculpture]. Gateshead (Viewed: 8 December 2026). | (Gormley, 1998) | ✓ |
| N16 | Whole series on Netflix | G22.2a | *Stranger things* (2016) series 1. 21 Laps Entertainment. Available at: Netflix (Accessed: 8 December 2026). | (*Stranger things*, 2016) | ✓ [CHECK: production company] |

## Fixes (in PR 3)

New rows:

| Type | Template | Example |
|---|---|---|
| Early printed book (G1.11) | `Author (Year) *Title*. Place: printing statement.` | Adam, R. (1764) *Ruins of the palace of the Emperor Diocletian at Spalatro in Dalmatia*. London: Printed for the author. |
| Sacred text (G1.12) | `Title (Year) (Translator/edition). Publisher OR Available at: URL (Accessed: date).` – title **not** in italics; locator book/chapter:verse | King James Bible (1989) National Council of Churches. – in-text (King James Bible, 1989, Matthew 5: 3–12) |
| Graphic novel / manga (G1.13) | `Surname, I. (artist) and Surname, I. (author) (Year) *Title*. Translated by … (n vols). Publisher.` | Arakawa, N. (artist) and Tsujimura, M. (author) (2021) *A school frozen in time* (4 vols). Kodansha USA. |
| GIF sent to you (G19.7) | personal communication | Walters, F. (2024) WhatsApp message to John Stephens, 6 June. |
| Word cloud / infographic (G19.8) | `Creator (Year) *Title* [Infographic]/[Wordcloud]. Available at: URL (Accessed: date).` | Zarfoss, M.R. (2024) *Biodiversity and security: an ecological security infographic* [Infographic]. Available at: https://councilonstrategicrisks.org/2024/01/26/biodiversity-and-security-an-ecological-security-infographic/ (Accessed: 21 May 2024). |
| Stock image / clip art in software (G19.9–10) | `*Description* (Year or no date) [Microsoft stock image]. (Accessed: date).` | *Red and white beach umbrellas* (no date) [Microsoft stock image]. (Accessed: 16 May 2024). |
| Adapted image (G19.11) | `Creator (Year) *Title* [Image]. Available at: URL (Accessed: date).` + caption `Fig. n Description. Adapted from Creator (Year).` | Brown, G. (2024) *Red blood cells and why they are important* [Image]. Available at: www.humanbody.org/red-blood-cells (Accessed: 15 May 2024). |
| Graffiti (G19.14) | `Artist or title (Year) *Description* [Graffiti]. Location (Viewed: date).` | Banksy (2024) *Green tree* [Graffiti]. Hornsey Road, Finsbury Park, London, United Kingdom. (Viewed: 20 March 2024). |
| Poster (G19.21) | `Artist (Year) *Title* [Poster]. Location and dates of event. Dimensions.` | Chagall, M. (no date) *Le violiniste* [Poster]. 84cm × 48cm. |
| Leaflet (G25.3) | `Author (Year) *Title* [Leaflet]. Date obtained.` | Shared Interest (no date) *Make your money count* [Leaflet]. 4 June 2024. |
| Display board (G25.5) | `*Title* (Year) Display board at Venue, city, date observed.` | *Paintings of John Martin* (2017) Display board at Laing Art Gallery exhibition, Newcastle upon Tyne, 23 June 2024. |

Rule change: name particles. Follow the book's examples: French `de` goes after the initials (`Beauvoir, S. de`). A capitalised particle stays in front (`Van Dis, E.A.M.`). Otherwise copy the form the author uses (`von Ahn, L.`). Ask if unsure.
