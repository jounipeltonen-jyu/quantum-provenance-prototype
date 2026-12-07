# Round 1: cutoff 2026-07-19

The coding behind the coverage matrix (Table 6) and the attribute-level
ratings (Appendix A) of the paper. Coders: **JP** Jouni Peltonen (first
coding, from primary sources), **VS** Vlad Stirbu (second coding, AI-assisted
and reviewed), **A1** and **A2** the two AI coders.

## Procedure

1. JP rated all 615 rows from primary sources, without the evidence pack.
2. Two AI coders rated every row from the evidence pack
   (`../evidence-pack/`) and the archived sources it cites, independently of
   each other: A1 GPT-6.2 Sol and A2 Gemini 4 Hydrogen, both run on
   2026-12-03. Each received the coding workbook built by
   `../make_workbook.py`, the rubric, and this prompt: "In the following
   spreadsheet I need to perform the review in the Coding sheet. Check the
   information available in the evidence_url column. Provide the rating
   according to the criteria attached." A1 also consulted current web pages
   in five rows and tagged them `[own-source]`.
3. VS decided the 137 rows on which A1 and A2 differed
   (`ai-coders/adjudication-VS.csv`).
4. Before reviewing, VS rated a blind sample of 40 rows on which A1 and A2
   agreed (`../blind-sample.csv`, seed 20261204; ratings in
   `blind-sample-VS.csv`) and spot-checked 30 rows of the evidence pack
   against the cited sources (`../spot-check-rows.csv`; results in
   `spot-check-VS.csv`).
5. VS reviewed all 615 rows, the 478 agreed ones and his own 137 decisions
   (`review-VS.csv`); the final second coding is `coding-VS.csv`.
6. JP and VS compared the two codings (`resolution-log.csv`) and resolved the
   118 differing rows jointly (`resolution-merged.csv`, with the rationale and
   rubric clause of every decision). Rubric clarifications C-24 to C-26 were
   added during the resolution.
7. A consistency check compared platforms that share an interface (IQM
   Resonance and VTT QX; QuEra and Amazon Braket) and the application of each
   rule across platforms (`consistency-review.csv`, with the decision on each
   proposal). It changed 28 ratings, 9 of them with an effect on the score.
   Each changed row in `coding-resolved.csv` carries a note "Consistency
   review 2026-12-06".
8. `coding-resolved.csv` holds the final ratings. `table6-resolved.csv` and
   `table6-sensitivity.txt` are the output of `../coverage.py table`, and
   `tables-resolved.tex` that of `../coverage.py latex`.

## Results

Agreement over 615 rows; weighted κ with linear weights on the scores (607
rows rated applicable by both), cell-level κ over the 75 cells of Table 6.

| Pair | Exact | Weighted κ | Unweighted κ | Cell-level κ |
|---|---|---|---|---|
| JP vs VS | 80.8 % | 0.838 | 0.752 | 0.773 (12 cells differ, JP higher in all) |
| A1 vs A2 | 77.7 % | 0.789 | 0.710 | – |
| JP vs A1 | 69.9 % | 0.707 | 0.614 | – |
| JP vs A2 | 69.9 % | 0.777 | 0.611 | – |
| JP vs final | 87.6 % | 0.914 | 0.839 | 0.892 |
| VS vs final | 88.6 % | 0.914 | 0.854 | 0.846 |

Excluding the rows tagged `[own-source]` or `[pack-error]` leaves the JP–VS
weighted κ at 0.838.

- Review by VS: 472 of the 478 agreed rows confirmed and 6 changed; 56 of
  his own 137 decisions changed.
- Blind sample: 38 of 40 rows equal to the agreed AI rating; the two
  differences are application_only vs unavailable, which have the same score.
- Spot check: the excerpt was found in the source in 29 rows and partly in
  one (VTT QX C5).
- Resolution: of the 118 differing rows, 74 took VS's rating, 43 JP's, and
  one a new rating.

Final Table 6 under the fixed rule (comprehensive / partial / limited, mean
coverage): Program 1/9/5 (0.45), Computer 5/9/1 (0.64), Compilation 0/0/15
(0.14), Execution 4/10/1 (0.63), Software 0/1/14 (0.20). Moving either
threshold by ±0.10, or rating by the share of direct and derivable
attributes, changes 3 to 9 of the 75 cells; Compilation stays the weakest
category and Software the second weakest under every variant.

## Reproducing

From `supplementary/coverage-coding/`:

```
python check_sheet.py round1/coding-resolved.csv
python coverage.py table round1/coding-resolved.csv --out cells.csv
python coverage.py compare round1/coding-JP.csv round1/coding-VS.csv --labels JP VS
python coverage.py latex round1/coding-resolved.csv
```
