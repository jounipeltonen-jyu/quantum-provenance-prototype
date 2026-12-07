"""Draw a blind sample of agreed rows and build a rating workbook without
the other coders' ratings, to measure how much reviewing pre-filled ratings
anchors the reviewer.

The sample is drawn with a fixed seed from the rows on which both sides
agree. The workbook shows the attribute definition and the evidence pack
only (no ratings, no notes). The sample is written to blind-sample.csv.

Usage: python make_blind_sample.py MERGED.csv PACK.xlsx OUT.xlsx [N] [SEED]
"""

import csv
import random
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).resolve().parent
RATINGS = [
    "direct",
    "derivable",
    "conditional",
    "application_only",
    "unavailable",
    "not_applicable",
]
START = [
    "Blind sample: rate 40 rows yourself before reviewing the agents' ratings",
    "",
    "Why: in the review you see the agents' ratings. These 40 ratings, made without seeing them,",
    "show whether your later confirmations reflect your own judgement. Do this before opening the",
    "review tool, and do not look at the agent workbooks for these rows.",
    "",
    "For each row in sheet 'Rate', read left to right:",
    "  B  Question: what must be obtainable for a completed job.",
    "  C  What the evidence pack found: where the value exists and under which conditions.",
    "  D  Searched, not found: what the pack looked for and did not find.",
    "  E  Field or endpoint, F  quote from the source, G  sources (open them if B-F do not settle it).",
    "Then choose the rating in H (drop-down) and write one sentence of reason in I.",
    "",
    "Ratings (rubric.md has the full rules):",
    "  direct            returned by the provider for the completed job",
    "  derivable         computable exactly from what the provider returns",
    "  conditional       only for some devices, plans or settings, or only for a short time",
    "                    (name the condition in I)",
    "  application_only  exists only in the user's own program or computer, not at the provider",
    "  unavailable       not obtainable, or the sources do not show that it is",
    "  not_applicable    does not exist for this kind of hardware",
    "When unsure, choose the lower rating and say why.",
    "",
    "Return this workbook when done (about one hour).",
]


def main(merged, pack_path, out, n=40, seed=20261204):
    n, seed = int(n), int(seed)
    with open(merged, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    agreed = sorted(
        (r["platform"], r["attribute_id"]) for r in rows if r["agent1_rating"] == r["agent2_rating"]
    )
    sample = sorted(random.Random(seed).sample(agreed, n))
    defs = {(r["platform"], r["attribute_id"]): r for r in rows}

    ws_rows = list(load_workbook(pack_path, read_only=True)["Coding"].iter_rows(values_only=True))
    head = [str(h) for h in ws_rows[0]]
    pack = {
        (d["platform"], d["attribute_id"]): d
        for d in (dict(zip(head, ["" if v is None else str(v) for v in r])) for r in ws_rows[1:])
    }

    wb = Workbook()
    ws = wb.active
    ws.title = "Start here"
    for i, line in enumerate(START, 1):
        ws.cell(i, 1, line).font = Font(bold=(i == 1))
    ws.column_dimensions["A"].width = 110

    ws = wb.create_sheet("Rate")
    cols = [
        "Platform",
        "Question (attribute and definition)",
        "What the evidence pack found",
        "Searched, not found",
        "Field or endpoint",
        "Quote from the source",
        "Sources",
        "Your rating",
        "Your reason",
        "Other source you used (optional)",
    ]
    ws.append(cols)
    for c in ws[1]:
        c.font = Font(bold=True)
    for key in sample:
        p = pack[key]
        question = (
            f"{p['attribute']} ({p['category']}, {p['attribute_id']}): "
            f"{p['definition_for_this_technology']}"
        )
        ws.append(
            [
                p["platform"],
                question,
                p["pack_conditions"],
                p["pack_searched_not_found"],
                p["pack_field_or_path"],
                p["pack_excerpt"],
                p["pack_sources"].replace(" | ", "\n"),
                "",
                "",
                "",
            ]
        )
        for c in ws[ws.max_row]:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if c.column in (8, 9):
                c.fill = PatternFill("solid", fgColor="FFF2CC")
        assert defs[key]["agent1_rating"]
    dv = DataValidation(type="list", formula1='"' + ",".join(RATINGS) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{ws.max_row}")
    for i, w in enumerate([14, 38, 55, 40, 30, 35, 45, 18, 40, 25], 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    ws.freeze_panes = "C2"
    wb.active = wb["Start here"]
    wb.save(out)

    with open(HERE / "blind-sample.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["platform", "attribute_id", "seed", "population"])
        for key in sample:
            w.writerow([*key, seed, f"{len(agreed)} agreed rows"])
    print(f"written: {out} and blind-sample.csv ({n} of {len(agreed)} agreed rows, seed {seed})")


if __name__ == "__main__":
    main(*sys.argv[1:])
