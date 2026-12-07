# Amazon Braket – sources read (verification cutoff 2026-07-19)

Interfaces assessed: Braket service API (API Reference, API version 2019-09-01); Amazon Braket SDK 1.123.0.

## API Reference (Wayback snapshots, closest to 2026-07-19)
- GetQuantumTask – https://web.archive.org/web/20260711052455/https://docs.aws.amazon.com/braket/latest/APIReference/API_GetQuantumTask.html
- GetDevice – https://web.archive.org/web/20260711052456/https://docs.aws.amazon.com/braket/latest/APIReference/API_GetDevice.html
- CreateQuantumTask – https://web.archive.org/web/20260711052500/https://docs.aws.amazon.com/braket/latest/APIReference/API_CreateQuantumTask.html
- GetJob – https://web.archive.org/web/20260711052459/https://docs.aws.amazon.com/braket/latest/APIReference/API_GetJob.html
- SearchQuantumTasks – https://web.archive.org/web/20260711052459/https://docs.aws.amazon.com/braket/latest/APIReference/API_SearchQuantumTasks.html
- ActionMetadata (20260711103342), QuantumTaskQueueInfo (20260711002105), Association (20260711100121), QuantumTaskSummary (20260711063018), AlgorithmSpecification (20260711051739), ContainerImage (20260716150817), DeviceQueueInfo (20260710222715), JobEventDetails (20260718162956), ProgramSetValidationFailure (20260711044435), CommonParameters (20260702113052) – same URL pattern `https://web.archive.org/web/<ts>/https://docs.aws.amazon.com/braket/latest/APIReference/<Page>.html`
- ExperimentalCapabilities – https://docs.aws.amazon.com/braket/latest/APIReference/API_ExperimentalCapabilities.html (current page, no July 2026 snapshot retrievable; 5 Wayback attempts failed)
- Welcome – https://docs.aws.amazon.com/braket/latest/APIReference/Welcome.html (current page, no July 2026 snapshot retrievable)

## Service model
- botocore 1.43.51 (released 2026-07-17), `botocore/data/braket/2019-09-01/service-2.json` – https://github.com/boto/botocore/blob/1.43.51/botocore/data/braket/2019-09-01/service-2.json (API version, operation list, GetQuantumTask/GetDevice response members)

## Developer Guide (Wayback snapshots)
- braket-devices (20260717012306), braket-submit-tasks (20260718153705), braket-submit-to-qpu (20260701052551), braket-compiled-circuits-inspecting (20260701052556), braket-openqasm-rewire-qubits (20260701052540), braket-openqasm-verbatim-compilation (20260704122922), braket-task-when (20260701052542), braket-error-mitigation (20260717012306), error-mitigation-ionq (20260710121444), braket-monitor-tasks-sdk (20260703081850), braket-monitor-console (20260701052541), braket-monitor-eventbridge (20260703081847), braket-monitor-metrics (20260701052550), braket-ctlogs (20260701052541), braket-monitor-logging (20260701052549), braket-pricing (20260704122328), braket-batching-tasks (20260703081849), braket-experimental-capabilities (20260704122548), braket-jobs-concepts (20260701052547), braket-jobs-script-environment (20260701052543), braket-jobs-api (20260701052552), braket-jobs-parametric-compilation (20260715203456), braket-how-it-works (20260701052547), braket-terms (20260701052553), braket-quotas (20260701052538), doc-history (20260701052540) – URL pattern `https://web.archive.org/web/<ts>/https://docs.aws.amazon.com/braket/latest/developerguide/<page>.html`
- braket-s3-bucket-support – https://docs.aws.amazon.com/braket/latest/developerguide/braket-s3-bucket-support.html (current page, no July 2026 snapshot: Wayback returned 404)
- Developer Guide TOC (current, used only for page discovery): https://docs.aws.amazon.com/braket/latest/developerguide/toc-contents.json

## amazon-braket-schemas-python, tag v1.31.0
Version choice: latest PyPI release before the cutoff (1.31.0, 2026-06-19; 1.32.0 released 2026-07-29). SDK 1.123.0 requires `amazon-braket-schemas>=1.27.0`.
Files read under https://github.com/amazon-braket/amazon-braket-schemas-python/blob/v1.31.0/src/braket/ :
- task_result/: additional_metadata.py, task_metadata_v1.py, gate_model_task_result_v1.py, aqt_metadata_v1.py, ionq_metadata_v1.py, iqm_metadata_v1.py, rigetti_metadata_v1.py, oqc_metadata_v1.py, quera_metadata_v1.py, simulator_metadata_v1.py, program_set_task_metadata_v1.py, program_set_task_result_v1.py, program_result_v1.py, program_set_executable_result_v1.py, program_set_executable_failure_v1.py, analog_hamiltonian_simulation_task_result_v1.py
- device_schema/: device_capabilities.py, device_service_properties_v1.py, device_action_properties.py, gate_model_qpu_paradigm_properties_v1.py, gate_model_parameters_v1.py, common/gate_model_device_parameters_v1.py, standardized_gate_model_qpu_device_properties_v1/v2/v3.py, ionq/ionq_device_capabilities_v1.py, ionq/ionq_provider_properties_v1.py, ionq/ionq_device_parameters_v1.py, iqm/iqm_device_capabilities_v1.py, iqm/iqm_provider_properties_v1.py, rigetti/rigetti_device_capabilities_v2.py, rigetti/rigetti_provider_properties_v2.py, aqt/aqt_device_capabilities_v1.py, aqt/aqt_provider_properties_v1.py, quera/quera_device_capabilities_v1.py, quera/quera_ahs_paradigm_properties_v1.py, error_mitigation/debias.py, pulse/native_gate_calibrations_v1.py

