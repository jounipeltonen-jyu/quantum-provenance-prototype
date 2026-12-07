# IBM Quantum — sources read

Platform: IBM Quantum. Interfaces: Qiskit Runtime REST API 2026-04-15; Qiskit IBM Runtime 0.47.0; Qiskit SDK 2.5.0. Cutoff: 2026-07-19.

## REST API
- OpenAPI spec, Internet Archive snapshot **2026-06-12**: https://web.archive.org/web/20260612134407/https://quantum.cloud.ibm.com/api/openapi.json (`info.version` 0.46.3; `IBM-API-Version` parameter default/example `2026-04-15`). This is the latest capture before the cutoff. The other 2026 capture is from 2026-03-07. For comparison only, the current spec (`info.version` 0.57.2, "IBM Quantum Compute Service API") has the same 26 paths. It was not used for evidence.
- REST overview page, snapshot 2026-06-26: https://web.archive.org/web/20260626152429/https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest
- Jobs tag page, snapshot 2026-04-22: https://web.archive.org/web/20260422232659/https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest/tags/jobs. Used only to locate the openapi.json and changelog links.
- REST changelog, snapshot 2026-05-14: https://web.archive.org/web/20260514233109/https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest/changelog. Its latest entry is 2026-03-15.
- REST changelog, current page: https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest/changelog. Read for the 2026-04-15 entry because no July 2026 snapshot exists.
- Error code registry, snapshot 2026-06-26: https://web.archive.org/web/20260626152429/https://quantum.cloud.ibm.com/docs/en/errors

## SDK source (release tags)
- qiskit-ibm-runtime **0.47.0** (tag `0.47.0`, released 2026-05-12): https://github.com/Qiskit/qiskit-ibm-runtime/tree/0.47.0. Files read:
  - `qiskit_ibm_runtime/base_runtime_job.py` and `runtime_job_v2.py`
  - `qiskit_runtime_service.py`, `ibm_backend.py` and `base_primitive.py`
  - `session.py` and `api/session.py`
  - `api/rest/base.py`, `api/rest/runtime.py`, `api/rest/program_job.py` and `api/rest/cloud_backend.py`
  - `options/*.py`, `utils/json.py`, `execution_span/*.py` and `results/quantum_program.py`
  - `test/integration/test_estimator_v2.py`
  - `release-notes/0.32.0.rst`, `0.43.0.rst`, `0.44.0.rst`, `0.45.0.rst`, `0.46.0.rst` and `0.47.0.rst`
- Qiskit SDK **2.5.0** (tag `2.5.0`, released 2026-07-02): https://github.com/Qiskit/qiskit/tree/2.5.0. Files read:
  - `qiskit/circuit/quantumcircuit.py`
  - `qiskit/qpy/interface.py` and `qiskit/qpy/__init__.py`
  - `qiskit/transpiler/preset_passmanagers/generate_preset_pass_manager.py`
  - `qiskit/passmanager/base_tasks.py`
  - The `releasenotes/notes/2.5/` file list
- PyPI release dates checked with https://pypi.org/pypi/qiskit-ibm-runtime/json. qiskit-ibm-runtime 0.48.0 was released on 2026-07-14, before the cutoff, but was not assessed because 0.47.0 is the version listed for this platform.

## Guides (Internet Archive snapshots, latest capture on or before 2026-07-19)
Base URL: https://web.archive.org/web/<timestamp>/https://quantum.cloud.ibm.com/docs/en/guides/<page>

| Page | Snapshot |
|---|---|
| `qpu-information` | 20260715002855 |
| `faq` | 20260713095109 |
| `monitor-job` | 20260713095232 |
| `estimate-job-run-time` | 20260713092935 |
| `job-limits` | 20260713084632 |
| `directed-execution-model` | 20260714041632 |
| `latest-updates` | 20260714035520 |
| `v2-primitives` | 20260717201307 |
| `processor-types` | 20260715123857 |
| `save-jobs` | 20260630171052 |
| `max-execution-time` | 20260630171045 |
| `runtime-options-overview` | 20260630171046 |
| `calibration-jobs` | 20260630171058 |
| `defaults-and-configuration-options` | 20260630171054 |
| `view-cost` | 20260630171105 |
| `transpile` | 20260626152414 |
| `error-mitigation-and-suppression-techniques` | 20260626152404 |
| `noise-learning` | 20260605191813 |
| `primitive-input-output` | 20260603220417 |

## Access problems / notes
- The Wayback Machine often returned empty responses because of rate limiting. Repeated requests succeeded for all pages listed above.
- The `error-mitigation-and-suppression-techniques` snapshot stores most of its content as a React Server Components payload. It was not usable as text and was not cited.
- No capture exists for `guides/visualize-circuit-timing`, and no pre-cutoff capture exists for `guides/configure-error-mitigation` (latest is 2026-02-25), so neither was used.
- The docs seed URLs on `docs.quantum.ibm.com` now redirect to `quantum.cloud.ibm.com/docs/en/...`. The pages under `quantum.cloud.ibm.com` were used.
- No page required login. No authenticated API calls or job runs were made.

