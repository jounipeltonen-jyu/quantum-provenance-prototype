# IQM Resonance: sources read

Interfaces assessed: the IQM Server REST API v1, IQM Client 34.0.4, and `qiskit_iqm` (supplementary). Cutoff: 2026-07-19. Files were read on 2026-11-20.

## SDK source and package docs (versioned)

| Source | Version / tag | Notes |
|---|---|---|
| https://pypi.org/project/iqm-client/ and https://pypi.org/pypi/iqm-client/34.0.4/json | 34.0.4, uploaded 2026-06-16 | The next release, 35.0.0, came after this one. |
| https://files.pythonhosted.org/packages/source/i/iqm-client/iqm_client-34.0.4.tar.gz | 34.0.4 sdist | Files read: `src/iqm/iqm_server_client/iqm_server_client.py`, `models.py`; `src/iqm/iqm_client/iqm_client.py`, `models.py`; `src/iqm/qiskit_iqm/iqm_job.py`, `iqm_provider.py`, `iqm_backend.py`, `qiskit_to_iqm.py`, `iqm_naive_move_pass.py`; `src/iqm/cirq_iqm/iqm_sampler.py`; `INTEGRATION_GUIDE.rst`; `docs/user_guide_qiskit.rst`; `CHANGELOG.md` (entries up to 34.0.4, dated 2026-06-08); test fixtures `tests/iqm_client/resources/crystal_5_quality_metric_set.json` and `crystal_5_calibration_set_observations.json`, used only to identify observation field names. |
| https://files.pythonhosted.org/packages/source/i/iqm-station-control-client/iqm_station_control_client-12.1.4.tar.gz | 12.1.4, uploaded 2026-06-16 | IQM Client 34.0.4 requires `>=12.1.4,<13`. Files read: `interface/models/circuit.py`, `dynamic_quantum_architecture.py`, `static_quantum_architecture.py`, `observation_set.py`, `observation.py`, `dut.py`, `jobs.py`, `run.py`; `client/qon.py`. |
| https://files.pythonhosted.org/packages/source/i/iqm-pulse/iqm_pulse-13.0.4.tar.gz | 13.0.4, uploaded 2026-06-16 | Provides the `Circuit` and `CircuitOperation` models (`circuit_operations.py`, `builder.py`). |
| https://pypi.org/project/qiskit-iqm/ (PyPI JSON) | 18.2 (2025-09-16), the last release | The package description says it is deprecated and that Qiskit on IQM is now published inside `iqm-client`. For this reason, `qiskit_iqm` was read from the 34.0.4 sdist. |

## Documentation (unversioned, Internet Archive)

| URL | Snapshot | Notes |
|---|---|---|
| https://web.archive.org/web/20260616031026/https://docs.iqm.tech/iqm-client/user_guide_qiskit.html | 2026-06-16 | The page renders the "IQM client 34.0.3 documentation". The passages cited (`result.timeline`, `result.parameters`, `use_metrics`) match `docs/user_guide_qiskit.rst` in the 34.0.4 sdist. |
| https://web.archive.org/web/20260616021336/https://docs.iqm.tech/iqm-client/ | 2026-06-16 | Index page for the 34.0.3 docs; used only to confirm the version. |
| https://web.archive.org/web/20260713160734/https://docs.iqm.tech/ and https://web.archive.org/web/20260424014741/https://docs.meetiqm.com/ | 2026-07-13 / 2026-04-24 | Both are JavaScript single-page app shells with no readable content. The current bundle at https://docs.iqm.tech/ lists client packages only; none of them is an IQM Server API reference. |

## Live endpoint (current, no July 2026 snapshot)

- https://resonance.iqm.tech/about, fetched 2026-11-20 without authentication. It returned `{"iqm_server":true,"server_version":"3.2.0","license_mode":"full","qccsw_version":null,"station_control_version":null}`. This is the current state, not the state at the cutoff.

## Access problems and gaps

- **No public IQM Server OpenAPI document found.** These URLs all return HTTP 401 without a token:
  - https://resonance.iqm.tech/docs
  - `/redoc`, `/swagger`, `/openapi.json`
  - `/api/v1/docs`, `/api/v1/openapi.json`, `/api/v1/openapi.yaml`
  - `/api/docs`, `/api/openapi.json`
  - https://resonance.meetiqm.com/docs

  The Wayback CDX index has no 2025–2026 captures for resonance.iqm.tech. The archived resonance.meetiqm.com/docs capture is from 2025-04-27, before the cutoff window, and was not used. A web search turned up only third-party pages: apis.io, OLCF user docs, and an unrelated advertising company also called IQM (developers.iqm.com). None of these were used as evidence. REST paths and response models therefore come from the `_IQMServerClient` source in IQM Client 34.0.4, which calls `/api/v1/...`. The `_IQMServerClient` docstring marks it as an "unstable, private API".
