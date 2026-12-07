# QuEra (Amazon Braket) – sources read

Scope: QuEra Aquila reached through Amazon Braket (AHS program, Aquila device and result metadata). Cutoff 2026-07-19.

## Amazon Braket API Reference (API version 2019-09-01), Wayback snapshots
- GetQuantumTask – https://web.archive.org/web/20260711052455/https://docs.aws.amazon.com/braket/latest/APIReference/API_GetQuantumTask.html
- CreateQuantumTask – https://web.archive.org/web/20260711052500/https://docs.aws.amazon.com/braket/latest/APIReference/API_CreateQuantumTask.html
- GetDevice – https://web.archive.org/web/20260711052456/https://docs.aws.amazon.com/braket/latest/APIReference/API_GetDevice.html
- SearchQuantumTasks – https://web.archive.org/web/20260711052459/https://docs.aws.amazon.com/braket/latest/APIReference/API_SearchQuantumTasks.html
- QuantumTaskQueueInfo – https://web.archive.org/web/20260711002105/https://docs.aws.amazon.com/braket/latest/APIReference/API_QuantumTaskQueueInfo.html
- DeviceQueueInfo – https://web.archive.org/web/20260710222715/https://docs.aws.amazon.com/braket/latest/APIReference/API_DeviceQueueInfo.html
- botocore 1.43.51 (last release before cutoff) Braket service model: https://github.com/boto/botocore/blob/1.43.51/botocore/data/braket/2019-09-01/service-2.json (I used it to confirm the apiVersion and the GetQuantumTask, GetDevice and QuantumTaskSummary members.)

## Amazon Braket Developer Guide, Wayback snapshots
- Submit an analog program using QuEra Aquila – https://web.archive.org/web/20260704122550/https://docs.aws.amazon.com/braket/latest/developerguide/braket-quera-submitting-analog-program-aquila.html
- Hello AHS – https://web.archive.org/web/20260713141822/https://docs.aws.amazon.com/braket/latest/developerguide/braket-get-started-hello-ahs.html
- Analog Hamiltonian Simulation (overview) – https://web.archive.org/web/20260701052547/https://docs.aws.amazon.com/braket/latest/developerguide/braket-analog-hamiltonian-simulation.html
- Supported regions and devices (seed) – https://web.archive.org/web/20260717012306/https://docs.aws.amazon.com/braket/latest/developerguide/braket-devices.html
- Tracking quantum tasks from the SDK – https://web.archive.org/web/20260703081850/https://docs.aws.amazon.com/braket/latest/developerguide/braket-monitor-tasks-sdk.html
- EventBridge monitoring – https://web.archive.org/web/20260703081847/https://docs.aws.amazon.com/braket/latest/developerguide/braket-monitor-eventbridge.html
- CloudTrail logging – https://web.archive.org/web/20260701052541/https://docs.aws.amazon.com/braket/latest/developerguide/braket-ctlogs.html
- When will my quantum task run? – https://web.archive.org/web/20260701052542/https://docs.aws.amazon.com/braket/latest/developerguide/braket-task-when.html
- Developer Guide table of contents (current `toc-contents.json`, used only to find page names)

## amazon-braket-schemas-python, tag v1.31.0
This was the latest release before the cutoff (2026-06-19). SDK 1.123.0 requires `amazon-braket-schemas>=1.27.0`.
- src/braket/task_result/task_metadata_v1.py, analog_hamiltonian_simulation_task_result_v1.py, additional_metadata.py, quera_metadata_v1.py
- src/braket/ir/ahs/program_v1.py, atom_arrangement.py, hamiltonian.py, driving_field.py, local_detuning.py, physical_field.py, time_series.py
- src/braket/device_schema/quera/quera_ahs_paradigm_properties_v1.py, quera_device_capabilities_v1.py; device_capabilities.py, device_service_properties_v1.py, device_execution_window.py
- Base URL: https://github.com/amazon-braket/amazon-braket-schemas-python/blob/v1.31.0/src/braket/

## amazon-braket-sdk-python, tag v1.123.0
Released 2026-07-10. `_sdk/_version.py` reports 1.123.0.
- src/braket/aws/aws_quantum_task.py, aws_session.py, aws_device.py, queue_information.py
- src/braket/tasks/analog_hamiltonian_simulation_quantum_task_result.py
- src/braket/ahs/analog_hamiltonian_simulation.py, atom_arrangement.py, discretization_types.py, driving_field.py, local_detuning.py
- pyproject.toml (dependency pins)

## Official examples
These come from amazon-braket-examples at commit e16191da3aa116e825c2f12144735feee238daa0, the last commit before the cutoff (2026-07-17). The repository has no release tags.
- examples/analog_hamiltonian_simulation/01_Introduction_to_Aquila.ipynb
- examples/analog_hamiltonian_simulation/03_Parallel_tasks_on_Aquila.ipynb

## Bloqade (supplementary)
- PyPI JSON for `bloqade` and `bloqade-analog`, used only for release dates. At the cutoff, `bloqade` was at 0.34.0 and `bloqade-analog` at 0.16.9.
- QuEraComputing/bloqade-analog, tag v0.16.9. The seed repository github.com/QuEraComputing/bloqade-python redirects here.
  - src/bloqade/analog/submission/braket.py
  - src/bloqade/analog/submission/ir/braket.py
  - src/bloqade/analog/submission/ir/task_results.py
  - src/bloqade/analog/submission/ir/parallel.py
  - src/bloqade/analog/task/braket.py
  - Also downloaded: task/base.py, submission/quera.py, task/quera.py, submission/ir/task_specification.py
- Bloqade docs: https://queracomputing.github.io/bloqade-analog/v0.16.7/ search index, read from the current page (no July 2026 snapshot). v0.16.7 is the "latest" alias. The `home/submission/` page only says "This page is a work in progress!"

## Access problems
- **docs.quera.com (seed):** the host did not resolve (DNS failure from this environment and through the fetch tool). The Wayback availability API and the CDX query returned no 2026 snapshot, so nothing from it was read.
- **queracomputing.github.io/bloqade-python/ (seed):** returns 404. The docs have moved to queracomputing.github.io/bloqade-analog/, which had no Wayback snapshot, so the current page was used.
- **pypi.org/project/bloqade/ (seed):** I used the PyPI JSON API for release history instead of the HTML snapshot (20260606).
- **Wayback fetch errors:** several Wayback requests failed with connection errors at first and needed retries. The Braket API Reference `Welcome.html` and `API_ActionMetadata.html` could not be fetched, so the botocore service model was used to confirm the API version.
- **Aquila console page:** the Aquila developer-guide page sends readers to the console device page ("Calibration" tab) for the paradigm JSON. That page requires an AWS login and was not read.
- **Job runs:** no authenticated API calls or task runs were made.
