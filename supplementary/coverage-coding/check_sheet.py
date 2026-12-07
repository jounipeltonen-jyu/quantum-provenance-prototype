"""Format check of a coding sheet against the template and the rubric.

Checks completeness and well-formedness only, never whether a rating is right:
rows and keys match the template, rating values are valid, every row has an
evidence URL and an interface, every `conditional` names its condition, note
tags are known and placed first, and archive URLs and snapshot tags agree.
Accepts comma- or semicolon-separated files (Excel in some locales) and the
second coder's workbook (.xlsx, sheet `Coding`; reference columns ignored).

Usage: python check_sheet.py SHEET.csv
"""

import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RATINGS = {
    "direct",
    "derivable",
    "conditional",
    "application_only",
    "unavailable",
    "not_applicable",
}
KNOWN_TAGS = {
    "snap-before",
    "snap-after",
    "current",
    "docs-login",
    "source-gone",
    "repo-source",
    "own-source",
    "pack-error",
    "first-party",
}
TAG = re.compile(r"\[([^\]'\"]+)\]")
KEY_COLS = ("platform", "platform_type", "technology", "attribute_id", "category", "attribute")


def read(path):
    if str(path).endswith(".xlsx"):
        from openpyxl import load_workbook

        ws = load_workbook(path, read_only=True)["Coding"]
        rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
        width = rows[0].index("note") + 1 if "note" in rows[0] else len(rows[0])
        return [dict(zip(rows[0][:width], r[:width])) for r in rows[1:] if any(r[:width])]
    text = Path(path).read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text.splitlines()[0], delimiters=",;")
    return list(csv.DictReader(text.splitlines(keepends=True), dialect=dialect))


def leading_tags(note):
    tags, rest = [], note.lstrip()
    while m := TAG.match(rest):
        tags.append(m.group(1))
        rest = rest[m.end() :].lstrip()
    return tags, rest


def main(sheet):
    template = read(HERE / "coding-sheet-template.csv")
    rows = read(sheet)
    errors, warnings = [], []

    def where(i, r):
        return f"row {i + 2} ({r.get('platform')} {r.get('attribute_id')})"

    if list(rows[0].keys()) != list(template[0].keys()):
        errors.append(f"columns differ from template: {list(rows[0].keys())}")
    if len(rows) != len(template):
        errors.append(f"{len(rows)} rows, template has {len(template)}")
    keys = [tuple(r.get(c, "").strip() for c in KEY_COLS) for r in rows]
    tkeys = [tuple(r[c] for c in KEY_COLS) for r in template]
    for k, n in Counter(keys).items():
        if n > 1:
            errors.append(f"duplicate row {k[0]} {k[3]} ({n}x)")
    for k in sorted(set(tkeys) - set(keys)):
        errors.append(f"missing row {k[0]} {k[3]}")
    for k in sorted(set(keys) - set(tkeys)):
        errors.append(f"row not in template (key columns edited?): {k[0]} {k[3]}")
    if not set(keys) ^ set(tkeys) and keys != tkeys:
        warnings.append("rows are in a different order from the template")

    coders = Counter(r.get("coder", "").strip() for r in rows)
    if len(coders) != 1 or "" in coders:
        errors.append(f"coder column not filled consistently: {dict(coders)}")

    other_tags = Counter()
    for i, r in enumerate(rows):
        rating = r.get("rating", "").strip()
        url = r.get("evidence_url", "").strip()
        note = r.get("note", "").strip()
        if rating not in RATINGS:
            errors.append(f"{where(i, r)}: rating {rating!r} not in the scale")
        if rating != r.get("rating", ""):
            warnings.append(f"{where(i, r)}: spaces around rating")
        if not url:
            errors.append(f"{where(i, r)}: no evidence_url")
        else:
            for u in re.split(r"[\s,|]+", url):
                if u and not u.startswith(("http://", "https://")):
                    errors.append(f"{where(i, r)}: evidence_url {u!r} is not a URL")
        if not r.get("interface_and_version", "").strip():
            errors.append(f"{where(i, r)}: no interface_and_version")
        if rating == "conditional" and not leading_tags(note)[1]:
            errors.append(f"{where(i, r)}: conditional without a stated condition")
        if rating in {"unavailable", "application_only"} and not note:
            warnings.append(f"{where(i, r)}: {rating} without a note")

        tags, _ = leading_tags(note)
        for t in TAG.findall(note):
            name = t.split(":")[0].strip()
            if name not in KNOWN_TAGS and not name.startswith("newer-dep"):
                other_tags[name] += 1
            if t not in tags and (name in KNOWN_TAGS or name.startswith("newer-dep")):
                warnings.append(f"{where(i, r)}: tag [{t}] not at the start of note")
        snap = {"snap-before", "snap-after"} & set(tags)
        archived = "web.archive.org" in url
        if archived and not snap:
            warnings.append(f"{where(i, r)}: archive URL without [snap-before/after]")
        if snap and not archived:
            warnings.append(f"{where(i, r)}: snapshot tag without an archive URL")
        if "repo-source" in tags and "github.com" not in url and "gitlab" not in url:
            warnings.append(f"{where(i, r)}: [repo-source] without a repository URL")
        if "docs-login" in tags and rating == "not_applicable":
            errors.append(f"{where(i, r)}: [docs-login] on a not_applicable row (C-8)")

    # Table 6 rule needs at least two applicable attributes per cell.
    applicable = Counter(
        (r["platform"], r["category"])
        for r in rows
        if r.get("rating", "").strip() in RATINGS - {"not_applicable"}
    )
    cells = {(r["platform"], r["category"]) for r in rows}
    na_cells = sorted(c for c in cells if applicable[c] < 2)

    print(f"sheet: {sheet}")
    print(f"rows: {len(rows)}; coder: {', '.join(coders)}")
    print("ratings:", dict(Counter(r.get("rating", "").strip() for r in rows).most_common()))
    tag_count = Counter(t.split(":")[0] for r in rows for t in leading_tags(r.get("note", ""))[0])
    print("leading note tags:", dict(tag_count.most_common()))
    if other_tags:
        print("tags not defined in the rubric:", dict(other_tags))
    print(
        f"Table 6 cells computable: {len(cells) - len(na_cells)} of {len(cells)}"
        + (f"; n/a (fewer than two applicable attributes): {na_cells}" if na_cells else "")
    )
    print(f"\nerrors: {len(errors)}")
    for e in errors:
        print("  E", e)
    print(f"warnings: {len(warnings)}")
    for w in warnings:
        print("  W", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
