# Google Quantum AI — sources read

Interfaces: Quantum Engine API `v1alpha1` (generated client
`cirq_google.cloud.quantum_v1alpha1` shipped in cirq-google) and Cirq / cirq-google 1.7.0.
Cutoff: 2026-07-19.

## Versioned sources (tag `v1.7.0`, commit de651a7, released 2026-06-30)

Base: `https://github.com/quantumlib/Cirq/blob/v1.7.0/` (read from a shallow clone of tag v1.7.0)

- `cirq-google/cirq_google/cloud/quantum_v1alpha1/types/quantum.py` (QuantumProgram, QuantumJob, SchedulingConfig, ExecutionStatus, DeviceConfigSelector/Key, QuantumResult, QuantumJobEvent, QuantumProcessor, QuantumProcessorConfig, QuantumCalibration)
- `cirq-google/cirq_google/cloud/quantum_v1alpha1/types/engine.py` (request/response messages, StreamError)
- `cirq-google/cirq_google/cloud/quantum_v1alpha1/services/quantum_engine_service/client.py`, `transports/base.py`, `transports/rest_base.py` (RPC list, REST URIs, `DEFAULT_CLIENT_INFO`)
- `cirq-google/cirq_google/engine/engine.py`, `engine_client.py`, `engine_job.py`, `engine_program.py`, `engine_processor.py`, `engine_result.py`, `processor_config.py`, `calibration.py`, `calibration_to_noise_properties.py`, `runtime_estimator.py`
- `cirq-google/cirq_google/workflow/quantum_runtime.py`
- `cirq-google/cirq_google/api/v2/program.proto`, `result.proto`, `run_context.proto`, `device.proto`, `metrics.proto`
- Docs source: `docs/google/access.md`, `engine.md`, `calibration.md`, `devices.md`, `specification.md`, `concepts.ipynb`, `best_practices.ipynb`, `qubit-placement.ipynb`

## Release notes and packages

- Release notes: https://github.com/quantumlib/Cirq/releases/tag/v1.7.0 (published 2026-06-30)
- Commit referenced in notes, #7935: https://github.com/quantumlib/Cirq/commit/61a6993b2a (removed old job-calibration doc snippet; issue https://github.com/quantumlib/Cirq/issues/7910)
- PyPI JSON: https://pypi.org/pypi/cirq-google/1.7.0/json (uploaded 2026-06-29, requires Python >=3.11)

## Unversioned web pages (quantumai.google)

- Wayback availability API returned these closest snapshots:
  - `engine`: 20260808134923. Loaded once with web_fetch; the content matches `docs/google/engine.md` at v1.7.0.
  - `calibration`: 20260607061434
  - `devices`: 20260722020141
  - `specification`: 20260808132812
  - `access`: 20260608211040
  - `best_practices`: 20260721035544
  - `concepts`: no snapshot
- **Access problems:** apart from the one `engine` load, web.archive.org returned empty responses or transport failures for these snapshots, including on retry. For this reason I used the docs source files at tag v1.7.0 as the cutoff version.
- I also read the current pages https://quantumai.google/cirq/google/calibration and https://quantumai.google/cirq/google/concepts (current pages, no July 2026 snapshot). The current calibration page is different from the v1.7.0 source: it uses `processor.get_config().calibration` and links a Willow spec sheet. I did not use it for CSV evidence. The CSV cites the v1.7.0 source instead.

## Notes

- Proto docstrings in the generated `quantum_v1alpha1` types are `-` (undocumented), so field semantics such as `Timing.started_time` and `completed_time` are not described there.
- The docs state that the Quantum Engine API is not publicly open and that access requires an approved list. No authenticated access was used.

## Revision 2026-11-20

Applied SOURCE-RULES.md (R-2, R-2a, R-2b).

- **Which pages lack a versioned source:** every quantumai.google page used as evidence has a source file in the Cirq repository at tag v1.7.0. This includes the Quantum Engine page, whose source is `docs/google/engine.md`. So none of the evidence pages is unversioned. The current calibration page I read earlier was not used for evidence and has its own source file, `docs/google/calibration.md`.
- **CDX retry for the Quantum Engine page**
  - Query: `https://web.archive.org/cdx/search/cdx?url=quantumai.google/cirq/google/engine&output=json&filter=statuscode:200`.
  - Snapshots returned: 20260123085133, 20260325103149, 20260514080527 and 20260808134923.
  - I fetched the closest pre-cutoff snapshot, https://web.archive.org/web/20260514080527/https://quantumai.google/cirq/google/engine (raw `id_` capture, HTTP 200).
  - The page is server-rendered HTML, so no headless browser was needed for R-2b; Playwright is not installed here.
  - Its text matches `docs/google/engine.md` at v1.7.0. It includes the "archived and can be downloaded later" and "only supported client" passages.
  - Fetches from web.archive.org were intermittent and needed several retries.
- **Other CDX results (not used for evidence):**
  - `concepts`: pre-cutoff snapshots exist, most recently 20260616195744. Its versioned source is `concepts.ipynb`.
  - `calibration`: the latest pre-cutoff snapshot is 20260607061434. Its versioned source is `calibration.md`.
  - `quantumai.google/hardware`, `willow-spec-sheet.pdf`, `cirq/google` and `access`: CDX returned no 200 captures from 2026 onward.

Changed rows:

- **Q3, QC1, QC2, QC3, QC4, QC5, QC6, QC7, QC9, QC10, C1, C2, C3:** only `cutoff_note` changed. It now starts with `[repo-source]`, because these rows cite `docs/google/*` at tag v1.7.0 under R-2a. The earlier text "Wayback snapshots could not be loaded" was removed or replaced. Evidence, fields and excerpts are unchanged.
- **E2:** I added the pre-cutoff snapshot URL of the Quantum Engine page to `evidence_url`. `cutoff_note` now starts with `[snap-before]` (snapshot 20260514080527, excerpt verified in it) and also names the `[repo-source]` file `docs/google/engine.md`. The excerpt is unchanged.
- **All other rows:** unchanged. They rely only on versioned SDK source or proto files at tag v1.7.0, so they need no tag.
