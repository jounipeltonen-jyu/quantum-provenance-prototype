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

## Revision 2026-11-20

This revision follows SOURCE-RULES.md (R-2, R-2a, R-2b, R-3, R-4). Version check under R-1: perceval-quandela 1.2.4 is unchanged.

### Snapshot checks (CDX API, 2026-11-20)
- `api.cloud.quandela.com/openapi.json`, `/redoc`, `/swagger.json`, `/api/docs/openapi.json`: no captures at any date. The OpenAPI rows stay on the current page and are tagged **[current]**.
- `api.cloud.quandela.com/api/docs/`: captures 20251217175644, 20260223074012 and 20260929083121 are all HTTP 302. The live URL redirects to `account.quandela.com/login`, so this HTML renderer is tagged **[docs-login]** and was not used as evidence.
- `cloud.quandela.com/`: pre-cutoff captures exist (e.g. 20260713084427, 20260718175329).
  - I rendered 20260718175329 in headless Chromium (Playwright 1255). The page is empty because its JS bundle `assets/index-d8922049.js` has no capture. The 20260713084427 and `/pricing` 20260617031717 captures have the same problem.
- `cloud.quandela.com/pricing` 20260507082046: renders with the captured bundle `index-afa5935d.js` (capture 20260507082434). Offer data is loaded from the API and is not archived.
  - Inside this capture I used the Vue router to render `/privacy-policy`, `/terms-of-service` and `/help`. Both legal pages read "Last Updated: November 1st, 2022"; `/help` contains only a title.
- `cloud.quandela.com/terms-of-service/` 20250520221628: renders empty (bundle not archived). I used the 20260507 route rendering instead.
- `cloud.quandela.com/assets/index-a553ec1f.js` (the current bundle) was first captured 20260807065544, after the cutoff. Its "Max job result retention" pricing label is absent from the pre-cutoff bundle `index-afa5935d.js`.
- Perceval docs: `docs/` 20260710143625 (redirects to v1.2), `docs/v1.2/reference/providers.html` 20260710135008 (rendered; Kipu and Quandela text present) and `docs/v1.2/legacy.html` 20260710133040.
  - Other v1.2 pages have no pre-cutoff capture; `sampler.html` has only 20260821215008. All Perceval doc text is read from `docs/source` at tag v1.2.4 and tagged **[repo-source]**.
- `docs.quandela.com/`: no DNS resolution and no capture. It is not on the reading list (R-4), so the affected rows are tagged **[source-gone]**.

### Changed rows
- **All 41 rows (cutoff_note only, unless listed below):** I added R-2 tags at the start of every row, because each row's note described a current page or docs page. Tags used: [current] for OpenAPI, [repo-source] for Perceval docs, [snap-before] for cloud.quandela.com captures, [source-gone] and [docs-login] where they apply. I replaced the old "no July 2026 snapshot" wording with the CDX results above.
- **E2:** The retention evidence changed. Before, I cited the current web-app label "Max job result retention". It now rests on two pre-cutoff sources:
  - Terms of Service 4.7: "The Content will not be perpetually stored by QUANDELA."
  - Privacy Policy section 10: computation data and output are stored only as needed to provide the service.
  - The label is now described as appearing only after the cutoff (bundle captured 20260807). docs.quandela.com is marked [source-gone].
  - Updated fields: evidence_url, interface_and_version, conditions, searched_not_found, cutoff_note.
- **S7:** Same correction as E2: the retention label is post-cutoff, and the pre-cutoff ToS and Privacy Policy statements were added. [source-gone] was added. Updated fields: evidence_url, interface_and_version, conditions, searched_not_found, cutoff_note.
- **S2:** Added the pre-cutoff ToS definitions of the two access paths: "Online Tools" (web interface) and "API". Also added the web-app text on monitoring job progress in the dashboard; the job views themselves need a login ([docs-login]). Updated fields: evidence_url, interface_and_version, excerpt, conditions, cutoff_note.
- **S3:** Added ToS 4.5 (Quandela may replace the customer's API version, with notice). Recorded that the `/api/docs/` renderer is behind a login ([docs-login]), and added the CDX results. Updated fields: evidence_url, interface_and_version, conditions, searched_not_found, cutoff_note.
- **QC9:** Added ToS 1.4, which defines Computation as "execution by QUANDELA through Online Tools or API", and ToS 1.12, which defines Platform. Also added the rendered 20260710 providers.html capture, which confirms the Kipu text. Updated fields: evidence_url, interface_and_version, conditions, cutoff_note.

### Additional sources read
- https://web.archive.org/web/20260718175329/https://cloud.quandela.com/ (rendered; empty, bundle not archived)
- https://web.archive.org/web/20260713084427/https://cloud.quandela.com/ and https://web.archive.org/web/20260617031717/https://cloud.quandela.com/pricing (bundle 404)
- https://web.archive.org/web/20260507082046/https://cloud.quandela.com/pricing (rendered; routes /privacy-policy, /terms-of-service, /help)
- https://web.archive.org/web/20260507082434id_/https://cloud.quandela.com/assets/index-afa5935d.js
- https://web.archive.org/web/20260807065544id_/https://cloud.quandela.com/assets/index-a553ec1f.js (post-cutoff; used only to date the retention label)
- https://web.archive.org/web/20250520221628/https://cloud.quandela.com/terms-of-service/ (rendered; empty)
- https://web.archive.org/web/20260710135008/https://perceval.quandela.net/docs/v1.2/reference/providers.html (rendered)
- https://web.archive.org/web/20260710143625/https://perceval.quandela.net/docs/ (redirects to v1.2)
- https://api.cloud.quandela.com/api/docs/ (live: 302 to account.quandela.com/login)

### Access notes
- web.archive.org refused connections intermittently and the CDX endpoint sometimes returned 504/"Temporarily Offline". Every query was retried until it returned a valid answer. A prefix CDX query over the whole api.cloud.quandela.com host timed out (504), so I queried specific URLs instead.
- Playwright and Chromium were installed in a uniquely named scratch folder under the session files directory, which was deleted afterwards. Nothing was signed in.
