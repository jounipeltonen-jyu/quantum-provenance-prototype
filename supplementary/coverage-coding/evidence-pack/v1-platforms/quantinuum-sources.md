# Quantinuum — sources read

Compiled 2026-11-20 for the 2026-07-19 cutoff. These are primary sources only.

## SDK source (read at release tags)

- **qnexus 0.46.0** (released to PyPI 2026-06-30; latest release before the cutoff, next is 0.47.0 on 2026-07-24). Tag `v0.46.0`, commit `30244a2e`: https://github.com/CQCL/qnexus/tree/v0.46.0
  - Files read: `qnexus/client/jobs/__init__.py`, `qnexus/client/jobs/_execute.py`, `qnexus/client/jobs/_compile.py`, `qnexus/client/results.py`, `qnexus/client/devices.py`, `qnexus/client/circuits.py`, `qnexus/client/__init__.py`, `qnexus/client/auth.py` (header use), `qnexus/client/utils.py`, `qnexus/config.py`, `qnexus/models/__init__.py`, `qnexus/models/job_status.py`, `qnexus/models/annotations.py`, `qnexus/models/references/__init__.py`, `tests/test_jobs.py` (status fixture), `pyproject.toml`, `uv.lock` (dependency versions), `CHANGELOG.md`.
- **qnexus CHANGELOG at v0.49.0**: https://github.com/CQCL/qnexus/blob/v0.49.0/CHANGELOG.md. This was read only to date features added after the cutoff: runtime-traces function and "data gone" handling in 0.48.0.
- **quantinuum-schemas 7.7.1**: this is the version locked by qnexus 0.46.0 and the last release before the cutoff (next is 7.7.2 on 2026-08-11). I used the PyPI wheel `quantinuum_schemas-7.7.1-py3-none-any.whl` (https://pypi.org/project/quantinuum-schemas/7.7.1/). Files read: `models/backend_config.py`, `models/backend_info.py`, `models/hypertket_config.py`, `models/emulator_config.py` (seeds), `models/result.py`.
- **pytket-quantinuum 0.59.1** (supplementary): released 2026-05-13 and the latest 0.59.x before the cutoff. Tag `v0.59.1`: https://github.com/CQCL/pytket-quantinuum/tree/v0.59.1. Files read: `pytket/extensions/quantinuum/backends/quantinuum.py`, `backends/api_wrappers.py`, `_metadata.py`, `docs/changelog.md`. According to changelog 0.56.1, remote device access was removed and moved to qnexus.
- **pytket 2.18.1** (supplementary): released 2026-07-06, the latest release before the cutoff. Tag `v2.18.1` of https://github.com/CQCL/tket. Files read: `pytket/pytket/backends/backendinfo.py`, `pytket/pytket/backends/backendresult.py`, `pytket/pytket/_tket/circuit.pyi`.

## HTTP API reference

- **Nexus OpenAPI**: https://nexus.quantinuum.com/openapi.json. This is OpenAPI 3.1, title "Nexus API", info.version 0.1.0. I used the **current page, retrieved 2026-11-20**, because the Wayback Machine has no capture of `openapi.json`. The docs link "OpenAPI Schema" points to https://nexus.quantinuum.com/api-docs, which has a Wayback capture from 2026-02-13 (https://web.archive.org/web/20260213005433/https://nexus.quantinuum.com/api-docs). That capture is only the Swagger UI shell that loads `/openapi.json`, so it contains no schema content.
  - **Caveat:** the current schema differs from the cutoff-era models. For example, `QuantinuumConfig` no longer has `postprocess`, `user_group` or `max_cost`. Fields that qnexus 0.46.0 does not reference cannot be confirmed as present at the cutoff. This applies to `n_shots_completed`, `compiler_version`, `compiler_pass`, `has_runtime_traces`, `/api/job_items/v1beta/{uuid}/runtime_traces`, QSYS `compiler_name`/`compiler_version`, `is_local` and the 410 responses. The affected rows note this.

## Documentation (Wayback snapshots closest to 2026-07-19)

- Backend Snapshots, snapshot 2026-07-14: https://web.archive.org/web/20260714160013/https://docs.quantinuum.com/nexus/user_guide/concepts/backend_snapshots.html
- Backends and Batching, snapshot 2026-07-14: https://web.archive.org/web/20260714160014/https://docs.quantinuum.com/nexus/user_guide/concepts/backends.html
- Jobs in Nexus, snapshot 2026-05-13 (the closest capture before the cutoff): https://web.archive.org/web/20260513011722/https://docs.quantinuum.com/nexus/user_guide/concepts/jobs.html
- Jobs & Results notebook, snapshot 2026-05-13: https://web.archive.org/web/20260513014418/https://docs.quantinuum.com/nexus/trainings/notebooks/basics/jobs_results.html
- Nexus API Reference index, snapshot 2026-07-12, used for the link to the OpenAPI schema: https://web.archive.org/web/20260712235920/https://docs.quantinuum.com/nexus/api_index.html
- FAQ: https://docs.quantinuum.com/nexus/support/faq.html. **Current page, no July 2026 snapshot**: the Wayback availability lookup returned no capture or timed out, and the direct snapshot URL failed.
- For comparison only, I also read the current versions of the concepts, jobs, backends, Managing Submitted Jobs, admin job management, release-notes and getting-started pages at docs.quantinuum.com/nexus/. Evidence rows cite the archived versions where they exist.

## Access problems

- The Wayback Machine CDX API timed out. Several direct snapshot fetches were refused (connection errors or rate limiting) and needed retries. The FAQ snapshot could not be retrieved at all.
- `support/qnexus_release_notes.html` has no Wayback capture, so I used `CHANGELOG.md` at tag `v0.46.0` instead.
- I did not use any authenticated endpoints and did not run any jobs. The quantinuum-schemas GitHub repository was not reachable through `git ls-remote`, so I read the PyPI wheel instead.
