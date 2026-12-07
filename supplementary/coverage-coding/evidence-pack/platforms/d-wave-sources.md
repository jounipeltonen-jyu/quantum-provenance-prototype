# D-Wave: sources read

Platform: D-Wave (quantum annealing). Interfaces assessed: SAPI `/sapi/v2` with
version-3 resource representations (`dwave-cloud-client`), and Ocean SDK 9.4.0
(per SOURCE-RULES.md R-1; originally 9.3.0, see Revision 2026-11-20).
Verification cutoff: 2026-07-19.

## Package versions (Ocean SDK 9.4.0 pins)

- dwave-ocean-sdk 9.4.0 (PyPI upload 2026-06-18; latest stable release on or
  before 2026-07-19; next release 9.5.0 on 2026-09-15). Pins read from
  `setup.cfg` at tag `9.4.0` and from PyPI `requires_dist`:
  dimod 0.12.22, dwave-cloud-client 0.14.6, dwave-system 1.35.0,
  minorminer 0.2.22, dwave-inspector 0.5.5 (plus others not used here).
  - https://pypi.org/pypi/dwave-ocean-sdk/9.4.0/json
  - https://github.com/dwavesystems/dwave-ocean-sdk/tree/9.4.0
- The first pass read Ocean 9.3.0 (dwave-cloud-client 0.14.4, dwave-system 1.34.0,
  minorminer 0.2.21, dimod 0.12.21); those tags were kept only for diffing.

## SDK source (read at release tags)

| Repository | Tag | Commit | Files read |
|---|---|---|---|
| dwavesystems/dwave-cloud-client | 0.14.6 | 8df939441c01 | `dwave/cloud/api/models.py`, `api/resources.py`, `api/constants.py`, `computation.py`, `client/base.py`, `solver.py`, `coders.py`, `utils/http.py`, `cli.py`; `releasenotes/notes/*.yaml` (incl. `qpu-solver-graph-versioning-…`, `add-problem-data-id-to-sampleset-…`, `add-support-for-sapi-deprecation-messages-…`, `enforce-sapi-version-on-base-client-…`, `use-consistent-user-agent-…`, `adaptive-retrieve-answer-…`, `flexible-retrieve-answer-when-version-empty-…`, `explicit-solver-identity-string-format-…`, `add-qcdl-support-…`, `add-Solver.minimal_problem-…`) |
| dwavesystems/dwave-system | 1.35.0 | 74b56f7f143c | `dwave/system/composites/embedding.py`, `dwave/system/samplers/dwave_sampler.py`, `dwave/system/samplers/leap_hybrid_sampler.py`, `dwave/embedding/transforms.py`; `releasenotes/notes/*` added since 1.34.0 |
| dwavesystems/minorminer | 0.2.22 | e27ec28fcf73 | `minorminer/_minorminer.pyx`, `minorminer/__init__.py` |
| dwavesystems/dwave-inspector | 0.5.5 | f0e3514f3ca5 | `dwave/inspector/adapters.py` (grep for SAPI retrieval and `embedding_context`) |
| dwavesystems/dimod | 0.12.22 | 3ecf9cc24b63 | cloned at tag; not cited |
| dwavesystems/dwave-ocean-sdk | 9.4.0 | 359694e78d7e | `setup.cfg` |

## Documentation (Internet Archive snapshots)

