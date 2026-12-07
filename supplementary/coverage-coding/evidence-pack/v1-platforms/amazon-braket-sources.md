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