## amazon-braket-sdk-python, tag v1.123.0 (released 2026-07-10)
Files read under https://github.com/amazon-braket/amazon-braket-sdk-python/blob/v1.123.0/ :
- pyproject.toml, CHANGELOG.md (release notes up to v1.123.0)
- src/braket/_sdk/_version.py, aws/aws_quantum_task.py, aws/aws_device.py, aws/aws_session.py, aws/aws_quantum_job.py, aws/queue_information.py, tasks/gate_model_quantum_task_result.py, tasks/program_set_quantum_task_result.py, tracking/tracker.py, jobs/metrics.py, jobs/image_uris.py, circuits/circuit.py, circuits/compiler_directives.py
- PyPI release dates: https://pypi.org/pypi/amazon-braket-sdk/json, https://pypi.org/pypi/amazon-braket-schemas/json, https://pypi.org/pypi/botocore/json

## Access problems / notes
- Wayback Machine was intermittently unreachable (curl exit 7/timeouts); pages were fetched with retries. No `20260719` snapshot exists for most pages; the closest earlier snapshot (2026-07-01..2026-07-18) was used as redirected by Wayback.
- Seed URLs https://aws.amazon.com/braket/pricing/ and the docs landing pages were not needed for attribute evidence (pricing page is marketing/pricing content).
- No login-gated pages were needed. No Braket-side retention period for task metadata/results was found in the pages read.

## Revision 2026-11-20

Applied SOURCE-RULES.md (R-1, R-2). Supersedes the SDK version and the three "current page" entries above.

### Source changes
- **Amazon Braket SDK 1.123.0 → 1.124.0 (R-1; tag v1.124.0, released 2026-07-14).** Diff `v1.123.0...v1.124.0` (https://github.com/amazon-braket/amazon-braket-sdk-python/compare/v1.123.0...v1.124.0) touches only CHANGELOG.md, README.md, doc/index.rst, src/braket/_sdk/_version.py, src/braket/circuits/__init__.py, src/braket/circuits/circuit.py and a new unit test. Of the cited files only `circuits/circuit.py` changed: new `QubitMatch` enum and `Circuit.count()` method ("count circuit operation on circuit or given qubits", CHANGELOG v1.124.0); line shifts depth L157→L169, instructions L171→L183, from_ir L1368→L1484; qubit_count at L234; count at L286. aws_quantum_task.py, aws_device.py, aws_session.py, aws_quantum_job.py, gate_model_quantum_task_result.py, tracker.py, jobs/metrics.py are unchanged (same line numbers; only the tag in URLs changed).
- **amazon-braket-schemas:** SDK 1.124.0 pyproject.toml still requires `amazon-braket-schemas>=1.27.0`; latest release on or before 2026-07-19 remains 1.31.0 → kept tag v1.31.0.
- **R-2 snapshot check via CDX** (`https://web.archive.org/cdx/search/cdx?url=<url>&to=20260719235959&filter=statuscode:200`): every snapshot URL already cited is the last capture on or before 2026-07-19.
- **Previously current pages, retried:**
  - API_ExperimentalCapabilities → https://web.archive.org/web/20260711005845/https://docs.aws.amazon.com/braket/latest/APIReference/API_ExperimentalCapabilities.html [snap-before]; content identical to the current page.
  - API Reference Welcome → https://web.archive.org/web/20260716124432/https://docs.aws.amazon.com/braket/latest/APIReference/Welcome.html [snap-before]; states "This document was last published on July 16, 2026."
  - braket-s3-bucket-support → CDX lists no captures at all (before or after the cutoff); still read as the current page https://docs.aws.amazon.com/braket/latest/developerguide/braket-s3-bucket-support.html [current] (re-fetched 2026-11-20, same text).

### Changed rows
- **Q1:** SDK URLs and interface moved to tag v1.124.0. Updated the circuit.py anchor (from_ir L1484) and added `Circuit.count()` (L286) to evidence_url, field_or_path, excerpt and conditions. Reason: new 1.124.0 client-side operation-count method.
- **Q6:** Moved to tag v1.124.0, instructions anchor L183. Added `Circuit.count()` to evidence_url, field_or_path and conditions. Reason: same as Q1.
- **Q2, Q3, Q4, Q5, QC3, QC6, QC9, C2, E4, E5, E6, E8, S2, S4, S6, S7:** SDK tag v1.123.0 → v1.124.0 in evidence_url and/or interface_and_version.
  - Q3 and Q5: circuit.py anchors updated (depth L169, instructions L183).
  - Q4: qubit_count anchor L234 added.
  - Reason: R-1.
- **C3, E1:** API_ExperimentalCapabilities URL changed from the current page to the 2026-07-11 snapshot. Reason: R-2.
- **S3:** API Reference Welcome URL changed to the 2026-07-16 snapshot, and a note on its publication date was added to searched_not_found. Reason: R-2.
- **All 41 rows, cutoff_note:** R-2 tag added at the start of the note.
  - [snap-before]: every row that cites a Wayback snapshot.
  - [snap-before] [current]: E2, because it also relies on the S3-bucket page.
  - Q2, Q3, Q5 now say "Versioned sources only…" with no tag. They cite only schemas/SDK tags; their earlier note had wrongly described snapshots.
  - Reason: R-2 and the revision procedure.
