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