| Page | Snapshot used | Note |
|---|---|---|
| SAPI REST Interface `docs.dwavequantum.com/en/latest/leap_sapi/sapi_rest.html` | https://web.archive.org/web/20260518154401/https://docs.dwavequantum.com/en/latest/leap_sapi/sapi_rest.html | [snap-before]. Closest on or before 2026-07-19 per CDX (earlier: 20260118, 20260201, 20260304). |
| Leap Service `…/leap_sapi/index.html` (problem storage, solver access) | https://web.archive.org/web/20260614071458/https://docs.dwavequantum.com/en/latest/leap_sapi/index.html | [snap-before]. Confirmed closest on or before cutoff via CDX. |
| Operation and Timing `…/quantum_research/operation_timing.html` | https://web.archive.org/web/20260714174748/https://docs.dwavequantum.com/en/latest/quantum_research/operation_timing.html | [snap-before]. Confirmed closest on or before cutoff via CDX. |
| QPU Solver Parameters `…/quantum_research/solver_parameters.html` | https://web.archive.org/web/20260712235315/https://docs.dwavequantum.com/en/latest/quantum_research/solver_parameters.html | [snap-before]. Confirmed closest on or before cutoff via CDX. |
| General QPU Solver Properties `…/quantum_research/solver_properties_all.html` | https://web.archive.org/web/20260310121745/https://docs.dwavequantum.com/en/latest/quantum_research/solver_properties_all.html | [snap-before]. Only 2026 snapshot on or before 2026-07-19 per CDX. |
| Per-QPU Solver Properties and Schedules `…/quantum_research/solver_properties_specific.html` | https://web.archive.org/web/20260614061941/https://docs.dwavequantum.com/en/latest/quantum_research/solver_properties_specific.html | [snap-before]. Closest on or before 2026-07-19 per CDX. |
| Postprocessing `…/quantum_research/postprocessing.html` | https://web.archive.org/web/20260713010648/https://docs.dwavequantum.com/en/latest/quantum_research/postprocessing.html | [snap-before]. Confirmed closest on or before cutoff via CDX. |
| Errors and Error Correction `…/quantum_research/errors.html` | https://web.archive.org/web/20260714174747/https://docs.dwavequantum.com/en/latest/quantum_research/errors.html | [snap-before]. Confirmed closest on or before cutoff via CDX. |
| Docs home `docs.dwavequantum.com/en/latest/` | https://web.archive.org/web/20260719064611/https://docs.dwavequantum.com/en/latest/ | Navigation only. |
| Quantum research index pages (`quantum_research/index.html`, `index_using.html`) | Archive snapshots from 2026 | Navigation only. |

## Documentation (current pages, no July 2026 snapshot)

- Leap Service Release Notes:
  https://docs.dwavequantum.com/projects/leap_sapi/en/latest/release_notes.html
  ([current]; CDX lists no snapshot on or before 2026-07-19; current page read on 2026-11-20; only entries dated up to
  2026-07-19 used, e.g. 2025-09-10 "Solver Identification Update", 2026-04-06
  "Solver Identification: SAPI Field Replaced", 2026-05-27 solver renaming,
  2026-06-29 Stride version 1.36, 2026-07-10 Advantage2_system4 graph change).
- Leap release notes landing page:
  https://docs.dwavequantum.com/projects/leap_sapi/en/latest/index.html
  (archive snapshot from 2025-11-24 only; current page used for navigation).

## Seed URLs and access problems

- `https://docs.dwavesys.com/docs/latest/c_leap.html`: no archive snapshot. The
  same content now lives under docs.dwavequantum.com (see above).
- `https://docs.ocean.dwavesys.com/`: last archive snapshot 2025-03-25. Not
  used; Ocean behaviour was read from source at the pinned tags instead.
- `docs.dwavequantum.com/en/latest/leap_sapi/release_notes.html` and
  `quantum_research/properties.html`: 404 (these pages do not exist).
- The Internet Archive often rate-limited requests (HTTP 429 or refused
  connections). Retries with back-off worked for every page listed above.
- Not used: the Leap dashboard (requires login) and any authenticated API calls.

## Revision 2026-11-20

Applied SOURCE-RULES.md R-1/R-1a and R-2. All 41 rows were edited in place
(same header, same order).