- **GitHub `iqm-finland/iqm-client` (seed URL)** is archived. Its last tag is 22.4, so there is no 34.0.4 tag; the PyPI sdist was used instead. `iqm-finland/qiskit-on-iqm` (seed URL) is also archived. https://pypi.org/pypi/qiskit-on-iqm/json returns 404; the package name is `qiskit-iqm`.
- **The `docs.iqm.tech/iqm-client/integration_guide.html` page has no Wayback capture.** The `INTEGRATION_GUIDE.rst` file in the 34.0.4 sdist was used instead.
- **The Resonance web dashboard requires a login and was not read.** It is not a documented programmatic interface.
- Nothing under `/workspaces/` and nothing from the `qmill-org` organisation was opened.

## Revision 2026-11-20

This revision follows SOURCE-RULES.md. Versions are unchanged: iqm-client 34.0.4 from the PyPI sdist already matches R-1.

### Snapshot check (R-2, CDX `to=20260719`)

- `docs.iqm.tech/iqm-client/user_guide_qiskit.html`: captures on 2026-06-13 and 2026-06-16. The closest before the cutoff is 20260616031026, the snapshot already used.
- `docs.meetiqm.com` (pre-cutoff captures):
  - `/iqm-client/` on 2026-04-20: renders the IQM client 34.0.1 docs, but is navigation and release info only.
  - `/iqm-client/user_guide_qiskit.html` on 2026-01-11: renders the 33.0.1 docs. It has the same "Inspecting the results" and "shots" passages as the docs.iqm.tech snapshot.
  - Two iqm-pulse gate pages and an iqm-qaoa readme: not relevant to the attributes.
- No `docs.meetiqm.com` API-reference pages (for example JobData or IQMClient) were captured before the cutoff. Rows built from the client source therefore get no further snapshot evidence, except E2 and E3 below.
- The Internet Archive was briefly offline ("Temporarily Offline", HTTP 504) during this revision; retries succeeded.

### Changed rows

| Row id(s) | Change | Reason |
|---|---|---|
| QC3, QC4, QC10, C2, C3, C5, E1, E6, E7, E8, E9, S7 | `[snap-before]` added to `cutoff_note`. QC3 also gets a note naming the user-guide snapshot. | These rows cite the 2026-06-16 user-guide snapshot, which is before the cutoff (R-2). |
| E2, E3 | Added the user-guide snapshots to `evidence_url` (docs.iqm.tech 2026-06-16 and docs.meetiqm.com 2026-01-11). Added the passage to `field_or_path` and a second excerpt (E2: `result.get_counts()` / `get_memory()`; E3: "shots denotes the number of times..."). Tagged `[snap-before]`. | These rows were based only on client source; pre-cutoff doc snapshots cover them (task 2). |
| S1, C6 | `[current]` added. | Both cite the live `https://resonance.iqm.tech/about` response from 2026-11-20, which has no snapshot (R-2). |
| QC9 | `[current] [docs-login]` added, plus a login note. | It cites the live `/about` response. Public sources show no operator field, and the only remaining provider API reference needs a login. |
| C4, E5, S2, S4, S5, S6 | `[docs-login]` added, plus a note that the REST API reference returns HTTP 401 and was not read. | Public client source and doc snapshots show no server-side value for these attributes. The IQM Server REST reference (resonance.iqm.tech/docs, /openapi.json, /api/v1/docs) needs a login (R-3). |

### Tagging criterion used for `[docs-login]`

A row gets `[docs-login]` when public sources (the sdist source and doc snapshots) show no value for the attribute held or returned by the server. In that case the only provider documentation left unread is the login-protected REST reference.

Rows where a server endpoint or field was found in public client source are not tagged `[docs-login]`, because public client source counts as a source (R-3).

### Rows not changed

The remaining rows rely only on versioned SDK source (the PyPI sdist), so they need no R-2 tag: Q1–Q7, QC1, QC2, QC5–QC8, C1, E4, E10, E11, S3.
