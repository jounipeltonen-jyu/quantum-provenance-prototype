# D-Wave: sources read

Platform: D-Wave (quantum annealing). Interfaces assessed: SAPI `/sapi/v2` with
version-3 resource representations (`dwave-cloud-client`), and Ocean SDK 9.3.0.
Verification cutoff: 2026-07-19.

## Package versions (Ocean SDK 9.3.0 pins)

- dwave-ocean-sdk 9.3.0 (PyPI upload 2026-01-22). Pins read from
  `setup.cfg` at tag `9.3.0` and from PyPI `requires_dist`:
  dimod 0.12.21, dwave-cloud-client 0.14.4, dwave-system 1.34.0,
  minorminer 0.2.21, dwave-inspector 0.5.5 (plus others not used here).
  - https://pypi.org/pypi/dwave-ocean-sdk/9.3.0/json
  - https://github.com/dwavesystems/dwave-ocean-sdk/tree/9.3.0
- Note: PyPI shows that Ocean 9.4.0 (2026-06-18), dwave-cloud-client 0.14.5/0.14.6
  (2026-06-15/16) and dwave-system 1.35.0 (2026-06-17) were released before the
  cutoff. Per `platforms.md`, only Ocean 9.3.0 and its pinned versions were read.

## SDK source (read at release tags)

| Repository | Tag | Commit | Files read |
|---|---|---|---|
| dwavesystems/dwave-cloud-client | 0.14.4 | 31758c8c0651 | `dwave/cloud/api/models.py`, `api/resources.py`, `api/constants.py`, `computation.py`, `client/base.py`, `solver.py`, `coders.py`, `utils/http.py`, `cli.py`; `releasenotes/notes/*.yaml` (incl. `qpu-solver-graph-versioning-…`, `add-problem-data-id-to-sampleset-…`, `add-support-for-sapi-deprecation-messages-…`, `enforce-sapi-version-on-base-client-…`, `use-consistent-user-agent-…`, `adaptive-retrieve-answer-…`, `flexible-retrieve-answer-when-version-empty-…`, `explicit-solver-identity-string-format-…`) |
| dwavesystems/dwave-system | 1.34.0 | 47a633bc3839 | `dwave/system/composites/embedding.py`, `dwave/system/samplers/dwave_sampler.py`, `dwave/system/samplers/leap_hybrid_sampler.py`, `dwave/embedding/transforms.py` |
| dwavesystems/minorminer | 0.2.21 | e59ec94bf56c | `minorminer/_minorminer.pyx`, `minorminer/__init__.py` |
| dwavesystems/dwave-inspector | 0.5.5 | f0e3514f3ca5 | `dwave/inspector/adapters.py` (grep for SAPI retrieval and `embedding_context`) |
| dwavesystems/dimod | 0.12.21 | 4e7fbcda046b | cloned at tag; not cited |
| dwavesystems/dwave-ocean-sdk | 9.3.0 | db86901fd4b1 | `setup.cfg` |

## Documentation (Internet Archive snapshots)

| Page | Snapshot used | Note |
|---|---|---|
| SAPI REST Interface `docs.dwavequantum.com/en/latest/leap_sapi/sapi_rest.html` | https://web.archive.org/web/20260809044036/https://docs.dwavequantum.com/en/latest/leap_sapi/sapi_rest.html | No snapshot between 2026-03-04 and 2026-08-09; 20260809 is the closest to the cutoff. Also read the 20260304075351 snapshot; endpoint and field text are the same in both (August adds only a 415 row to the HTTP codes table). |
| Leap Service `…/leap_sapi/index.html` (problem storage, solver access) | https://web.archive.org/web/20260614071458/https://docs.dwavequantum.com/en/latest/leap_sapi/index.html | |
| Operation and Timing `…/quantum_research/operation_timing.html` | https://web.archive.org/web/20260714174748/https://docs.dwavequantum.com/en/latest/quantum_research/operation_timing.html | |
| QPU Solver Parameters `…/quantum_research/solver_parameters.html` | https://web.archive.org/web/20260712235315/https://docs.dwavequantum.com/en/latest/quantum_research/solver_parameters.html | |
| General QPU Solver Properties `…/quantum_research/solver_properties_all.html` | https://web.archive.org/web/20260728231417/https://docs.dwavequantum.com/en/latest/quantum_research/solver_properties_all.html | The archive returned 20260728 as the closest snapshot to 20260719. |
| Per-QPU Solver Properties and Schedules `…/quantum_research/solver_properties_specific.html` | https://web.archive.org/web/20260728231422/https://docs.dwavequantum.com/en/latest/quantum_research/solver_properties_specific.html | The archive returned 20260728 as the closest snapshot to 20260719. |
| Postprocessing `…/quantum_research/postprocessing.html` | https://web.archive.org/web/20260713010648/https://docs.dwavequantum.com/en/latest/quantum_research/postprocessing.html | |
| Errors and Error Correction `…/quantum_research/errors.html` | https://web.archive.org/web/20260714174747/https://docs.dwavequantum.com/en/latest/quantum_research/errors.html | |
| Docs home `docs.dwavequantum.com/en/latest/` | https://web.archive.org/web/20260719064611/https://docs.dwavequantum.com/en/latest/ | Navigation only. |
| Quantum research index pages (`quantum_research/index.html`, `index_using.html`) | Archive snapshots from 2026 | Navigation only. |

## Documentation (current pages, no July 2026 snapshot)

- Leap Service Release Notes:
  https://docs.dwavequantum.com/projects/leap_sapi/en/latest/release_notes.html
  (no archive snapshot; current page read on 2026-11-20; only entries dated up to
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
