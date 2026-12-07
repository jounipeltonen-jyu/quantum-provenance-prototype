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

## Revision 2026-11-20

Applied SOURCE-RULES.md (R-1, R-2, R-2a, R-4). This section supersedes the earlier version and snapshot notes above where they differ.

### New and changed sources

**amazon-braket-sdk-python is now read at tag v1.124.0 (released 2026-07-14), per R-1.**
- The GitHub compare v1.123.0...v1.124.0 has 6 commits and touches only these files: CHANGELOG.md, README.md, doc/index.rst, `_sdk/_version.py`, `circuits/__init__.py`, `circuits/circuit.py` (adds circuit operation counting) and one new unit test.
- Every cited file has the same SHA-1 at both tags:
  - pyproject.toml
  - aws/aws_quantum_task.py, aws_session.py, aws_device.py, queue_information.py
  - tasks/analog_hamiltonian_simulation_quantum_task_result.py
  - ahs/analog_hamiltonian_simulation.py, atom_arrangement.py, discretization_types.py, driving_field.py, local_detuning.py, hamiltonian.py
- So the cited line numbers do not change. Only the URLs and version strings were updated.
- pyproject.toml still requires `amazon-braket-schemas>=1.27.0`. amazon-braket-schemas therefore stays at v1.31.0, the latest release on or before the cutoff (R-1a); 1.32.0 came out on 2026-07-29.

**docs.quera.com (R-4)**
- The host still does not resolve (no DNS).
- The CDX queries for `docs.quera.com/` and `https://docs.quera.com/` return `[]` (no captures). The prefix and domain CDX queries timed out after repeated attempts.
- Rows tagged `[source-gone]`: Q7, QC1, QC3, QC4, QC6. For these rows, Braket Aquila/AHS docs, schemas and Bloqade were used, as R-4 allows. Q7's note already recorded the unreachable host. QC1, QC3, QC4 and QC6 now use the Bloqade hardware-capabilities page as the QuEra-side substitute.

**Bloqade docs (R-2)**
- The old URL `queracomputing.github.io/bloqade-python/` and its `/latest/` page have no captures in CDX.
- `queracomputing.github.io/bloqade-analog/latest/` was last captured on 20251214.
- The Bloqade docs are now hosted at `bloqade.quera.com/latest/`, which has a capture on 20260719025912. I read these pre-cutoff snapshots:
  - Quick start (analog): https://web.archive.org/web/20260716200322/https://bloqade.quera.com/latest/quick_start/analog/
  - Hardware capabilities: https://web.archive.org/web/20260615144807/https://bloqade.quera.com/latest/analog/reference/hardware-capabilities/
  - API reference `builder/parallelize/` (snapshot 20260615135513): the page has a title but no body text in the archived HTML, so it was not cited.
  - `builder/backend/braket/` (snapshot 20260517182934): the fetch failed after retries.
- The earlier `[current]` reading of `queracomputing.github.io/bloqade-analog/v0.16.7/` is replaced by these snapshots and is no longer cited.

**Snapshot checks (R-2)**
- I checked with CDX that each cited Braket snapshot is the closest one on or before 2026-07-19.
- `toc-contents.json` has no captures, so E7 now cites the snapshot of the error-mitigation page itself instead of the table of contents: https://web.archive.org/web/20260710121444/https://docs.aws.amazon.com/braket/latest/developerguide/error-mitigation-ionq.html

### Changed rows

**All 41 rows** were rewritten in place, keeping the same order and header:
- In the SDK URLs, `blob/v1.123.0` became `blob/v1.124.0`.
- In the interface strings, "Amazon Braket SDK 1.123.0" became "1.124.0 (cited files byte-identical to v1.123.0)" and "SDK 1.123.0 requires >=1.27.0" became "SDK 1.124.0 requires >=1.27.0". The second string appears in every row that cites the schemas.
- `cutoff_note` now starts with R-2 tags and is rebuilt per row from the URLs that row cites:
  - `[snap-before]` for Wayback snapshots on or before the cutoff. This includes the rows with no URL (C4, C5, E4, S1, S5), because their searches covered those snapshots.
  - `[repo-source]` for the amazon-braket-examples notebooks at pre-cutoff commit e16191d.
  - `[source-gone]` as listed above.
  - No tag for rows that rely only on versioned sources: C3 and S3.

**Rows with content changes beyond the above:**
- **Q7:** added the Bloqade quick-start snapshot. It documents `save()`/`load()` of hardware results to a local JSON file and `fetch()` showing task ID, status and shots. Tagged `[source-gone]`.
- **QC1, QC3, QC4, QC6:** added the Bloqade hardware-capabilities snapshot with its static Aquila values (QC1: number_qubits_max 256; QC3: area and spacing values plus C6; QC4: Rabi, detuning and phase ranges and resolutions; QC6: time_max, time_resolution, time_delta_min). Also added `bloqade-analog` `submission/braket.py` L36-55: `get_capabilities()` reads the Braket paradigm and falls back to a local file. Tagged `[source-gone]`.
- **QC5, QC7:** added the GetDevice API Reference snapshot URL, because their conditions describe the values as part of the GetDevice `deviceCapabilities`. They are now tagged `[snap-before]` and no longer described as versioned-only.
- **E7:** replaced the sentence about the Developer Guide table of contents (which has no snapshot) with the snapshot of the 'Error mitigation techniques on IonQ devices' page.
