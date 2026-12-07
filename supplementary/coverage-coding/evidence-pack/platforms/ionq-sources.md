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

## Revision 2026-11-20

This revision applies SOURCE-RULES.md R-2: the closest pre-cutoff snapshot is now the primary source, and post-cutoff snapshots are cited only as secondary sources.

The following pre-cutoff snapshots were re-read and are now the primary sources:
- `api-reference/v0.4/jobs/get-job.md` at 20260512185007 (OpenAPI "Last updated: April 30, 2026").
- `user-manual/backends.md` at 20260512175108. The only content difference from 20260811 is in the characterization-data paragraph and one link.
- `api-reference/v0.4/backends/get-backend-by-name.md` at 20260512183908. It has no `supported_gates`, `supported_native_gates` or `supported_error_mitigations` fields.
- `sdks/qiskit/native-gates-qiskit.md` at 20260512184706.
- `user-manual/jobs.md` at 20260512184631. The quoted status text is the same as in the post-cutoff version.

`api-reference/v0.4/error-codes.md` has no pre-cutoff snapshot. The 20260811165836 snapshot is kept and tagged [snap-after].

Changed rows:

| Row | Change |
|---|---|
| Q1 | Aug get-job URL moved to secondary. `conditions` now states that the typed `output.compilation.compiled_circuits` appears only in the Aug 1 spec. `searched_not_found` now refers to the Apr 30 schema. |
| Q4 | Evidence is now based on the Apr 30 `stats`. `conditions` states that quantum-function/QAOA job types appear only in the Aug 1 spec, which is kept as a secondary URL. |
| Q5, Q7, C5, S6, QC10, S1 | Aug get-job URL and Aug API version removed, because the Apr 30 spec covers what is stated. `searched_not_found` now refers to the Apr 30 spec. C5 adds the pre-cutoff user-manual/jobs URL. S6 cites the Jul 6 artifact page. |
| Q6, QC8, C6, E6, E8, E9, S7 | Aug get-job URL removed. The QC8 and E9 excerpts were replaced with Apr 30 schema text, because the previous excerpts came from the Aug example. E8 now uses user-manual/jobs 20260512184631. |
| QC1, QC9, S5 | user-manual/backends switched from 20260811163923 to 20260512175108. |
| QC4 | Primary source is now the Apr 30 Backend schema, which has no gate-set field. The excerpt is now taken from the qiskit-ionq source. `conditions` states that `supported_gates`, `supported_native_gates` and `supported_error_mitigations` appear only in the Aug 1 spec, which is kept as a secondary URL. |
| C1, C2, E2, E3, E4, E7 | Aug get-job URL moved to secondary, and `conditions` now name the content that appears only in the Aug 1 spec. That content is: typed VariantInfo/qubit_map, CompiledCircuits, an ArtifactDescriptor `results` map, the ideal-simulator `shots` note, VariantResults, the QAOA types, `settings.error_mitigation.symmetry_verification` on GET, and typed `output.error_mitigation`. The E3 and E4 excerpts were replaced with Apr 30 example text. E7 adds the Jul 6 clone-job page for the `symmetry_verification` request setting. |
| E5 | Evidence is now based on Apr 30 `parent_job_id`, `child_job_ids` and `session_id`, the get-jobs filters, and the migration guide. `conditions` states that QaoaJob per-iteration child jobs appear only in the Aug 1 spec, which is kept as a secondary URL. |
| C3 | native-gates-qiskit switched from 20260811172502 to 20260512184706. |
| E11 | user-manual/jobs switched to 20260512184631. error-codes.md is kept and tagged [snap-after]. |

Tags: all touched rows now start their `cutoff_note` with [snap-before]. Where a post-cutoff URL is kept as a secondary source, the note adds a [snap-after] clause. Untouched rows whose note describes a snapshot (Q2, Q3, QC2, QC3, QC5, QC6, QC7, C4, E1, E10, S2, S3) were given the [snap-before] prefix only. S4 relies only on versioned SDK source and has no tag.
