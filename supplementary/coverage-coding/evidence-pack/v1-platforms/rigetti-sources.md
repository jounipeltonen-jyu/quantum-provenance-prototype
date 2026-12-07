# Rigetti — sources read (evidence compilation, cutoff 2026-07-19)

Interfaces assessed (per `platforms.md`): Rigetti QCS HTTP OpenAPI and gRPC services; pyQuil 4.17.0; `qcs-sdk-python` (supplementary).

## Versioned sources (read at tag / commit)

| Source | Version / tag | Date | URL |
|---|---|---|---|
| QCS HTTP OpenAPI spec `qcs-api-client-openapi/schema.yaml` (OpenAPI 3.0.2, `info.version: 2020-07-31`) | qcs-api-client-rust tag `openapi/v0.19.3` (commit `3f18ba6b9832f90a52a01f9d8e34f7027bca8caf`), last openapi tag before the cutoff | 2026-06-30 | https://github.com/rigetti/qcs-api-client-rust/blob/3f18ba6b9832f90a52a01f9d8e34f7027bca8caf/qcs-api-client-openapi/schema.yaml |
| QCS gRPC protos: `controller/job.proto`, `controller/readout.proto`, `controller/service.proto`, `translation/metadata.proto`, `translation/service.proto` | qcs-api-client-rust tag `grpc/v0.18.3` (same commit `3f18ba6`), last grpc tag before the cutoff | 2026-06-30 | https://github.com/rigetti/qcs-api-client-rust/tree/3f18ba6b9832f90a52a01f9d8e34f7027bca8caf/qcs-api-client-grpc/proto |
| Rust API client sources: `qcs-api-client-grpc/src/tonic/channel.rs` (gRPC User-Agent), `qcs-api-client-openapi/src/apis/configuration.rs` (HTTP User-Agent) | same commit `3f18ba6` | 2026-06-30 | https://github.com/rigetti/qcs-api-client-rust/blob/3f18ba6b9832f90a52a01f9d8e34f7027bca8caf/ |
| Proto diff check: `grpc/v0.12.8` (the version bound by qcs-sdk-python 0.21.22) vs `grpc/v0.18.3` | commit `09f826f` vs `3f18ba6` | 2025-10-30 / 2026-06-30 | Differences: v0.18.3 adds `Uuid` and `idempotency_key` on Execute/BatchExecute requests and removes `job_metadata.proto` (RiverlaneMetadata). Result/status messages are the same. |
| pyQuil source: `pyquil/api/_qpu.py`, `_qam.py`, `_abstract_compiler.py`, `_compiler.py`, `_compiler_client.py`, `_quantum_computer.py`, `pyquil/quil.py`, `pyquil/quantum_processor/qcs.py`, `pyquil/quantum_processor/transformers/qcs_isa_to_compiler_isa.py`, `pyquil/diagnostics.py`, `pyproject.toml`, `CHANGELOG.md`, test fixture `test/unit/data/qcs-isa-Aspen-8.json` | tag `v4.17.0` (commit `2dd681f`) | 2025-10-08 | https://github.com/rigetti/pyquil/tree/v4.17.0 |
| pyQuil docs (RST at tag): `docs/source/the_quantum_computer.rst`, `compiler.rst`, `introducing_v4.rst`, `advanced_usage.rst`, `troubleshooting.rst`, `programs_and_gates.rst` | tag `v4.17.0` | 2025-10-08 | https://github.com/rigetti/pyquil/tree/v4.17.0/docs/source |
| qcs-sdk-python type stubs: `crates/python/qcs_sdk/__init__.pyi`, `client.pyi`, `diagnostics.py`, `qpu/__init__.pyi`, `qpu/api.pyi`, `qpu/isa.pyi`, `qpu/translation.pyi`, `compiler/quilc.pyi`; `crates/python/CHANGELOG.md`; Rust `crates/lib/src/qpu/api.rs`; workspace `Cargo.toml` (binds qcs-api-client-grpc 0.12.8 / openapi 0.13.8) | qcs-sdk-rust tag `python/v0.21.22` (commit `888056b`), latest release in the range pinned by pyQuil 4.17.0 (`>=0.20.1,<0.22`) | 2025-12-03 | https://github.com/rigetti/qcs-sdk-rust/tree/888056b624bfa6a0068f9aa78712ebee2d55cdfe/crates/python |
| PyPI release metadata for `pyquil` and `qcs-sdk-python` (release dates) | pyquil 4.17.0 uploaded 2025-10-08; qcs-sdk-python 0.21.22 uploaded 2025-12-03 | — | https://pypi.org/pypi/pyquil/json, https://pypi.org/pypi/qcs-sdk-python/json |

