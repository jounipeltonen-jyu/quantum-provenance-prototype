"""Table 6 cells, sensitivity analysis and comparison of coding sheets.

The rule from ratings to cells and the sensitivity variants are those fixed in
rubric.md ("From ratings to Table 6"). Sheets are CSV (comma or semicolon) or
the second coder's workbook (.xlsx), as accepted by check_sheet.py.

  python coverage.py table SHEET [--out cells.csv]
      Cells under the fixed rule and every sensitivity variant, per-category
      summaries, and which cells and headline statements change.

  python coverage.py latex SHEET
      LaTeX bodies of Table 6 (fixed rule, with level symbols, values and
      per-category counts) and of the attribute-level appendix matrix.

  python coverage.py compare SHEET_A SHEET_B [--labels A B] [--log log.csv]
      Agreement between two codings of the same round (two coders), or change
      between two rounds (two cutoffs): weighted Cohen's kappa at attribute
      and cell level, unweighted kappa with not_applicable as a category,
      the same for rows that neither coder marked [own-source] or
      [pack-error], cell differences, and a log of differing rows with empty
      columns for the cause and the resolution.
"""

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_sheet import RATINGS, read  # noqa: E402

SCORE = {"direct": 3, "derivable": 2, "conditional": 1, "application_only": 0, "unavailable": 0}
CATEGORIES = ["Program", "Computer", "Compilation", "Execution", "Software"]
LEVELS = ["limited", "partial", "comprehensive"]
OFF_PACK = {"own-source", "pack-error"}

# name: (comprehensive threshold, limited threshold, alternative rule)
VARIANTS = {
    "fixed rule": (0.75, 0.40, False),
    "comprehensive 0.65": (0.65, 0.40, False),
    "comprehensive 0.85": (0.85, 0.40, False),
    "limited 0.30": (0.75, 0.30, False),
    "limited 0.50": (0.75, 0.50, False),
    "share direct/derivable": (0.75, 0.40, True),
}


def load(path):
    rows = read(path)
    bad = [r for r in rows if r.get("rating", "").strip() not in RATINGS]
    if bad:
        sys.exit(f"{path}: {len(bad)} rows without a valid rating; run check_sheet.py first")
    return {(r["platform"].strip(), r["attribute_id"].strip()): r for r in rows}


def coverage(rows, alternative=False):
    """{(platform, category): value or None (n/a)} over applicable attributes."""
    groups = defaultdict(list)
    for (platform, _), r in rows.items():
        rating = r["rating"].strip()
        if rating != "not_applicable":
            groups[(platform, r["category"].strip())].append(rating)
    cells = {}
    for platform, category in {(p, r["category"].strip()) for (p, _), r in rows.items()}:
        ratings = groups.get((platform, category), [])
        if len(ratings) < 2:
            cells[(platform, category)] = None
        elif alternative:
            cells[(platform, category)] = sum(x in ("direct", "derivable") for x in ratings) / len(
                ratings
            )
        else:
            cells[(platform, category)] = sum(SCORE[x] for x in ratings) / (3 * len(ratings))
    return cells


def level(value, comp, lim):
    if value is None:
        return "n/a"
    return "comprehensive" if value >= comp else "partial" if value >= lim else "limited"


def cells_for(rows, variant):
    comp, lim, alt = VARIANTS[variant]
    return {k: (v, level(v, comp, lim)) for k, v in coverage(rows, alt).items()}


def summary(cells):
    """Per category: level counts and mean coverage over computable cells."""
    out = {}
    for cat in CATEGORIES:
        vals = [(v, lv) for (p, c), (v, lv) in cells.items() if c == cat and v is not None]
        counts = Counter(lv for _, lv in vals)
        mean = sum(v for v, _ in vals) / len(vals) if vals else float("nan")
        out[cat] = (counts, len(vals), mean)
    return out


