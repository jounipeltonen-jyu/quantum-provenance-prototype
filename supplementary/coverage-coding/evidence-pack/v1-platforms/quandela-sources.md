# Quandela – sources read

Interfaces assessed: Quandela Cloud (public documentation / API schema); Perceval 1.2 (`perceval-quandela`).
Verification cutoff: 2026-07-19. Compiled 2026-11-20.

## Perceval SDK (tag v1.2.4)

Version choice: PyPI `perceval-quandela` 1.2.4 was uploaded 2026-07-02 and is the last 1.2.x release before the cutoff (1.3.0 was uploaded 2026-09-18). Repository read at tag `v1.2.4` (commit d5c3804d1f295a23b18c7cb5a178cd410f3b7205).

Source files (https://github.com/Quandela/Perceval/blob/v1.2.4/...):
- `perceval/runtime/rpc_handler.py` – Quandela Cloud REST endpoints used by the SDK
- `perceval/runtime/remote_job.py` – status and result parsing, job id, `from_id`
- `perceval/runtime/job_status.py` – `RunningStatus`, `JobStatus` timing fields
- `perceval/runtime/remote_processor.py` – platform specs/perfs fetch, `get_current_noise`, payload preparation
- `perceval/runtime/payload_generator.py` – submission body (`pcvl_version`, `process_id`, `platform_name`, `payload`)
- `perceval/runtime/quandela_computer.py`, `remote_computer.py` – `QuandelaComputer` / Computer API path (exported, not covered in the v1.2 docs)
- `perceval/runtime/platform_specs.py` – `PlatformSpecs` fields
- `perceval/runtime/payload_updater.py`, `parameter_iterator.py`, `command.py`, `job_group.py`, `remote_config.py`, `session.py`
- `perceval/runtime/error_mitigation/compilation_averaging.py`, `loss_mitigation.py`
- `perceval/providers/quandela/quandela_session.py` (also looked at the Scaleway/Kipu providers to identify them as separate providers)
- `perceval/serialization/_experiment_serialization.py`
- `perceval/utils/constants.py`, `perceval/utils/noise_model.py`, `perceval/components/detector.py`, `perceval/components/linear_circuit.py`
- `perceval/algorithm/sampler.py`
- `docs/source/reference/runtime/{job,job_status,remote_processor,platform_specs,job_group}.rst`, `docs/source/reference/providers.rst`, `docs/source/reference/algorithm/sampler.rst`, `docs/source/reference/error_mitigation.rst`, `docs/source/notebooks/Remote_Computation_Tutorial.ipynb`, `Computation_Tutorial.ipynb`

Release notes: GitHub releases v1.0.0, v1.0.1, v1.1.0, v1.2.1, v1.2.2, v1.2.3, v1.2.4 (https://github.com/Quandela/Perceval/releases). Tag v1.2.0 exists but has no published release notes.

## Perceval documentation (versioned v1.2)

- https://perceval.quandela.net/docs/v1.2/reference/runtime/job.html
- https://perceval.quandela.net/docs/v1.2/reference/runtime/job_status.html
- https://perceval.quandela.net/docs/v1.2/reference/runtime/remote_processor.html
- https://perceval.quandela.net/docs/v1.2/reference/runtime/platform_specs.html
- https://perceval.quandela.net/docs/v1.2/reference/providers.html (snapshot exists: https://web.archive.org/web/20260710135008/https://perceval.quandela.net/docs/v1.2/reference/providers.html)
- https://perceval.quandela.net/docs/v1.2/notebooks/Remote_Computation_Tutorial.html, reference/algorithm/sampler.html, reference/runtime/job_group.html

Versioned docs. No July 2026 snapshots for the other pages; current pages read and checked against `docs/source` at tag v1.2.4. The root https://perceval.quandela.net/docs/ has a snapshot at 20260710143625.

## Quandela Cloud

- https://api.cloud.quandela.com/openapi.json – "Quandela Cloud Api", OpenAPI 3.0.3, `info.version` **v2.10.1-rc1**. **Current page, no July 2026 snapshot** (Wayback availability API returned none for openapi.json, /redoc, /api/docs/). Endpoints, deprecations and schemas may differ from the July 2026 state. Paths used by Perceval 1.2.4 (`/api/job`, `/api/job/status/{id}`, `/api/job/result/{id}`, `/api/job/cancel/{id}`, `/api/job/rerun/{id}`) are marked DEPRECATED in this version. Replacement paths are `/api/jobs/...`, including `GET /api/jobs/{job_id}/data`, which Perceval 1.2.4 does not call.
- https://api.cloud.quandela.com/redoc and /api/docs/ – HTML renderers of the same schema (not read separately).
- https://cloud.quandela.com/ – single-page app shell. A snapshot exists (20260718175329), but the Wayback host was intermittently unreachable. The app bundle `/assets/index-a553ec1f.js` (current) was inspected only for routes, the API base URL and pricing labels (e.g. "Max job result retention"). Job pages in the web console require login and were not assessed.
- Platform-details endpoints used by Perceval (`/api/platforms/{name}/processor`, `/api/platform/{name}`) are not in the public OpenAPI and returned HTTP 401 without a token. `/api/platforms/public` (also undocumented) returned a current platform list. It was not used as evidence.

## Access problems

- `https://docs.quandela.com/` (the documentation URL configured in the Cloud web app) did not resolve via DNS on 2026-11-20. The Wayback availability API had no snapshot.
- web.archive.org was intermittently unreachable (connection refused), and the `web_fetch` tool failed through its proxy. Pages were fetched with curl.
- No authenticated access was used.
