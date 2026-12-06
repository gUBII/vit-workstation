# Fin464 final report: change log

Output: `Fin464_final.md` (paste-ready text) and `Fin464_final.docx` (built with python-docx, no pandoc).
Source of truth for facts: `.bohor/uploads/Fin464 main project(1).docx`.

## Assembly

- Section order follows the docx: 1, 8, 2, 4, 5, 6, 7, 9, 10, 11, 13, References.
- Sections 1 and 2: taken from commit 65d0040 (reviewed PASS) with the reviewer nits from mission ce52bac7 applied:
  "mainly" to "such as" (1.1); "insufficient capital and excessive leverage"; "minimum" dropped from "capital requirements";
  "are meant to help"; "complies with regulatory requirements"; the 38-word sentence in 1.2 split in two;
  "compliance with reserve requirements"; "central to judging" to "an important consideration in judging";
  "Bangladesh has many banks:" made formal; "stands out more" to "is also active";
  "still differ with" to "However, ... vary with"; "limit the build-up of non-performing loans"; "This reduces profitability".
- Sections 8, 4, 5, 6, 7, 9, 10, 11, 13 and References: based on commit 06271cb, re-checked paragraph by paragraph
  against the docx and brought to the Sections 1 and 2 style (short sentences, academic register).
  Three docx points that 06271cb had dropped were restored: the AT1 point in 4.3, the "stronger position to absorb
  unexpected financial losses" sentence in 7.2, and the solo-disclosure note at the end of 7.3.
- Section 5: the drafting note "Important note: The table shows EBL's reported Tier 2 totals..." was removed.
  Its substance is kept as report text: a line at the start of 5.2 says the four components are general and do not
  all apply to EBL, and 5.3 now says EBL's disclosures do not report revaluation reserves or hybrid instruments and
  that Table 5.1 shows totals only, with no breakdown by component.
- Section 7.3: the docx line "Important: The figures in this section use EBL's 2025 solo disclosures consistently..."
  is kept as a reader-facing "Note:" with the same content.
- Citations: one in-text citation added, (Eastern Bank PLC, 2025c), on the 2025 Basel III disclosure sentence in 4.2.
  That reference was in the list but never cited. All other citations are as in 65d0040 and 06271cb.
- Charts: the docx holds six chart images (one after 6.3, five at the end of Appendix C). They are embedded in
  `Fin464_final.docx` at the same positions. The .md has no image links, because only these three files are committed.
  Paste the charts from the original docx if you use the .md.

## Author decisions applied

- a. "Keep it as 2025": the history, offshore and subsidiary paragraphs keep (Eastern Bank PLC, 2025b).
  Market Position now reads "EBL's corporate profile reports that in 2025 ..." with (Eastern Bank PLC, n.d.),
  so the year belongs to the figures, not to the source.
- b. Consolidated vs solo: Market Position (2.1) now has the sentence "This consolidated (group) figure differs from
  the 15.49% CAR in Section 6, which is a solo (bank-only) figure." Supported by the docx in three places:
  para 37 calls 14.88% "consolidated"; 7.3 says the section uses "EBL's 2025 solo disclosures" and "solo RWA" of
  BDT 397,919 million (the same RWA as Table 6.1); and the docx CAR chart is subtitled "bank-only basis".
- c. "Barisal" kept. No "Barishal" anywhere.
- d. Table 1 label "General public" changed to "General shareholders", matching the 2.1 text. The Appendix has no
  ownership table, so there were no other occurrences.

## Mechanical style fixes

- En dashes in the year range 2021 to 2025 (6.2 heading, Appendix A table title, 9.2, 11, 13) replaced with the word "to"
  to meet the zero-dash rule. The chart images keep their own titles.
- No contractions, no em or en dashes, Australian spelling (organises, specialised, analysed).

## Open points for the author

- The docx itself gives two different 2025 Tier 1 figures: BDT 45,889 million (Table 4.1, Basel III disclosure)
  and BDT 47,203 million (Table 6.1 and Appendix, five-year progression). Both are kept exactly as in the docx.
  A marker may ask about the gap.
- Sections 3 and 12 do not exist in the docx (numbering jumps 2 to 4 and 11 to 13). Numbering is kept as in the docx.
