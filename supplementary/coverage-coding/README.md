# Coverage coding of provider provenance interfaces

The instrument, data, and scripts behind the coverage analysis of the paper
(Section 5.3, Table 6, and Appendix A): how 15 quantum platforms expose 41
provenance attributes through their documented interfaces, rated by two
independent codings.

## Contents

| Path | What it is |
|---|---|
| `rubric.md` | Rating scale, decision rules, worked examples, clarifications C-1 to C-26, and the fixed rule from ratings to Table 6 cells |
| `attributes.csv` | The 41 attributes in five categories, with definitions and analogues for annealing, analog neutral-atom, and photonic platforms |
| `platforms.md` | The 15 platforms, the interfaces and versions assessed, and how sources are read as of the cutoff |
| `coding-sheet-template.csv` | One row per platform and attribute (615 rows) |
| `spot-check-rows.csv`, `blind-sample.csv` | The random rows of the evidence-pack spot check and of the blind sample |
| `evidence-pack/` | The AI-compiled evidence pack used for the second coding, with the agents' inputs ([README](evidence-pack/README.md)) |
| `round1/` | The coding with cutoff 2026-07-19: both codings, the AI coders' ratings, the review, the resolution, the consistency check, and the final ratings ([README](round1/README.md)) |
| `check_sheet.py` | Format check of a coding sheet against the template and the rubric |
| `coverage.py` | Table 6 cells and sensitivity analysis (`table`), agreement between two sheets (`compare`), and the LaTeX of Table 6 and Appendix A (`latex`; the appendix uses rating macros `\ratD` … `\ratN` defined in the manuscript preamble) |
| `make_workbook.py`, `make_blind_sample.py`, `make_review_tool.py` | Build the coding workbook from the template and the evidence pack, the blind-sample workbook, and a browser tool for reviewing or adjudicating two codings |

## Requirements

Python 3.12. `check_sheet.py` and `coverage.py` use only the standard library
(reading `.xlsx` sheets additionally needs `openpyxl`); the `make_*` scripts
need `openpyxl`.

## Repeating the coding at a later cutoff

The cutoff is a parameter of the rubric (C-22): attributes, rating rules, and
the rule from ratings to cells stay fixed, so a later round is comparable
with round 1 attribute by attribute.

1. Copy `round1/` to a new folder, for example `round2/`, and set the new
   cutoff date in `platforms.md`; read sources as of that date (C-2, C-7).
2. Each coder fills a copy of `coding-sheet-template.csv` (or a workbook from
   `make_workbook.py`) and checks it with `python check_sheet.py SHEET`.
3. Compare the codings with
   `python coverage.py compare SHEET_A SHEET_B --log log.csv`, resolve the
   differing rows, and compute the cells with
   `python coverage.py table RESOLVED --out cells.csv`.
4. Compare the new round with round 1 with
   `python coverage.py compare round1/coding-resolved.csv RESOLVED` to see
   which attributes and cells changed.

## Licence

Data and documentation in this folder are licensed under CC BY 4.0, and the
Python scripts under the MIT licence of the repository (see
`../LICENSE.md`). Excerpts in the evidence pack are short quotations from the
cited provider sources, which remain under their owners' terms.
