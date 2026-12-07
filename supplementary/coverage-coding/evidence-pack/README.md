# Evidence pack for the second coding

Compiled 2026-11-20 for the second coder and revised the same day (v2) for
rubric clarifications C-1 to C-4 and the updated `platforms.md`. **It contains
no ratings.** The coder rates every row from the rubric (`../rubric.md`),
using this pack as a reading list together with any further primary sources.

## How it was produced

- The pack was compiled by AI assistants, one isolated agent per platform.
  None of them saw the manuscript, its coverage table, the provider profiles,
  the ledger prose, or the first coder's sheet. Their inputs were only
  `inputs/attributes.csv`, `inputs/platforms.md`, `inputs/INSTRUCTIONS.md`,
  `inputs/SOURCE-RULES.md` (v2), and seed URLs extracted mechanically from the
  evidence ledgers (`inputs/seeds/`).
- The agents were told to record facts only (fields, endpoints, conditions,
  what was searched and not found) and not to use rubric vocabulary.
  `check_pack.py` checks the format and flags rubric words. No content was
  edited after the agents wrote it.
- The first coder did not open the pack until both coding sheets had been
  submitted.

## Files

- `evidence-pack.csv` (v2, used for the coding): 615 rows (15 platforms × 41
  attributes) in the template's key order, with the columns `platform,
  attribute_id, attribute, evidence_url, interface_and_version, field_or_path,
  excerpt, conditions, searched_not_found, cutoff_note,
  snapshot_dates_derived`. The last column is taken mechanically from the
  archive URLs in `evidence_url`.
- `platforms/<slug>.csv`: the same rows, one file per platform;
  `platforms/<slug>-sources.md`: every source read, with its tag, version or
  archive snapshot, and any access problems. Each ends with a "Revision
  2026-11-20" section that lists the rows changed in v2 and why.
- `evidence-pack.v1.csv` and `v1-platforms/`: the first version, kept for
  comparison.
- `inputs/`: everything the agents received.
- `archived-specs/`: identification of the Quandela Cloud OpenAPI
  specification read for the `[current]` Quandela rows.
- `check_pack.py`: format check of the pack (`python check_pack.py`).

`cutoff_note` starts with the source tags of rubric C-2 to C-4 and
`inputs/SOURCE-RULES.md`: `[snap-before]`, `[snap-after]`, `[current]`,
`[repo-source]`, `[docs-login]`, `[source-gone]`. Rows that rely only on
versioned SDK source or a versioned specification have no tag.

## Caveats

1. Many documentation pages had no Internet Archive snapshot on the cutoff
   date. `cutoff_note` says whether a row rests on a snapshot before the
   cutoff, a snapshot after it, or the current page.
2. Not publicly readable: IQM Resonance REST documentation (HTTP 401) and the
   VTT QX API documentation (sign-in); neither was read. `docs.quera.com` and
   `docs.quandela.com` did not resolve; the Pasqal raw OpenAPI returned 404
   (the rendered reference was used); the nearest AQT OpenAPI snapshot is from
   2026-10-09 (version 1.1.1).
3. Versions follow rubric C-1 and `../platforms.md` (for example
   qiskit-ibm-runtime 0.48.0, Ocean SDK 9.4.0, amazon-braket-sdk 1.124.0 for
   both Amazon Braket and QuEra). A dependency is read at the version its
   listed SDK pins, and where a package has parallel release lines, the
   highest version released before the cutoff is read.
4. An empty `excerpt` with a filled `searched_not_found` means that the agent
   found no source for the attribute, not that the attribute is absent; the
   coder decides under the rubric.
5. A spot check of 30 random rows by the second coder found the excerpt in the
   cited source in 29 rows and partly in one (`../round1/spot-check-VS.csv`).