## Revision 2026-11-20

Reason: SOURCE-RULES.md R-1 now requires qiskit-ibm-runtime **0.48.0** (tag `0.48.0`, released 2026-07-14) in place of 0.47.0. R-2 also requires a snapshot tag in each row's `cutoff_note`.

Sources read for this revision:
- https://github.com/Qiskit/qiskit-ibm-runtime/tree/0.48.0
  - `release-notes/0.48.0.rst`
  - A file-by-file diff (0.47.0 → 0.48.0) of every file cited before
  - Newly read: `qiskit_ibm_runtime/json.py`, `options_models/execution_options.py`, `sampler.py`
- CDX re-check of the snapshots: openapi.json latest capture on or before the cutoff is still 20260612134407; REST changelog is still 20260514233109.

What changed in 0.48.0 for the cited sources:
- `api/rest/base.py`: `_HEADER_API_VERSION` changed from `2025-05-01` to `2026-04-15`. Release note: "The library now uses the version ``2026-04-15`` of the Qiskit Runtime REST API."
- `base_runtime_job.py` `usage()`:
  - It gained an optional `partial` argument.
  - It now reads `usage.qpu_charge_time_seconds` and `usage.status` instead of `usage.quantum_seconds`.
  - It returns 0 while the status is `pending`.
- `results/quantum_program.py`: new `SchedulerTiming` and `StretchValues` classes; `ItemMetadata.scheduler_timing` was added. `options_models/execution_options.py` gained `scheduler_timing` and `stretch_values` (Executor jobs).
- `sampler.py`: different `shots` across PUBs is now deprecated.
- `utils/json.py` moved to `qiskit_ibm_runtime/json.py`; the old module is a deprecated re-export.
- Other cited files changed only in imports and docstrings, which shifted line numbers. The cited docstrings and logic are unchanged: `_decode_job`, `properties()`, `inputs`, `logs()`, `program_run` payload, `_get_program_inputs`, `_get_client_header`, `validate_isa_circuits`. `_decode_job` still does not read `calibration_id`.

Changed rows:
- **All 41 rows: `cutoff_note`.** Prefixed with `[snap-before]` (R-2). Every row relies on the 2026-06-12 openapi.json snapshot or a guide snapshot dated on or before 2026-07-19.
- **All rows except C5: `interface_and_version`.** Changed to "Qiskit IBM Runtime 0.48.0 (tag 0.48.0)" (R-1). C5 does not cite the runtime SDK.
- **Rows with SDK links (`evidence_url`):** Q1, Q2, Q3, Q4, QC1, QC2, QC8, QC10, C1, C2, C3, C4, C6, E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, S2, S3, S4, S5. Links now point to the `0.48.0` tag, with line ranges re-mapped. The C1 link moved from `utils/json.py` to `json.py`.
- **`0.47.0` → `0.48.0` in text:** Q7 and QC9 (`searched_not_found`), QC10 (`conditions` and `searched_not_found`), C2 (`conditions`), C4 (`searched_not_found`).
- **Q3:**
  - `field_or_path` and `conditions`: added the 0.48.0 Executor `scheduler_timing`/`stretch_values` options and the `ItemMetadata.scheduler_timing` result metadata.
  - `evidence_url`: added `execution_options.py`, `results/quantum_program.py` and the 0.48.0 release notes.
- **Q5:**
  - `field_or_path`: added the SDK `ItemMetadata.scheduler_timing.circuit_duration` path.
  - `evidence_url`: added the same two files.
- **C1 (`field_or_path`):** names the new `qiskit_ibm_runtime/json.py` location of `RuntimeEncoder`.
- **E3:**
  - `conditions`: added the 0.48.0 deprecation warning for different shots across Sampler PUBs.
  - `evidence_url`: added `sampler.py` lines 110–118 and the release notes.
- **E4 (`searched_not_found`):** re-searched 0.48.0. No interim-result accessor was found, and no "interim" string is left in the package.
- **E6:**
  - `field_or_path` and `conditions`: the client now sends `2026-04-15`, and `usage()` reads `qpu_charge_time_seconds`/`status`, returns 0 while pending, and has the optional flag for accumulated intermediate usage.
  - `evidence_url`: removed the current-page changelog. It now cites the 2026-05-14 changelog snapshot (R-2 preference (1)) and the 0.48.0 release notes. The 2026-04-15 metrics layout is taken from the 2026-06-12 openapi.json snapshot.
  - `cutoff_note`: rewritten.
- **S3:**
  - `field_or_path` and `conditions`: the client header is now `2026-04-15` (it was `2025-05-01` in 0.47.0).
  - `searched_not_found`: no public SDK parameter for choosing the API version was found.
  - `evidence_url`: added the 0.48.0 release notes.

Rows not touched other than the R-2 tag: none. Every row has the tag, and only C5 has no other change.
