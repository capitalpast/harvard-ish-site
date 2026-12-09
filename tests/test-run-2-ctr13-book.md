# Test run 2: `harvard-cite-them-right-aru` skill against the Cite Them Right 13th edition

Date: 8 December 2026 · Access date used in all examples: 8 December 2026
Authority: Pears, R. and Shields, G. (2025) *Cite them right: the essential referencing guide*. 13th edn. Bloomsbury Academic (the PDF in project files). Section numbers below (G1.1 etc.) refer to that book. Cite Them Right Online was updated to the 13th edition on 31 July 2025 ([CTR About](https://www.citethemrightonline.com/about)).
This report replaces the German first run (`testlauf-2026-12-08.md`). Several fixes proposed there were wrong and are corrected here.

**Legend for "current skill":** ✓ the skill as it is today gives the book's format · ✗ the skill gives a wrong format or has no template

## Summary

- The same 31 sources were run again, and every expected result was checked against the book. **The current skill gets 10 right and 21 wrong or missing.** Of the 21, 9 are format errors (mostly page ranges, timestamps and social media punctuation) and 12 are missing templates.
- **9 rules in SKILL.md contradict the book.** They affect every reference list, so they matter more than the missing templates:
  1. Page ranges use an **en dash** (`pp. 90–99`), not a hyphen (F, p. 34).
  2. Timestamps are **minutes:seconds** (`(TED, 2024, 15:50)`), not `10.12` (E, G22).
  3. Social media posts have **no full stop after the platform**: `[X] 25 June.` (G26.2).
  4. In a chapter reference, a **comma follows (eds)**: `in E.L. Zurbriggen and R. Capdevila (eds), *The Palgrave handbook …*` (G1.6).
  5. A TV episode needs the **production company** and, when streamed, `Available at: Netflix (Accessed: …)`. The book also writes lower-case `series 1, episode 4` (G22.1b, G22.2b).
  6. For a standard, the **number and title go together in italics** (G17.1).
  7. A research dataset has its **title in single quotation marks and no [Dataset] label** (G17.3). Only map datasets use `[Dataset]` (G18.4).
  8. The book allows `no date` **or** `n.d.` (E, p. 30). The skill forbids `n.d.`; it should prefer `no date` and drop the ban.
  9. Press release: `'Title', Day Month [Press release]` – title in quotation marks, label after the date (G2.9). Found while applying the fixes.
- **Now covered by the book, but missing from the skill:**
  - wikis, Reddit/Discord, whole social media profiles and image posts
  - artworks (gallery, online, digital) and exhibitions
  - archives, maps, music streaming and radio
  - films at the cinema, preprints and repositories, books in other languages
  - AI-generated images, code, music and video
- **Still not covered by the book:** comments on posts or videos (YouTube, Instagram) remain ⚠ and need a house decision.
- **Audience is English:** the output labels in SKILL.md are German (`Quelltyp`, `Prüfen`). Change them to `Source type` and `Check`, and make English the default language for explanations.

## Results

| # | Source | Book | Correct reference (CTR 13) | In-text | Current skill |
|---|---|---|---|---|---|
| 1 | Book | G1.1 | Kahneman, D. (2011) *Thinking, fast and slow*. Allen Lane. | (Kahneman, 2011, p. 20) | ✓ |
| 2 | Journal article, DOI, 3 authors | G2.1 | LeCun, Y., Bengio, Y. and Hinton, G. (2015) 'Deep learning', *Nature*, 521(7553), pp. 436–444. Available at: https://doi.org/10.1038/nature14539 | (LeCun, Bengio and Hinton, 2015) | ✗ hyphen in page range |
| 3 | Legacy input `Kahneman, D., 2011. Thinking, Fast and Slow. London: Allen Lane.` | F | corrected to #1 | – | ✓ |
| 4 | Book in German | G1.8 | Habermas, J. (1962) *Strukturwandel der Öffentlichkeit: Untersuchungen zu einer Kategorie der bürgerlichen Gesellschaft*. Luchterhand. | (Habermas, 1962) | ✗ no rule; the sentence-case rule would lower-case German nouns. Book: "give the title exactly as shown in the book". |
| 5 | International organisation report, DOI | G9.2 | Intergovernmental Panel on Climate Change (2023) *Climate change 2023: synthesis report*. Available at: https://doi.org/10.59327/IPCC/AR6-9789291691647 | first: Intergovernmental Panel on Climate Change (IPCC, 2023); then (IPCC, 2023) | ✓ (editors may be left out, as in the book's examples) |
| 6 | Act of Parliament | G10.5 | *Online Safety Act 2023*, c. 50. Available at: https://www.legislation.gov.uk/ukpga/2023/50 (Accessed: 8 December 2026). | (Online Safety Act 2023) | ✓ |
| 7 | Preprint (arXiv), 8 authors | G8.4 | Vaswani, A. *et al.* (2017) 'Attention is all you need' [Version 7, 2 August 2023]. Available at: https://doi.org/10.48550/arXiv.1706.03762 | (Vaswani *et al.*, 2017) | ✗ no template. [CHECK: version] |
| 8 | X post (Sam Altman, "her") | G26.2 | Altman, S. (2024) 'her' [X] 13 May. Available at: https://x.com/sama/status/1790075827666796666 (Accessed: 8 December 2026). | (Altman, 2024) | ✗ adds a full stop after `[X]` |
| 9 | Instagram post with text (world_record_egg) | G26.2 | world_record_egg (2019) 'Let's set a world record together and get the most liked post on Instagram' [Instagram] 4 January. Available at: https://www.instagram.com/p/BsOGulcndj-/ (Accessed: 8 December 2026). | (world_record_egg, 2019) | ✗ full stop after the platform; no guidance on long captions. [CHECK: URL] |
| 10 | TikTok video (420doggface208) | G26.2 | 420doggface208 (2020) 'Skateboarding to "Dreams" by Fleetwood Mac' [TikTok] 25 September. Available at: https://www.tiktok.com/@420doggface208/video/6876424179084709126 (Accessed: 8 December 2026). | (420doggface208, 2020) | ✗ full stop after the platform. [CHECK: date] |
| 11 | YouTube video | G22.4 | jawed (2005) *Me at the zoo*. 23 April. Available at: https://www.youtube.com/watch?v=jNQXAC9IVRw (Accessed: 8 December 2026). | (jawed, 2005, 0:05) | ✗ timestamp format (`0.05`) |
| 12 | YouTube comment | – | ⚠ by analogy with G26.2: Commenter (Year) 'Comment text' [YouTube comment] Day Month. Available at: URL of comment (Accessed: date). | (Commenter, Year) | ✗ no template (the book has none either) |
| 13 | Reddit post | G26.2 | Author (Year) 'Post title', *r/AskHistorians* [Reddit] Day Month. Available at: URL (Accessed: date). | (Author, Year) | ✗ no template |
| 14 | Whole profile | G26.1 | University of Canberra (2024) [Facebook]. Available at: https://www.facebook.com/UniversityOfCanberra/ (Accessed: 6 June 2024). | (University of Canberra, 2024) | ✗ no template |
| 15 | ChatGPT, private chat | G33.1 | OpenAI (2026) ChatGPT response to Jane Smith, 8 December. | When prompted by the author to define …, ChatGPT (OpenAI, 2026) responded … | ✓ |
| 16 | Claude, share link | G33.3a | Anthropic (2026) AI-generated text by Claude with prompt 'Summarise the changes in the 13th edition of Cite Them Right', 8 December. Available at: https://claude.ai/share/… (Accessed: 8 December 2026). | (Anthropic, 2026) | ✓ (pattern exists; add a Claude example) |
| 17 | AI image you made, shared link | G33.3e | OpenAI (2026) AI-generated image by ChatGPT with prompt 'A watercolour hedgehog reading a referencing guide', 8 December. Available at: share URL (Accessed: 8 December 2026). Caption: *Figure 1 AI image created by OpenAI (2026).* | (OpenAI, 2026) | ✗ only text is covered; code, music, video and images are missing |
| 18 | AI image found online | G33.2 | Shutterstock AI (2023) *Photo portrait of humanoid white tiger hybrid* [Digital art]. Available at: https://www.shutterstock.com/image-generated/photo-portrait-humanoid-white-tiger-hybrid-2278820629 (Accessed: 8 December 2026). | (Shutterstock AI, 2023) | ✓ |
| 19 | Historical photo online (Library of Congress) | G19.6b | Lange, D. (1936) *Migrant agricultural worker's family* [Photograph]. Available at: https://www.loc.gov/pictures/item/2017762903/ (Accessed: 8 December 2026). | (Lange, 1936) | ✓ |
| 20 | Painting seen in a gallery | G19.2 | Gogh, V. van (1888) *Sunflowers* [Oil on canvas]. National Gallery, London (Viewed: 8 December 2026). | (van Gogh, 1888) | ✗ no template. [CHECK: name particle; the book has both "Beauvoir, S. de" and "von Ahn, L."] |
| 21 | Painting online | G19.3 | Eardley, J. (1963) *Catterline in winter* [Oil on canvas]. Available at: URL (Accessed: 8 December 2026). | (Eardley, 1963) | ✗ no template |
| 22 | Figure in a book | G19.5 | Strong, R. (1990) *Lost treasures of Britain*. Viking. | (Strong, 1990, p. 62, Fig. 12) | ✓ (add the figure number to the skill's example) |
| 23 | Film at the cinema | G22.3a | *Oppenheimer* (2023) Directed by C. Nolan. [Feature film]. Universal Pictures. | (*Oppenheimer*, 2023) | ✗ no cinema template |
| 24 | Film streamed | G22.3b | *Oppenheimer* (2023) Directed by C. Nolan. Available at: Amazon Prime (Accessed: 8 December 2026). | (*Oppenheimer*, 2023) | ✓ |
| 25 | TV episode on BBC iPlayer | G22.2b | 'Coasts' (2023) *Planet Earth III*, series 1, episode 1. BBC Studios. Available at: BBC iPlayer (Accessed: 8 December 2026). | ('Coasts', 2023) | ✗ production company and Available at are missing. [CHECK: production company] |
| 26 | Podcast episode | G21.2 | Koenig, S. (2014) *Serial: season 1, episode 1: The alibi* [Podcast]. 3 October. Available at: https://serialpodcast.org/season-one/1/the-alibi (Accessed: 8 December 2026). | (Koenig, 2014, 12:30) | ✗ timestamp format only; the reference itself is ✓ |
| 27 | Song on Spotify | G21.3 | Fleetwood Mac (1977) 'Dreams', *Rumours*. Available at: Spotify (Accessed: 8 December 2026). | (Fleetwood Mac, 1977) | ✗ no template |
| 28 | Dataset (Zenodo) | G17.3 | [MISSING: author] (2025) 'Data for Friedlingstein et al. (2025), "Trends in sources and sinks of carbon dioxide over the past 65 years"'. Available at: https://zenodo.org/records/16367993 (Accessed: 8 December 2026). | – | ✗ the skill's draft template uses italics + [Dataset] |
| 29 | Archive manuscript, no author | G28.1 | *Great Domesday* (1086) Exchequer: Domesday Book, E 31/2. The National Archives, Kew. | (*Great Domesday*, 1086) | ✗ no template. [CHECK: reference] |
| 30 | Online map | G18.2 | Google (2026) *Anglia Ruskin University, Cambridge*. Available at: https://www.google.co.uk/maps (Accessed: 8 December 2026). | (Google, 2026) | ✗ no template |
| 31 | Wikipedia | G24.7 | 'Instagram egg' (2026) *Wikipedia*. Available at: https://en.wikipedia.org/wiki/Instagram_egg (Accessed: 8 December 2026). | ('Instagram egg', 2026, para. 1) | ✗ no template (my first-run proposal with an italic title was wrong) |

Metadata sources for the test items: [IPCC](https://www.ipcc.ch/report/ar6/syr/resources/how-to-cite-this-report/), [Library of Congress](https://www.loc.gov/pictures/item/2017762903/), [Zenodo](https://zenodo.org/records/16367993), [Wikipedia](https://en.wikipedia.org/wiki/Instagram_egg), [Gizmodo (Altman post)](https://gizmodo.com/scarlett-johansson-openai-sam-altman-chatgpt-sky-1851489592/3), [Know Your Meme (TikTok)](https://knowyourmeme.com/memes/420doggface208s-dreams-skateboarding-video). Items marked [CHECK] were not fully verified online.

## Other differences between SKILL.md and the book

| Topic | SKILL.md now | Book (13th edn) |
|---|---|---|
| Place of publication | never | omit, but may be given "if it is significant", e.g. early printed books (F) |
| Statutory instrument | `*Title 2013*, SI 2013/2996.` | `*Title 2024* (SI 626/2024). Available at: URL (Accessed: date).` (G10.6) |
| Software and apps | `(version 3.0.21)`, title in sentence case | `(Version 2023.0.0)`; the app/program title keeps initial capitals (G23.2–3) |
| Recorded lecture in a VLE | general VLE template | `Brown, T. (2024) 'Title' [Recorded lecture]. ENG1145: *BEng*. Durham University. 21 March. Available at: URL (Accessed: date).` (G7.2) |
| Live lecture | marked ⚠ | confirmed: `May, P. (2024) 'Banking regulation' [Lecture]. BUS316: *BSc Economics*. Northumbria University. 21 February.` (G7.1). Remove the ⚠ |
| Ebook without pages | not covered | location in the citation: `(Richards, 2023, 67%)` (G1.3) |
| Dictionary entry | `Online edn.` | book example: `(Online ed.)` (G1.6). The book is inconsistent here, so keep `edn` and note it |
| Corporate author abbreviation | `(The Open University (OU), 2024)` | name in full on first use, then the abbreviation: `(UNFCCC, 2014, paras. 3–9)` (E) |
| Social media author | not specified | "Use the name they have used" (G24.6). Personal names are inverted (`Robinson, N.`); handles stay as written (`urbanstoriesyt`) (G26.2) |
| Image post vs text post | one template | image or video as a visual → G19.6b: `stanitsa_dance (2021) *Cossack dance ensemble* [Instagram]. Available at: …` (italics, no day/month). Text post → G26.2 (quotation marks, day/month) |
| URLs | full URL | may be shortened "as long as the route remains clear" (F) |
| Name changes | not covered | use the author's current preferred name (E) |

## Fixes for SKILL.md (applied in the pull request)

**Global rules**
1. Pages: `p. 5`, `pp. 397–415` (en dash, numbers not elided). Change every example in the skill.
2. Timestamps in citations: `(TED, 2024, 15:50)`, `(Today, 2024, 08:40)`. Replace `10.12`.
3. No date: prefer `no date`; `n.d.` is also accepted by CTR 13. Remove "never n.d." and the matching legacy-check item.
4. Place of publication: omit, unless it is significant (early printed books with no publisher).
5. Titles: sentence case in the reference list, except periodicals (G2). **Books in other languages: give the title exactly as shown in the book (G1.8).**
6. Social media authors: use the name as displayed; invert personal names; keep handles exactly as written.
7. Output labels in English: `**Source type:**`, `**Reference list:**`, `**In-text:**`, `**Check:**`. Explanations in English by default, or in the user's language if they write in another one.

**Corrected rows**
| Type | Template | Example |
|---|---|---|
| Chapter in edited book | `Surname, I. (Year) 'Chapter', in I. Surname (ed.), *Book*. Publisher, pp. x–y.` | Cole, E.R. (2023) 'Beyond identity: intersectionality and power', in E.L. Zurbriggen and R. Capdevila (eds), *The Palgrave handbook of power, gender, and psychology*. Palgrave Macmillan, pp. 29–42. |
| Standard | `Organisation (Year) *Number: title*. Available at: URL (Accessed: date).` | British Standards Institution (2021) *BS EN IEC 60068-2-13:2021: Environmental testing. Tests. Test M: Low air pressure*. Available at: https://knowledge.bsigroup.com/ (Accessed: 30 June 2024). |
| Statutory instrument | `*Title Year* (SI number/year). Available at: …` | *Insolvency Proceedings (Monetary Limits) (Amendment) Order 2024* (SI 626/2024). Available at: https://www.legislation.gov.uk/uksi/2024/626/contents/ (Accessed: 17 May 2024). |
| Dataset (G17.3) | `Author/Org (Year) 'Title of data'. Available at: DOI or URL (Accessed: date).` | National Cancer Institute (2021) 'Surveillance Epidemiology and End Results (SEER) Data 1973–2024'. Available at: https://seer.cancer.gov/mortality/ (Accessed: 14 May 2024). |
| Social media post (G26.2) | `Author (Year) 'Text or description' [Platform] Day Month. Available at: URL (Accessed: date).` | Robinson, N. (2023) 'Is it me or is the news world spinning faster these days?' [X] 25 June. Available at: https://twitter.com/bbcnickrobinson/status/1672870705334034433 (Accessed: 17 May 2024). |
| TV episode, broadcast (G22.1b) | `'Episode' (Year) *Series*, season n, episode n. Channel. Day Month, time.` | 'Flanders' ladder' (2024) *The Simpsons*, season 29, episode 21. Channel 4. 20 May, 18:30. |
| TV episode, streamed (G22.2b) | `'Episode' (Year) *Series*, series n, episode n. Production company. Available at: Service (Accessed: date).` | 'The eightfold fence' (2024) *Shogun*, series 1, episode 4. DNA Films. Available at: Disney+ (Accessed: 5 May 2024). |

**New rows**
| Type | Template | Example |
|---|---|---|
| Book in another language (G1.8) | `Surname, I. (Year) *Title exactly as shown*. Publisher.` | Beauvoir, S. de (1966) *Les belles images*. Gallimard. |
| Preprint/repository article (G8.4) | `Surname, I. (Year) 'Title' [Version]. Available at: DOI or URL (Accessed: date if URL).` | Hanusa, C.R.H. and Vergo, E. (2024) 'Applying the iterative development process: the creation of fractal emergence' [Version 1 May 2024]. Available at: https://doi.org/10.48550/arXiv.2405.04544 |
| Article in press (G2.2) | `… *Journal* (in press). Available at: DOI (Accessed: date).` | Le Breton-Miller, I. and Miller, D. (2024) 'A multi-level model of family enterprise corruption', *Journal of Family Business Strategy* (in press). Available at: https://doi.org/10.1016/j.jfbs.2024.100620 (Accessed: 6 May 2024). |
| Wiki (G24.7) | `'Article' (Year) *Wiki name*. Available at: URL (Accessed: date).` | 'Thomas Telford' (2024) *Wikipedia*. Available at: http://en.wikipedia.org/wiki/Thomas_Telford (Accessed: 2 June 2024). |
| Whole social media site (G26.1) | `Author (Year) [Platform]. Available at: URL (Accessed: date).` | University of Canberra (2024) [Facebook]. Available at: https://www.facebook.com/UniversityOfCanberra/ (Accessed: 6 June 2024). |
| Post in a community (Reddit, Discord) (G26.2) | `Author (Year) 'Post', *Community* [Platform] Day Month. Available at: …` | Caro from France (2024) 'Falloir', *Learning language hub # French* [Discord] 20 May, 17:00. Available at: https://discord.com/channels/1088315836885905481/1088315839024988209 (Accessed: 21 May 2024). |
| Image or video in social media (G19.6b) | `Creator (Year) *Title/description* [Platform]. Available at: URL (Accessed: date).` | stanitsa_dance (2021) *Cossack dance ensemble* [Instagram]. Available at: https://www.instagram.com/p/COI_slphWJ_/ (Accessed: 13 June 2024). |
| ⚠ Comment on a post/video (not in CTR 13) | `Commenter (Year) 'Comment text' [Platform comment] Day Month. Available at: URL (Accessed: date).` | – |
| Artwork seen in person (G19.2) | `Artist (Year) *Title* [Medium]. Location (Viewed: date).` | Martin, J. (1817) *The bard* [Painting]. Laing Art Gallery, Newcastle upon Tyne (Viewed: 21 February 2024). |
| Artwork online (G19.3) | `Artist (Year) *Title* [Medium]. Available at: URL (Accessed: date).` | Dalí, S. (1958) *Madonna* [Oil on canvas]. Available at: http://www.oxfordartonline.com (Accessed: 9 June 2024). |
| Digital art/NFT (G19.4) | `Artist (Year) *Title* [Digital art]. Available at: URL (Accessed: date).` | Ludy, S. (2021) *Sky Lapis* [Digital art]. Available at: https://www.saraludy.com/skylapis (Accessed: 6 June 2024). |
| Exhibition (G19.1a) | `*Title* (Year) [Exhibition]. Venue, city. Dates.` | *Andy Warhol now* (2020–2021) [Exhibition]. Museum Ludwig, Koln, Germany. 12 December 2020–13 June 2021. |
| Installation (G19.1b) | `Artist (Year) *Title* [Installation]. Gallery (Viewed: date).` | Emin, T. (1999) *My bed* [Installation]. Tate Gallery, London (Viewed: 31 October 2000). |
| Manuscript, author known (G28.1) | `Author (Year) *Title*, Date. Collection and reference. Archive.` | Newton, W. (1785) *Letter to William Ord*, 23 June. Ord Manuscripts 324 E11/4, Northumberland Archives, Woodhorn. |
| Manuscript, no author (G28.1) | `*Title* (Year) Collection, reference. Archive.` | *Fenham journal* (1795) Ord Manuscripts, 324 E12, Northumberland Archives, Woodhorn. |
| Manuscript, digital collection (G28.3) | `… Available at: name of digital collection (Accessed: date).` | *Consultation at Greenwich* (1561) 1 May. Calendar of State Papers, Domestic Series, Elizabeth I, vol. 17(1), p. 175. Document Ref.: SP 12/17 f.1. Available at: State Papers Online (Accessed: 6 June 2024). |
| Printed map (G18.1) | `Corporate author (Year) *Title*, sheet n, scale. Publisher (Series).` | Ordnance Survey (1988) *Cheviot Hills and Kielder Forest area*, sheet 80, 1:50,000. Ordnance Survey (Landranger series). |
| Online map (G18.2) | `Publisher (Year) *Map section*, tile, scale. Available at: URL (Accessed: date).` | Ordnance Survey (2024) *Tiddenfoot Lake*, Tile sp92sw, 1:10,000. Available at: https://digimap.edina.ac.uk/ (Accessed: 5 July 2024). |
| Music streaming (G21.3) | `Artist (Year) 'Track', *Album*. Available at: Service (Accessed: date).` | Swift, T. (2023) 'Shake it off', *1989 (Taylor's version)*. Available at: Spotify (Accessed: 14 August 2024). |
| Radio (G21.1) | `*Programme* (Year) Channel, Day Month[, time]. Available at: URL (Accessed: date).` | *Political thinking with Nick Robinson* (2023) BBC Radio 4, 18 November. Available at: https://www.bbc.co.uk/programmes/m001slfd (Accessed: 12 May 2024). |
| Film at the cinema (G22.3a) | `*Title* (Year) Directed by I. Surname. [Feature film]. Distributor.` | *Hoard* (2023) Directed by L. Carmoon. [Feature film]. Erebus Pictures. |
| Audiobook (G1.4) | `Author (Year) *Title*. Available at: URL (Accessed: date).` + timestamp in the citation | James, L. (2017) *Odd girl out: an autistic woman in a neurotypical world*. Available at: https://www.audible.co.uk/ (Accessed: 18 June 2024). |
| AI-generated image/code/music/video (G33.3b–e) | `Company (Year) AI-generated [image/code/music/video] by Tool with prompt '…', Day Month. Available at: URL (Accessed: date).` | Hotpot AI (2024) AI-generated image by Hotpot AI art generator with prompt 'Draw a beach with white sand, turquoise sea and blue sky', 23 May. Available at: https://hotpot.ai/s/share/8/8-7ItMroYssXBnEzm (Accessed: 31 May 2024). |
| AI, Claude example | as G33.1 / G33.3a | Anthropic (2026) Claude response to Jane Smith, 8 December. |

**Remove the ⚠ marks** from: live lecture (G7.1), dataset (now G17.3), standard (G17.1), statutory instrument (G10.6) and paper in proceedings (G3.2). The book confirms all five formats; update the rows as shown above.

**Add to the legacy check:** `Available through:`, and a warning that `library.aru.ac.uk/referencing/harvard.htm` still shows old ARU Harvard map examples.

## Still open after reading the book

- Comments on YouTube, Instagram and similar posts: no CTR template. Use the ⚠ row above or ask the tutor.
- Name particles (`Gogh, V. van` or `van Gogh, V.`): the book has both patterns (`Beauvoir, S. de`, `von Ahn, L.`, `Van Dis, E.A.M.`). Recommendation: follow the person's own usage, and be consistent.
- Corporate author abbreviation in the reference list: one book example uses square brackets (`National Institute for Health and Care Excellence [NICE] (2024)`). Not a general rule; leave as is.
