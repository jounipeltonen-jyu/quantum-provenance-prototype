# IonQ: sources read

Interfaces: IonQ Quantum Cloud API v0.4 (OpenAPI 3.0.3, embedded in the Mintlify `.md` pages of docs.ionq.com) and the Qiskit IonQ Provider 1.1.1.
Cutoff: 2026-07-19. All Wayback snapshots were found by requesting `https://web.archive.org/web/20260719id_/<url>`, which returns the closest capture.

## SDK source (tag)

Repository: `Qiskit-Partners/qiskit-ionq`, which redirects to `qiskit-community/qiskit-ionq`. Read at tag `v1.1.1`, commit `bd1284199ef24557ce53f036c4661e1218642cdf` (2026-06-05). The repository was cloned at the tag for reading.

- `qiskit_ionq/ionq_client.py`: REST calls, `Characterization`, `JobEstimate`, `get_artifact`
- `qiskit_ionq/ionq_job.py`: status mapping, result building, `compiled_circuit()`
- `qiskit_ionq/helpers.py`: payload construction, metadata (`qiskit_header`, `user_agent`, `sampler_seed`), `service_version` pinning
- `qiskit_ionq/ionq_backend.py`: backend options, `calibration()`, `coupling_map`, `backend_version`
- `qiskit_ionq/constants.py`: `APIJobStatus`, `JobStatusMap`, `ErrorMitigation`, `ResultFormat`
- `qiskit_ionq/ionq_session.py`: session handling
- `qiskit_ionq/version.py`: `VERSION_INFO` = 1.1.1

## Packages and release notes

- PyPI `qiskit-ionq` 1.1.1 (JSON API): uploaded 2026-06-05T17:34:47, requires Python >=3.10
- GitHub releases v1.0.0 through v1.1.1 (via `gh api .../releases`). v1.0.1 added the user agent to metadata. v1.0.3 added `dry_run` and `memory` support. v1.1.0 added `ionq.qasm3.v1`. v1.1.1 pins `compilation.service_version`.

## API reference (Wayback snapshots; `.md` pages with embedded OpenAPI)

Prefix: `https://web.archive.org/web/<ts>/https://docs.ionq.com/api-reference/v0.4/`

| Page | Snapshot | OpenAPI "Last updated" |
|---|---|---|
| introduction.md | 20260512190611 | – |
| migration-from-v0.3.md | 20260512183756 (also 20260811171732) | – |
| error-codes.md | 20260811165836 (**post-cutoff**; closest available) | – |
| jobs/create-job.md | 20260512192951 | April 30, 2026 |
| jobs/get-job.md | 20260512185007 (pre-cutoff) **and** 20260811172601 (closest, post-cutoff) | April 30, 2026 / August 1, 2026 |
| jobs/get-job (HTML) | 20260611041813 (checked only for `cost_model` and `results.probabilities.url`) | – |
| jobs/get-jobs.md | 20260512184747 (also 20260811172523) | April 30 / August 1, 2026 |
| jobs/clone-job.md | 20260714004144 | July 6, 2026 |
| jobs/move-job.md | 20260714011434 (downloaded but not cited) | July 6, 2026 |
| jobs/get-job-artifact.md | 20260714011232 | July 6, 2026 |
| jobs/get-job-cost.md | 20260512183521 (also 20260811171518) | April 30 / August 1, 2026 |
| jobs/get-job-estimate.md | 20260512185540 (also 20260811173403) | April 30 / August 1, 2026 |
| jobs/get-jobs-probabilities-aggregated.md | 20260512181324 (267-byte stub) | – |
| sessions/get-session.md | 20260512181057 | April 30, 2026 |
| sessions/create-session.md | 20260512180959 | April 30, 2026 |
| backends/get-backend-by-name.md | 20260512183908 and 20260811171915 | April 30 / August 1, 2026 |
| backends/get-backends.md | 20260512183029 (also 20260811171051) | April 30 / August 1, 2026 |
| backends/get-a-characterization.md | 20260512182925 (also 20260811171006) | April 30 / August 1, 2026 |
| backends/get-characterizations.md | 20260512193056 (also 20260811180629) | April 30 / August 1, 2026 |
| schemas/get-format-schema.md | 20260714004231 | July 6, 2026 |
| schemas/results-formats.md | 20260714012956 | – |
| schemas/circuit-formats.md | 20260714012359 | – |
| util/usages.md, util/whoami.md | 20260512192137, 20260512192827 (downloaded, not cited) | April 30, 2026 |

## Guides and user manual (Wayback)

Prefix: `https://web.archive.org/web/<ts>/https://docs.ionq.com/`

- user-manual/jobs.md: 20260811172442 (post-cutoff, closest)
- user-manual/backends.md: 20260811163923 (post-cutoff, closest)
- user-manual/platform-systems.md: 20260512192656
- features/error-mitigation-debiasing.md: 20260714003627
- features/getting-started-with-native-gates.md: 20260714003058
- sdks/qiskit/index.md: 20260811172321 (post-cutoff, closest)
- sdks/qiskit/native-gates-qiskit.md: 20260811172502 (post-cutoff, closest)
- guides/hosted-hybrid-service.md: 20260512181722 (uses the separate `ionq` SDK, which was not assessed)
- guides/direct-api-submission.md: 20260811181234 (post-cutoff)
- guides/job-cost-and-usage.md: 20260714012754
- llms.txt: current page and 20260811180111 snapshot, used only as an index

## Access problems and notes

- **OpenAPI JSON:** `https://api.ionq.co/v0.4/api-docs` and `https://docs.ionq.com/api-reference/openapi.json` have no Wayback captures. The OpenAPI was read from the YAML blocks embedded in the archived `.md` pages.
- **No capture between 2026-07-14 and 2026-08-11 for `get-job.md`.** As a result, the GET /jobs/{UUID} schema exactly as of 2026-07-19 is bracketed by two versions:
  - April 30, 2026 spec, captured 2026-05-12: `results` contains `probabilities`/`histogram`/`shots` `.url`, and `output` is an untyped JsonObject.
  - August 1, 2026 spec, captured 2026-08-11: `results` is a map of ArtifactDescriptor. The spec adds `output.compilation.compiled_circuits`, `output.error_mitigation`, `cost_model` and QAOA/quantum-function job types.
  - The July 6, 2026 spec (artifact endpoint, format schemas, circuit formats) and qiskit-ionq 1.1.1 (June 2026, which reads `output.compilation.compiled_circuits` and the artifacts endpoint) show that the artifact and compiled-circuit model existed before the cutoff.
- **Snapshot gaps.** Wayback/CDX requests often failed (HTTP 000) and had to be retried with delays. The archived `openqasm3.md` page returned 404 and was not used.
- **Not consulted.** No authenticated access or job runs were used. qmill-org content and `/workspaces/` were not consulted.
