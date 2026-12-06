# Fin464 Basel III report: natural-tone pass review notes

## Files

| File | Purpose |
|---|---|
| `fin464_original.md` | Baseline. Word-for-word transcription of `.bohor/uploads/Fin464 main project.pdf` (only PDF extraction artefacts repaired, e.g. `risk- weighted` to `risk-weighted`). |
| `fin464_basel3_humanized.md` | Revised document, ready for `pandoc fin464_basel3_humanized.md -o output.docx`. `<!-- §x -->` markers match the baseline section by section and are dropped on export. |
| `fin464_changes.md` | Tracked changes per section: ~~removed~~ and **added** words, with per-section word counts. |

## What changed

- Body text only. Headings, all tables, both formulas, table sources and the reference list are byte-identical to the baseline (checked by script).
- Edits are word swaps and phrase refinements, for example "plays an important role" to "plays a key role", "commenced its banking operations" to "began operations", "This indicates that" to "This marks", and "places pressure on" to "pushes".
- Trimming deletes repeated sentences. The main targets were the restatements of "15.49% above 12.5%" and "additional cushion to absorb potential losses", which appeared six or more times, plus generic filler sentences such as "Its financial performance and operational scale indicate its participation in several major segments".
- AU spelling: mobilising, emphasises, organised, specialised, specialisation, capitalised. No contractions and no em dashes. En dashes are kept only in year ranges (2007–2009, 2021–2025), as in the original.
- One small accuracy fix: "RWA" was used in 8.2 before it was defined, so it now reads "risk-weighted assets (RWA)" at first use.
- Two single-sentence paragraphs left behind by deletions were merged into the paragraph before them (§2.1 Islamic Banking Window, §4.3 gross vs net CET1).

## Verification results

| Check | Result |
|---|---|
| Body word count | 4,268 to 3,775 (-11.55%). Excluding the two drafting notes removed below (90 words), the prose reduction is **-9.65%**. |
| In-text citations | Checked against the unchanged reference list. Ambiguous dates now use the correct suffixes: 2014a/2014b, 2025b and n.d. |
| Figures | No new figure appears in the revised text. The only figures that disappear are the ones inside the deleted "Important:" drafting note. |
| Headings / tables / formulas / references | Identical to baseline. |
| Em dashes / contractions | 0 / 0. |
| Arithmetic re-check of Table 6.1 | All Tier 1, Tier 2 and CAR ratios recompute correctly. See data issues 1 to 4 below. |
| docx export | **Not tested.** `pandoc` is not installed on this machine. |

## Removed: drafting notes left in the PDF (please confirm)

These two paragraphs read as instructions to the writer, not report content, so they are not in the revised file. Their substance is already covered by Section 5.3 and the Table 7.1 footnote.

1. End of §5.4: "Important note: The table shows EBL's reported Tier 2 totals, not a separate breakdown of general provisions and subordinated debt for each year. Also, the outline asks you to discuss revaluation reserves and hybrid instruments, but EBL's disclosed Tier 2 composition identifies general provisions and subordinated debt. Do not imply that EBL currently uses all four components."
2. End of §7.3: "Important: The figures in this section use EBL's 2025 solo disclosures consistently. The 12.5% total requirement includes the 2.5% CCB, while the 7% CET1 requirement includes the 4.5% minimum CET1 plus the CCB."

## Citation checks

1. The Basel III framework citation now uses the reference-list author, **Basel Committee on Banking Supervision [BCBS] (2011)**.
2. The Bangladesh Bank claim cites both the BRPD circular and the accompanying Basel III guidelines: **Bangladesh Bank (2014a, 2014b)**.
3. The EBL annual-report citations now use the matching **2025b** suffix. The corporate-profile claim uses **Eastern Bank PLC (n.d.)**, which matches its reference entry.
4. Sources named without a parenthetical citation remain as textual source attributions: EBL's 2025 Annual Report (2025b), EBL's 2024 Integrated Report (2024), and Bangladesh Bank's Financial Stability Report 2025 (2025). This is unchanged because the task limits edits to surgical fixes.

## Data and technical issues (unchanged, need checking against the sources)

1. **2025 Tier 1 mismatch.** Table 4.1 and §4.3 give Tier 1 = net CET1 = **BDT 45,889 m**. Table 6.1, Appendix A and Appendix B give **BDT 47,203 m**. The 11.86% Tier 1/CET1 ratio matches 47,203 / 397,919. Using 45,889 gives **11.53%**. The likely cause is a solo vs consolidated or disclosure-date difference, but the report needs to reconcile or explain it.
2. **Tier 1 requirement with CCB.** Table 7.1 and Appendix C show the Tier 1 requirement as 6.00%, but the footnote says requirements "include the 2.5% CCB where applicable". With the CCB, the Tier 1 requirement is 8.50% (6% + 2.5% CET1 buffer). EBL is compliant either way (11.86%).
3. **RWA growth 2024 to 2025** is stated as "approximately 15.97%". (397,919 / 343,105) - 1 = 15.976%, which rounds to **15.98%**.
4. **2023 total capital:** 33,787 + 12,874 = 46,661, while the table shows 46,662. This is probably rounding in the source; noted only.
5. **Consolidated vs solo CAR.** Market Position quotes a consolidated CRAR of 14.88%; the analysis uses solo 15.49%. A short clause saying the analysis uses solo figures would stop readers seeing a contradiction.
6. **Revaluation reserves (§5.2 A).** As far as I recall, Bangladesh Bank's 2014 Basel III guidelines phased revaluation reserves out of Tier 2 during the transition. "A permitted portion may qualify as Tier 2 capital" may therefore be out of date for Bangladesh. Verify against Bangladesh Bank (2014b) before submission.
7. **Section numbering** runs 1, 8, 2, 4, 5, 6, 7, 9, 10, 11, 13 (3 and 12 missing, Methodology numbered 8). Headings were left untouched under the edit rules.
8. Table 1 says "General public" but the text says "general shareholders". Minor.
9. PDF pages 21 and 22 have no extractable text, so they probably hold charts. They are not in the Markdown and must be re-inserted before export.