Notes on versions:
- By the cutoff, newer qcs-sdk-python releases existed (0.26.x; latest before cutoff 0.26.3 on 2026-05-27, tag `lib/v0.26.3`). pyQuil 4.17.0 cannot use them because it pins `<0.22`. I only listed the 0.26.3 `.pyi` files; `ExecutionResults.execution_duration_microseconds` is still there. I did not use 0.26.3 as evidence.
- pyQuil 4.18.0 / 4.19.0 were released after the cutoff (2026-08-19 / 2026-09-18), so I did not read them.

## Unversioned documentation (docs.rigetti.com)

docs.rigetti.com is a client-rendered Docusaurus site. The Wayback captures near the cutoff contain only an empty page shell, with no page text. Examples: `/qcs/` 20260728074448, `the-lifecycle-of-a-program` 20260714063749, `qcs-qpu-gateway` 20260714061731, `faq` 20260515011901. I tried to rebuild the July 2026 build from its archived JS chunks: `runtime~main.37d3bb52.js` was retrieved, but nearly all content chunks returned HTTP 404 from the archive. The live build hash (`main.92df276a.js`) differs from the archived July build (`main.d72dd560.js`), so the live pages may have changed since July. I therefore read every page below as the **current page, rendered in a browser on 2026-11-20**, and the CSV marks these rows `current page, no July 2026 snapshot`.

| Page | Closest Wayback capture (shell only) |
|---|---|
| https://docs.rigetti.com/qcs/guides/the-lifecycle-of-a-program | 20260714063749 |
| https://docs.rigetti.com/qcs/guides/how-programs-are-built-and-run/ | 20260515015120 |
| https://docs.rigetti.com/qcs/guides/how-programs-are-built-and-run/execution-and-request-timeouts | 20260421032704 |
| https://docs.rigetti.com/qcs/guides/benchmarking-and-fidelity | 20260421050004 |
| https://docs.rigetti.com/qcs/guides/the-rigetti-qcs-api | 20260607084141 |
| https://docs.rigetti.com/qcs/guides/qpus-vs-qvms | 20260714065028 |
| https://docs.rigetti.com/qcs/guides/how-to-use-rigetti-qpus | 20260929082859 (after cutoff) |
| https://docs.rigetti.com/qcs/faq | 20260515011901. The current page text includes "As of May 2026…" |
| https://docs.rigetti.com/qcs/guides/access-a-qpu/ | 20260407075603 |
| https://docs.rigetti.com/qcs/guides/access-a-qpu/qcs-qpu-gateway | 20260714061731 |
| https://docs.rigetti.com/qcs/guides/access-a-qpu/on-demand-access | not checked |
| https://docs.rigetti.com/qcs/guides/access-a-qpu/reserving-time-on-a-qpu | not checked |
| https://docs.rigetti.com/qcs/guides/access-a-qpu/qpu-maintenance | none |
| https://docs.rigetti.com/qcs/guides/quil/customizing-program-readout | 20260407075559 |
| https://docs.rigetti.com/qcs/guides/quil/manual-shot-count-and-nonrectangular-readout | none |
| https://docs.rigetti.com/qcs/glossary | 20260929082859 (after cutoff) |
| https://docs.rigetti.com/qcs/troubleshooting/gathering-diagnostics | 20260421040028 |
| https://docs.rigetti.com/qcs/references/qcs-client-configuration | 20260515011705 |
| https://docs.rigetti.com/qcs/references/qcs-api | 20260421035339. The page only links to the hosted spec. |
| https://docs.rigetti.com/sitemap.xml (current; used to list pages) | — |

## Access problems and other notes

- **Hosted API reference** (https://docs.api.qcs.rigetti.com/): the closest Wayback capture is 20260407073632, a Redoc page. I used the machine-readable `schema.yaml` at tag `openapi/v0.19.3` (2026-06-30) instead.
- **Job interface location:** the OpenAPI spec has no job endpoints. Its description says QPU access is "not yet provided directly by this HTTP API". Job submission, status, results and cancellation are gRPC only (`services.controller.Controller`). Translation is also gRPC (`services.translation.Translation`).
- **Docs vs proto:** the current docs page on manual shot count says `num_shots` metadata is no longer honoured on QPUs. The tag-`grpc/v0.18.3` proto still has `num_shots_value` on the translation request. Both are recorded under E3.
- **Wayback availability:** web.archive.org intermittently refused connections from this environment ("Failed to connect … port 443"). The in-browser tool could not reach web.archive.org at all (`ERR_CONNECTION_REFUSED`).
- **No login-gated content** was used: QCS web UI device pages, `qcs.rigetti.com` and the ISA JSON for live QPUs need an account and were not accessed. The only concrete ISA content I saw is the pyQuil test fixture `qcs-isa-Aspen-8.json`.
- **Excluded sources:** I did not open qmill-org content, `/workspaces/`, blogs or forums.
