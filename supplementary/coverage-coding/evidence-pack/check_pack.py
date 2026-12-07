"""Validate per-platform evidence CSVs and merge them into one pack (format checks only)."""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = [
    "platform",
    "attribute_id",
    "attribute",
    "evidence_url",
    "interface_and_version",
    "field_or_path",
    "excerpt",
    "conditions",
    "searched_not_found",
    "cutoff_note",
]
SLUGS = {
    "aqt": "AQT",
    "d-wave": "D-Wave",
    "google-quantum-ai": "Google Quantum AI",
    "ibm-quantum": "IBM Quantum",
    "ionq": "IonQ",
    "iqm": "IQM Resonance",
    "pasqal": "Pasqal",
    "quandela": "Quandela",
    "quantinuum": "Quantinuum",
    "quera": "QuEra (Amazon Braket)",
    "rigetti": "Rigetti",
    "vtt-qx": "VTT QX",
    "amazon-braket": "Amazon Braket",
    "azure-quantum": "Microsoft Azure Quantum",
    "qbraid": "qBraid",
}
# Rubric/Table-6 vocabulary that must not appear outside verbatim excerpts.
RATING_WORDS = re.compile(
    r"\b(derivable|conditional|application_only|not_applicable|unavailable|comprehensive|"
    r"partial(?:ly)? (?:covered|coverage)|limited coverage|rated|rating|score)\b",
    re.I,
)

TAGS = re.compile(r"\[(snap-before|snap-after|current|repo-source|docs-login|source-gone)\]")
SNAPSHOT = re.compile(r"web\.archive\.org/web/(\d{8})")

attr_ids = [r["id"] for r in csv.DictReader(open(ROOT / "inputs/attributes.csv"))]


def snapshot_dates(row):
    """Mechanically derived from evidence_url; not part of the agents' evidence."""
    dates = sorted(set(SNAPSHOT.findall(row.get("evidence_url") or "")))
    return " | ".join(
        f"{d[:4]}-{d[4:6]}-{d[6:]}" + (" (after cutoff)" if d > "20260719" else "") for d in dates
    )


def check(slug):
    path = ROOT / "platforms" / f"{slug}.csv"
    problems, warnings = [], []
    if not path.exists():
        return None, ["missing file"], []
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    with open(path, newline="", encoding="utf-8") as f:
        header = next(csv.reader(f))
    if header != HEADER:
        problems.append(f"header mismatch: {header}")
    ids = [r.get("attribute_id") for r in rows]
    if ids != attr_ids:
        problems.append(f"attribute ids/order mismatch ({len(rows)} rows)")
    for r in rows:
        if r.get("platform") != SLUGS[slug]:
            problems.append(f"{r.get('attribute_id')}: platform '{r.get('platform')}'")
        if not (r.get("evidence_url") or r.get("searched_not_found")):
            problems.append(f"{r.get('attribute_id')}: no evidence_url and no searched_not_found")
        for col in HEADER:
            if col in ("excerpt", "attribute"):
                continue
            m = RATING_WORDS.search(r.get(col) or "")
            if m:
                warnings.append(f"{r.get('attribute_id')}.{col}: '{m.group(0)}'")
        if SNAPSHOT.search(r.get("evidence_url") or "") and not TAGS.search(
            r.get("cutoff_note") or ""
        ):
            warnings.append(
                f"{r.get('attribute_id')}: archive URL but no source tag in cutoff_note"
            )
    if not (ROOT / "platforms" / f"{slug}-sources.md").exists():
        problems.append("missing sources.md")
    return rows, problems, warnings


def main():
    merged, ok = [], True
    for slug in SLUGS:
        rows, problems, warnings = check(slug)
        status = "OK" if not problems else "FAIL"
        ok &= not problems
        print(f"{slug:20s} {status}  rows={len(rows) if rows else 0}  warnings={len(warnings)}")
        for p in problems:
            print(f"    problem: {p}")
        for w in warnings:
            print(f"    vocab:   {w}")
        if rows:
            merged.extend(rows)
    if "--merge" in sys.argv and ok:
        with open(ROOT / "evidence-pack.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(
                f, fieldnames=HEADER + ["snapshot_dates_derived"], quoting=csv.QUOTE_ALL
            )
            w.writeheader()
            w.writerows({**r, "snapshot_dates_derived": snapshot_dates(r)} for r in merged)
        print(f"merged {len(merged)} rows -> evidence-pack.csv")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
