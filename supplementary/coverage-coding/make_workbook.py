"""Build the second coder's workbook from the template and the evidence pack.

Sheet `Coding` holds the template columns (rating chosen from a list;
evidence_url and interface_and_version pre-filled from the pack; the pack's
source tags pre-filled in note) followed by read-only reference columns: the
attribute definition for the row's technology and the pack's evidence. No
ratings are pre-filled. Also: `Start here`, `Spot check`, `Rubric summary`,
`Progress`.

Usage: python make_workbook.py EVIDENCE_PACK.csv OUT.xlsx [CODER]
"""

import csv
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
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
ANALOGUE = {
    "annealing": "analogue_annealing",
    "neutral_atom_analog": "analogue_analog_neutral_atom",
    "photonic": "analogue_photonic",
}
GREY = PatternFill("solid", fgColor="EEEEEE")
YELLOW = PatternFill("solid", fgColor="FFF2CC")
HEAD = Font(bold=True)
WRAP = Alignment(wrap_text=True, vertical="top")

START = [
    "Second coding of the provider coverage matrix (Table 6)",
    "",
    "1. Read 'Rubric summary' once (10 minutes). The full rubric is rubric.md; it wins if the two differ.",
    "2. In 'Coding', go row by row. Columns A-K are yours; columns L onwards are the evidence pack (reference only).",
    "3. Choose the rating from the drop-down in column H. Nothing is pre-rated.",
    "4. evidence_url (I) and interface_and_version (J) are pre-filled from the pack. Keep them if you rated from the pack.",
    "5. note (K) starts with the pack's source tags. Delete tags that your rating does not rely on; then write a short reason.",
    "   'conditional' needs the condition in the note (which devices, plan, opt-in, retention window, ...).",
    "6. Yellow rows: the pack found no excerpt. Check the platform's sources yourself, rate, put the URL in I, and start the note with [own-source].",
    "   If the pack is wrong for a row, rate from what you found and start the note with [pack-error].",
    "7. Spot check: column S says 'yes' on 30 rows. For those, fill in sheet 'Spot check': is the excerpt in the source, does the field exist in that version?",
    "8. 'Progress' shows how many rows are rated per platform.",
    "9. Do not open Table 6 or the manuscript's coverage text; do not discuss ratings with Jouni until both sheets are in.",
    "   Rubric questions are welcome: ask in writing; answers are added to the rubric for both coders.",
    "10. When ready, save and return this workbook (xlsx). The format check reads it directly.",
]