def headline(summ):
    """Extreme categories; ties are all named."""
    mean = {c: round(summ[c][2], 6) for c in CATEGORIES}
    share = {c: summ[c][0]["comprehensive"] / max(summ[c][1], 1) for c in CATEGORIES}

    def ext(d, f):
        best = f(d.values())
        return ", ".join(c for c in CATEGORIES if d[c] == best)

    return {
        "strongest (mean coverage)": ext(mean, max),
        "weakest (mean coverage)": ext(mean, min),
        "most comprehensive cells": ext(share, max),
        "fewest comprehensive cells": ext(share, min),
    }


def kappa(pairs, categories, weighted):
    """Cohen's kappa; linear weights over the order of `categories` if weighted."""
    pairs = list(pairs)
    if not pairs:
        return float("nan"), 0
    k, n = len(categories), len(pairs)
    idx = {c: i for i, c in enumerate(categories)}

    def w(i, j):
        if not weighted:
            return 1.0 if i == j else 0.0
        return 1.0 - abs(i - j) / (k - 1)

    obs = Counter((idx[a], idx[b]) for a, b in pairs)
    ra = Counter(idx[a] for a, _ in pairs)
    rb = Counter(idx[b] for _, b in pairs)
    po = sum(w(i, j) * c for (i, j), c in obs.items()) / n
    pe = sum(w(i, j) * ra[i] * rb[j] for i in range(k) for j in range(k)) / (n * n)
    return (1.0 if po == 1 else float("nan")) if pe == 1 else (po - pe) / (1 - pe), n


def tags(note):
    return set(re.findall(r"\[([a-z-]+)", note or ""))


def cmd_table(args):
    rows = load(args.sheet)
    base = cells_for(rows, "fixed rule")
    print(f"sheet: {args.sheet}\n")
    results = {}
    for name in VARIANTS:
        cells = cells_for(rows, name)
        results[name] = cells
        summ = summary(cells)
        print(f"== {name}")
        for cat in CATEGORIES:
            counts, n, mean = summ[cat]
            print(
                f"  {cat:12} "
                + "  ".join(f"{lv} {counts[lv]:2}" for lv in reversed(LEVELS))
                + f"  of {n:2}  mean coverage {mean:.2f}"
            )
        for key, cat in headline(summ).items():
            print(f"  {key}: {cat}")
        if name != "fixed rule":
            changed = sorted(k for k in cells if cells[k][1] != base[k][1])
            print(
                f"  cells changed from the fixed rule: {len(changed)}"
                + "".join(
                    f"\n    {p} / {c}: {base[(p, c)][1]} -> {cells[(p, c)][1]}" for p, c in changed
                )
            )
        print()
    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            wr.writerow(["platform", "category", "coverage"] + list(VARIANTS))
            for key in sorted(base):
                v = base[key][0]
                wr.writerow(
                    [*key, "" if v is None else f"{v:.3f}"] + [results[n][key][1] for n in VARIANTS]
                )
        print(f"written: {args.out}")


# Table 6 and appendix order and labels: (sheet name, Table 6 label, appendix label, aggregator)
PLATFORMS = [
    ("AQT", "AQT", "AQT", False),
    ("D-Wave", "D-Wave", "D-Wave", False),
    ("Google Quantum AI", "Google Quantum AI", "Google", False),
    ("IBM Quantum", "IBM Quantum", "IBM", False),
    ("IonQ", "IonQ", "IonQ", False),
    ("IQM Resonance", "IQM Resonance", "IQM", False),
    ("Pasqal", "Pasqal", "Pasqal", False),
    ("Quandela", "Quandela", "Quandela", False),
    ("Quantinuum", "Quantinuum", "Quantinuum", False),
    ("QuEra (Amazon Braket)", "QuEra (via Braket)", "QuEra", False),
    ("Rigetti", "Rigetti", "Rigetti", False),
    ("VTT QX", "VTT QX", "VTT QX", False),
    ("Amazon Braket", "Amazon Braket", "Braket", True),
    ("Microsoft Azure Quantum", "Microsoft Azure Quantum", "Azure", True),
    ("qBraid", "qBraid", "qBraid", True),
]
# Appendix symbols: macros defined in the manuscript preamble (fill and shading follow the score)
CODE = {
    "direct": r"\ratD",
    "derivable": r"\ratV",
    "conditional": r"\ratC",
    "application_only": r"\ratA",
    "unavailable": r"\ratU",
    "not_applicable": r"\ratN",
}
MACRO = {"comprehensive": r"\covfull", "partial": r"\covpart", "limited": r"\covnone"}
SHADE = {"comprehensive": r"\cellcolor{gray!30}", "partial": r"\cellcolor{gray!12}", "limited": ""}