**R-1 (Ocean SDK 9.4.0 and its pins).** Diffs of the cited files:
- dwave-cloud-client 0.14.4 → 0.14.6: `api/resources.py`, `api/constants.py`,
  `computation.py`, `client/base.py`, `coders.py`, `utils/http.py` have no changes.
  `api/models.py` changes only `Region` (adds `_DictMixin`). `solver.py` is
  restructured: it adds `sample_problem`/`upload_problem`/`minimal_problem` on all
  solvers and a new `QCDLSolver` (problem type `qcdl`). Line numbers shifted.
- dwave-system 1.34.0 → 1.35.0: `embedding.py` changes docstrings only (no code
  change). `transforms.py` has no code change, but its lines shifted.
  `dwave_sampler.py` replaces `dwave_networkx` with `dwave.graphs`.
  `leap_hybrid_sampler.py` renames `LeapHybridNLSampler` to `StrideHybridSolver`
  and keeps the old name as an alias.
- minorminer 0.2.21 → 0.2.22: `_minorminer.pyx` is unchanged; only `__version__`
  changes.
- dimod 0.12.22 and dwave-inspector 0.5.5 (unchanged pin): not cited in content.

**R-2 (pre-cutoff snapshots).** Replaced SAPI REST 20260809044036 → 20260518154401,
General QPU Solver Properties 20260728231417 → 20260310121745, and Per-QPU Solver
Properties 20260728231422 → 20260614061941. I re-checked every excerpt and every
quoted phrase taken from these pages against the pre-cutoff versions, and all are
present. The differences between the pre- and post-cutoff texts that I found do
not affect cited content:
- SAPI REST (May vs August): the cancel-problems body text differs (May: "if the
  request body is empty, the request has no effect"; August adds a "400 for no
  list or an empty list" code). Not cited.
- General QPU Solver Properties (March vs July): the multicolor-annealing
  experimental field wording and example solver names differ. Not cited.
- Per-QPU Solver Properties (June vs July): the system order differs, June has an
  Advantage2_research1 section and no Advantage2_research2 section, and qubit and
  coupler counts differ (e.g. Advantage2_system4 has 1203 qubits in June and 1202
  in July). The cited readout-error-rate rows for Advantage2_system1/2/4 are
  present in June.

In the first pass I wrote that no SAPI REST snapshot existed between 2026-03-04
and 2026-08-09. That was wrong; the CDX query had returned empty because of rate
limiting.

R-2 tags were added at the start of `cutoff_note` in every row that uses
documentation. C4, C5 and C6 use only SDK source and have no tag.

**Changes per row**
- All rows citing SDK source (Q1, Q2, Q4, Q6, Q7, QC1, QC3, QC6, QC8, QC9, QC10, C1–C6,
  E1, E2, E6–E11, S1–S4, S6, S7): tag URLs, `interface_and_version` and line
  numbers updated to dwave-cloud-client 0.14.6, dwave-system 1.35.0 and
  minorminer 0.2.22. The evidence itself is unchanged.
- All rows citing the three re-read pages: evidence URLs replaced with the
  pre-cutoff snapshots, and `cutoff_note` rewritten with R-2 tags.
- Q3, Q5, QC2, QC4, QC5, QC7, E3, E4, E5, S5 (documentation only): evidence URLs
  and/or `cutoff_note` (R-2 tags) only.
- Q7: added that dwave-cloud-client 0.14.6 adds `QCDLSolver` (problem type `qcdl`).
  `qcdl` is not in `constants.ProblemType`, and the May SAPI REST snapshot does
  not mention it.
- QC3, QC10: added the Per-QPU page's "Working-Graph Changes" table (Solver Name,
  Deployment Date, Removed Qubits). It is present in the June snapshot and was
  missed in the first pass. QC10 `searched_not_found` now says that the table
  does not give graph_id values.
- QC8: added the Per-QPU page footnote that, since 2026-04-06, a working-graph
  update no longer changes the solver's minor version name.
- C1: excerpt updated to the dwave-system 1.35.0 docstring wording
  ("chain-break method, and").
- C6: excerpt updated to the 1.35.0 docstring wording ("edge lists").