SUMMARY = [
    (
        "Question for every row",
        "Can an authorized user obtain this attribute for a COMPLETED job through a documented provider interface (as of 2026-07-19)?",
    ),
    (
        "direct (3)",
        "Returned as a field or artifact linked to the job or its device, for completed jobs generally.",
    ),
    (
        "derivable (2)",
        "Not returned as such, but computable deterministically from retrievable fields, a documented query filter (C-20), or a value fixed by the versioned specification (C-14).",
    ),
    (
        "conditional (1)",
        "Only for some devices or routes, opt-in, a higher plan, a short or retrieval-triggered retention window (C-16, C-21), or a documented 'unknown' value (C-20). Name the condition.",
    ),
    (
        "application_only (0)",
        "Exists only in the submitting program or local SDK (e.g. a local transpiler seed); not retrievable afterwards.",
    ),
    (
        "unavailable (0)",
        "Applicable but not obtainable, or the sources do not show that it is. When in doubt, the lower rating (rule 4).",
    ),
    (
        "not_applicable",
        "Neither the attribute nor its analogue for the technology exists (column L gives the analogue).",
    ),
    ("", ""),
    (
        "Device data (rule 2)",
        "QC1-QC9: device resource counts as direct. QC10 and S1 (C-13): linked to the job = direct; queryable by date = conditional; current only = unavailable.",
    ),
    (
        "Interfaces (C-10)",
        "API, SDK or generated client: rate the best documented one. An SDK value counts only if it is fetched from the provider for the completed job.",
    ),
    (
        "Derivation (rule 3, C-15)",
        "Deterministic only: e.g. shots from one result per shot; program attributes from a stored program in a publicly specified format. No fidelity from an error of a different definition.",
    ),
    (
        "Field meaning (C-18)",
        "A suggestive field name is not enough; a schema description, docstring or code must establish the meaning.",
    ),
    (
        "Aggregators",
        "Rate the common interface: direct only if returned for its providers in a common field; some providers only = conditional (name them).",
    ),
    (
        "QC9 operator (C-11)",
        "An operator implied only by which service you called does not count: unavailable, tag [first-party].",
    ),
    (
        "S3 API version (C-12)",
        "direct if recorded with the job or selected in every documented request (path or header); only some endpoints versioned = conditional.",
    ),
    (
        "Retention (C-16, C-21)",
        "Window < 30 days or triggered by retrieval = conditional; >= 30 days or unlimited = direct. Applies to every value the expiring resource serves. Name the window.",
    ),
    (
        "S7 availability (C-17)",
        "direct only if availability is indicated for values in general; an indicator for some values = conditional.",
    ),
    ("", ""),
    (
        "Sources (C-1 to C-9, C-19)",
        "Package: latest stable release on or before 2026-07-19. Unversioned pages: archive snapshot [snap-before]/[snap-after], else [current]. Repo docs at tag: [repo-source]. Login-only docs that would decide the row: [docs-login] (C-8). Gone: [source-gone]. Other official public sources are allowed.",
    ),
    (
        "Tags in note",
        "Source tags first, then [own-source] / [pack-error] / [first-party], then the reason.",
    ),
]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main(pack_path, out, coder="VS"):
    template = read_csv(HERE / "coding-sheet-template.csv")
    attrs = {a["id"]: a for a in read_csv(HERE / "attributes.csv")}
    pack = {(r["platform"], r["attribute_id"]): r for r in read_csv(pack_path)}
    spot = {(r["platform"], r["attribute_id"]) for r in read_csv(HERE / "spot-check-rows.csv")}
    cols = list(template[0].keys())
    ref = [
        "definition_for_this_technology",
        "pack_sources",
        "pack_field_or_path",
        "pack_excerpt",
        "pack_conditions",
        "pack_searched_not_found",
        "pack_cutoff_note",
        "spot_check",
    ]

    wb = Workbook()
    ws = wb.active
    ws.title = "Start here"
    for i, line in enumerate(START, 1):
        ws.cell(i, 1, line).font = HEAD if i == 1 else Font()
    ws.column_dimensions["A"].width = 140

    ws = wb.create_sheet("Coding")
    ws.append(cols + ref)
    for c in ws[1]:
        c.font = HEAD
        if c.column > len(cols):
            c.fill = GREY
    for t in template:
        key = (t["platform"], t["attribute_id"])
        p = pack[key]
        a = attrs[t["attribute_id"]]
        defin = a["definition_gate_model"]
        analogue = a.get(ANALOGUE.get(t["technology"], ""), "")
        if analogue and analogue != "same":
            defin = f"{analogue} (analogue; gate model: {defin})"
        tags = " ".join(dict.fromkeys(re.findall(r"\[[a-z-]+\]", p["cutoff_note"])))
        urls = [u.rstrip(").,;") for u in re.findall(r"https?://[^\s|]+", p["evidence_url"])]
        row = dict(
            t,
            coder=coder,
            evidence_url=" | ".join(dict.fromkeys(urls)),
            interface_and_version=p["interface_and_version"],
            note=(tags + " ") if tags else "",
        )
        ws.append(
            [row[c] for c in cols]
            + [
                defin,
                p["evidence_url"],
                p["field_or_path"],
                p["excerpt"],
                p["conditions"],
                p["searched_not_found"],
                p["cutoff_note"],
                "yes" if key in spot else "",
            ]
        )
        r = ws.max_row
        for c in ws[r]:
            c.alignment = WRAP
            if c.column > len(cols):
                c.fill = YELLOW if not p["excerpt"].strip() else GREY
    n = ws.max_row
    widths = [5, 18, 10, 12, 6, 11, 22, 16, 40, 30, 50, 35, 40, 45, 50, 40, 40, 40, 8]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    ws.freeze_panes = "H2"
    ws.auto_filter.ref = f"A1:{ws.cell(1, len(cols) + len(ref)).column_letter}{n}"
    dv = DataValidation(
        type="list",
        formula1='"' + ",".join(RATINGS) + '"',
        allow_blank=True,
        showErrorMessage=True,
        error="Choose a rating from the list.",
    )
    ws.add_data_validation(dv)
    dv.add(f"H2:H{n}")
    ws.conditional_formatting.add(
        f"H2:H{n}", FormulaRule(formula=["LEN($H2)=0"], fill=PatternFill("solid", fgColor="F4CCCC"))
    )
    ws.conditional_formatting.add(
        f"K2:K{n}",
        FormulaRule(
            formula=['AND($H2="conditional",LEN(TRIM($K2))<4)'],
            fill=PatternFill("solid", fgColor="F9CB9C"),
        ),
    )

    ws = wb.create_sheet("Spot check")
    sc_cols = [
        "platform",
        "attribute_id",
        "excerpt_matches_source",
        "field_or_path_exists_at_cutoff_version",
        "note",
        "pack_evidence_url",
        "pack_excerpt",
    ]
    ws.append(sc_cols)
    for c in ws[1]:
        c.font = HEAD
    for r in read_csv(HERE / "spot-check-rows.csv"):
        p = pack[(r["platform"], r["attribute_id"])]
        ws.append([r["platform"], r["attribute_id"], "", "", "", p["evidence_url"], p["excerpt"]])
        for c in ws[ws.max_row]:
            c.alignment = WRAP
    yn = DataValidation(type="list", formula1='"yes,no,partly"', allow_blank=True)
    ws.add_data_validation(yn)
    yn.add(f"C2:D{ws.max_row}")
    for col, w in zip("ABCDEFG", [18, 8, 14, 14, 40, 50, 60]):
        ws.column_dimensions[col].width = w

    ws = wb.create_sheet("Rubric summary")
    for k, v in SUMMARY:
        ws.append([k, v])
        ws.cell(ws.max_row, 1).font = HEAD
        ws.cell(ws.max_row, 2).alignment = WRAP
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 120

    ws = wb.create_sheet("Progress")
    ws.append(["platform", "rated", "of", "conditional without reason"])
    for c in ws[1]:
        c.font = HEAD
    for plat in dict.fromkeys(t["platform"] for t in template):
        r = ws.max_row + 1
        ws.append(
            [
                plat,
                f'=COUNTIFS(Coding!B:B,A{r},Coding!H:H,"?*")',
                f"=COUNTIF(Coding!B:B,A{r})",
                f'=SUMPRODUCT((Coding!B$2:B${n}=A{r})*(Coding!H$2:H${n}="conditional")*(LEN(TRIM(Coding!K$2:K${n}))<4))',
            ]
        )
    r = ws.max_row
    ws.append(["total", f"=SUM(B2:B{r})", f"=SUM(C2:C{r})", f"=SUM(D2:D{r})"])
    ws.column_dimensions["A"].width = 26
    wb.active = wb["Start here"]
    wb.save(out)
    print(f"written: {out} ({n - 1} rows)")


if __name__ == "__main__":
    main(*sys.argv[1:])
