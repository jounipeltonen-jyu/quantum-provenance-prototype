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
