# AQT — sources read (evidence cutoff 2026-07-19)

## Service API

- **AQT Public API OpenAPI document, info.version 1.1.1 (OpenAPI 3.1.0)**:
  https://web.archive.org/web/20261009080319/https://arnica.aqt.eu/api/v1/openapi.json
  - The Wayback CDX lists only two captures of `openapi.json`: 2026-10-09 and 2026-10-13. There is no capture on or before 2026-07-19. I used the closest capture (2026-10-09) because it reports `info.version` 1.1.1, which is the listed version.
  - Read: paths `/submit/{workspace}/{resource}`, `/result/{job_id}` (including `include_timing_data` and the 24-hour retention note), `/jobs/{job_id}` DELETE, `/workspaces`, `/resources/{resource_id}`. Also all `components.schemas` and `info.description` (native gates, characterisation fields).
  - For comparison only, not used as evidence: the live `openapi.json` (fetched 2026-11-20) is version 1.2.0. It adds `GET /resources/{resource_id}/characterisation` and the `CharacterisationResponse` and `TwoQubitGateFidelity` schemas.
- **Swagger UI page**: https://arnica.aqt.eu/api/v1/docs
  - The live page loads `/api/v1/openapi.json` and contains no API content of its own.
  - The availability API lists a 2026-06-11 Wayback capture, but `web.archive.org` refused connections during this session, so I could not open it. That capture would only load the spec, which has no pre-cutoff capture.

## SDKs (read at release tags)

- **Qiskit AQT Provider 1.15.0**, tag `v1.15.0` (commit date 2026-04-22; PyPI upload 2026-04-22). This is the latest release before the cutoff; 2.0.0b1 was first released on 2026-08-06.
  - Base URL: https://github.com/qiskit-community/qiskit-aqt-provider/blob/v1.15.0/
  - Files read:
    - `qiskit_aqt_provider/aqt_job.py`
    - `aqt_resource.py`
    - `aqt_options.py`
    - `aqt_provider.py` (partial)
    - `circuit_to_aqt.py`
    - `transpiler_plugin.py`
    - `persistence.py`
    - `versions.py`
    - `api_client/models.py`
    - `api_client/models_direct.py`
    - `api_client/portal_client.py`
    - `api_client/versions.py`
    - `primitives/sampler.py` and `primitives/estimator.py` (searched with grep)
    - `pyproject.toml`
    - `CHANGELOG.md` (entries up to v1.15.0)
    - `docs/guide.rst`
- **aqt-connector 0.3.0**, the version pinned by provider 1.15.0 (`dependencies.aqt-connector = "0.3.0"`). Read at tag `0.3.0`:
  https://github.com/alpine-quantum-technologies/aqt-connector/blob/0.3.0/
  - I compared tag `0.3.0` (2025-12-11) file by file with the PyPI wheel `aqt_connector-0.3.0-py3-none-any.whl` (uploaded 2025-12-11). They are identical.
  - The repository also has a tag `v0.3.0` (2026-05-07) that points to a different, later commit. I did not use it.
  - Files read:
    - `aqt_connector/models/arnica/jobs.py`
    - `models/arnica/request_bodies/jobs.py`
    - `models/arnica/response_bodies/jobs.py`
    - `models/arnica/response_bodies/resources.py`
    - `models/arnica/response_bodies/workspaces.py`
    - `models/arnica/resources.py`
    - `models/resources.py`
    - `models/circuits.py`
    - `models/operations.py`
    - `_infrastructure/arnica_adapter.py`
    - `_sdk_config.py` (searched with grep)
    - `CHANGELOG.md`
- **PyPI metadata (release dates)**:
  - https://pypi.org/pypi/qiskit-aqt-provider/json
  - https://pypi.org/pypi/aqt-connector/json

## Documentation site and seeds

- **Provider documentation**: https://qiskit-community.github.io/qiskit-aqt-provider/
  - Wayback captures exist from before the cutoff: `guide.html` 2026-06-17 and `apidoc/job.html` 2026-06-08. `web.archive.org` refused connections, so I could not open them.
  - Instead I read the documentation source `docs/guide.rst` at tag `v1.15.0`.
- **AQT website**: https://www.aqt.eu/ (seed URL)
  - Not used as evidence because it is a marketing site. A Wayback capture from 2026-06-30 exists.

## Access problems

- `web.archive.org` content fetches failed with "Failed to connect … port 443" for most of the session, both with curl and with web_fetch. The `archive.org/wayback/available` and CDX APIs answered, and so did one early fetch of the 2026-10-09 `openapi.json` capture.
- No page required a login. I did not call any authenticated endpoints.
- The direct-access device API (`/status/ions`, `/system/name`, `/circuit`, `/circuit/result/{id}`) has no published specification that I found. I describe it only from the provider client code.