def latex_table6(rows):
    cells = cells_for(rows, "fixed rule")
    names = {p for p, _ in rows}
    missing = [p for p, *_ in PLATFORMS if p not in names]
    if missing or len(names) != len(PLATFORMS):
        sys.exit(f"platform list does not match the sheet: {missing or sorted(names)}")
    out = []
    for i, (p, label, _, agg) in enumerate(PLATFORMS):
        if i == 0 or agg != PLATFORMS[i - 1][3]:
            out += [
                r"\midrule",
                r"\multicolumn{6}{l}{\textit{%s}} \\"
                % ("Cloud aggregators" if agg else "Hardware providers"),
                r"\midrule",
            ]
        tds = []
        for cat in CATEGORIES:
            v, lv = cells[(p, cat)]
            tds.append("n/a" if v is None else f"{SHADE[lv]}{MACRO[lv]}~{v:.2f}")
        out.append(f"{label} & " + " & ".join(tds) + r" \\")
    summ = summary(cells)
    out.append(r"\midrule")
    out.append(
        r"\covfull{} / \covpart{} / \covnone{} & "
        + " & ".join("/".join(str(summ[c][0][lv]) for lv in reversed(LEVELS)) for c in CATEGORIES)
        + r" \\"
    )
    out.append(r"Mean coverage & " + " & ".join(f"{summ[c][2]:.2f}" for c in CATEGORIES) + r" \\")
    return "\n".join(out)


def latex_matrix(rows):
    attrs = []
    for (_, a), r in rows.items():
        if a not in [x[0] for x in attrs]:
            attrs.append((a, r["category"].strip(), r["attribute"].strip()))
    order = {c: i for i, c in enumerate(CATEGORIES)}
    attrs.sort(key=lambda x: (order[x[1]], int(re.sub(r"\D", "", x[0]))))
    out = [
        " & ".join(
            [r"\textbf{Attribute}"] + [r"\rotatebox{90}{%s}" % lab for _, _, lab, _ in PLATFORMS]
        )
        + r" \\",
        r"\midrule",
    ]
    prev = None
    for a, cat, name in attrs:
        if cat != prev:
            if prev:
                out.append(r"\midrule")
            out.append(r"\multicolumn{%d}{l}{\textit{%s}} \\" % (len(PLATFORMS) + 1, cat))
            prev = cat
        out.append(
            f"{a} {name} & "
            + " & ".join(CODE[rows[(p, a)]["rating"].strip()] for p, *_ in PLATFORMS)
            + r" \\"
        )
    return "\n".join(out)


def cmd_latex(args):
    rows = load(args.sheet)
    print(
        "% Table 6 body (fixed rule), generated by coverage.py latex from " + Path(args.sheet).name
    )
    print(latex_table6(rows))
    print("\n% Appendix matrix body, generated by coverage.py latex from " + Path(args.sheet).name)
    print(latex_matrix(rows))


def cmd_compare(args):
    a, b = load(args.sheet_a), load(args.sheet_b)
    la, lb = args.labels
    if set(a) != set(b):
        sys.exit("the sheets do not have the same platform x attribute rows")
    keys = sorted(a)
    off_pack = {k for k in keys if (tags(a[k]["note"]) | tags(b[k]["note"])) & OFF_PACK}

    def ratings(k):
        return a[k]["rating"].strip(), b[k]["rating"].strip()

    def report(label, subset):
        both = [ratings(k) for k in subset]
        scored = [(SCORE[x], SCORE[y]) for x, y in both if "not_applicable" not in (x, y)]
        kw, nw = kappa(scored, [0, 1, 2, 3], weighted=True)
        ku, nu = kappa(both, sorted(RATINGS), weighted=False)
        exact = sum(x == y for x, y in both) / len(both) if both else float("nan")
        print(
            f"  {label}: rows {len(both)}; exact agreement {exact:.1%}; "
            f"weighted kappa (scores) {kw:.3f} over {nw}; unweighted kappa (six ratings) {ku:.3f}"
        )

    print(f"{la}: {args.sheet_a}\n{lb}: {args.sheet_b}\n\nAttribute level")
    report("all rows", keys)
    report(
        "rows without [own-source]/[pack-error] in either note",
        [k for k in keys if k not in off_pack],
    )
    print(
        f"  one sheet not_applicable, the other not: "
        f"{sum(('not_applicable' in ratings(k)) and len(set(ratings(k))) == 2 for k in keys)}"
    )
    confusion = Counter(ratings(k) for k in keys if len(set(ratings(k))) == 2)
    print(
        "  most frequent differences: "
        + "; ".join(f"{x} vs {y} {n}" for (x, y), n in confusion.most_common(6))
    )

    ca, cb = cells_for(a, "fixed rule"), cells_for(b, "fixed rule")
    pairs = [(ca[k][1], cb[k][1]) for k in ca if "n/a" not in (ca[k][1], cb[k][1])]
    kc, nc = kappa(pairs, LEVELS, weighted=True)
    diff = sorted(k for k in ca if ca[k][1] != cb[k][1])
    print(
        f"\nCell level (fixed rule)\n  weighted kappa {kc:.3f} over {nc} cells; cells differing: {len(diff)}"
    )
    for p, c in diff:
        print(f"    {p} / {c}: {la} {ca[(p, c)][1]} vs {lb} {cb[(p, c)][1]}")
    print("\nPer category (comprehensive / partial / limited)")
    sa, sb = summary(ca), summary(cb)
    for cat in CATEGORIES:
        fa = "/".join(str(sa[cat][0][lv]) for lv in reversed(LEVELS))
        fb = "/".join(str(sb[cat][0][lv]) for lv in reversed(LEVELS))
        print(f"  {cat:12} {la} {fa}  {lb} {fb}")

    if args.log:
        with open(args.log, "w", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            wr.writerow(
                [
                    "platform",
                    "attribute_id",
                    "attribute",
                    f"rating_{la}",
                    f"rating_{lb}",
                    f"note_{la}",
                    f"note_{lb}",
                    "cause",
                    "resolved_rating",
                    "rule",
                    "reason",
                ]
            )
            for k in keys:
                x, y = ratings(k)
                if x != y:
                    wr.writerow(
                        [*k, a[k]["attribute"], x, y, a[k]["note"], b[k]["note"], "", "", "", ""]
                    )
        print(f"\nwritten: {args.log} (cause: evidence | rubric | error)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("table")
    t.add_argument("sheet")
    t.add_argument("--out")
    x = sub.add_parser("latex")
    x.add_argument("sheet")
    c = sub.add_parser("compare")
    c.add_argument("sheet_a")
    c.add_argument("sheet_b")
    c.add_argument("--labels", nargs=2, default=["A", "B"])
    c.add_argument("--log")
    args = ap.parse_args(argv)
    {"table": cmd_table, "latex": cmd_latex, "compare": cmd_compare}[args.cmd](args)


if __name__ == "__main__":
    main()
