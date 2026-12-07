# qBraid: sources read

Interfaces assessed: qBraid Runtime API (v2, base URL `https://api-v2.qbraid.com/api/v1`) and qBraid SDK 0.12.2. The aggregator's common interface is `QbraidProvider` / `QbraidDevice` / `QbraidJob`, backed by `qbraid_core.services.runtime.QuantumRuntimeClient`. Verification cutoff: 2026-07-19.

## SDK source (read at the release tag)

- qBraid SDK, tag `v0.12.2`, commit a0ebd3784c883c66e82dd33c284f5e67792a1c39, dated 2026-07-11. PyPI release 0.12.2 uploaded 2026-07-11.
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/native/provider.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/native/device.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/native/job.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/job.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/result.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/result_data.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/device.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/profile.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/ionq/provider.py (basis gates; characterization lookup)
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/runtime/loader.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/qbraid/programs/gate_model/_model.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/tests/runtime/_resources.py (mock API payloads for Equal1 and SV1)
  - https://github.com/qBraid/qBraid/blob/v0.12.2/tests/runtime/native/test_equal1_runtime.py
  - https://github.com/qBraid/qBraid/blob/v0.12.2/pyproject.toml, requirements.txt (`qbraid-core>=0.3.3,<0.4.0`)
- Release notes: https://github.com/qBraid/qBraid/blob/v0.12.2/CHANGELOG.md (sections 0.12.2 / 2026-07-11, 0.12.1 / 2026-05-17).

## qbraid-core (the runtime client and Pydantic schemas used by the SDK)

- qbraid-core 0.3.7 wheel from PyPI (https://pypi.org/project/qbraid-core/0.3.7/, uploaded 2026-07-17). This is the latest release before the cutoff that satisfies the SDK's `>=0.3.3,<0.4.0` pin. Files read:
  - `qbraid_core/services/runtime/client.py`
  - `qbraid_core/services/runtime/schemas/job.py`
  - `qbraid_core/services/runtime/schemas/result.py`
  - `qbraid_core/services/runtime/schemas/device.py`
  - `qbraid_core/services/runtime/schemas/enums.py`
  - `qbraid_core/services/runtime/schemas/group.py`
  - `qbraid_core/sessions.py` (User-Agent)
- Compared these against 0.3.3, 0.3.4, 0.3.5 and 0.3.6 wheels from PyPI. `get_device_calibrations` (`GET /devices/{qrn}/calibrations`), `DeviceCalibration`/`QubitCalibration`/`EdgeEntry` and `RuntimeDevice.topology` first appear in 0.3.4 (2026-06-08). They are absent from 0.3.3.
- I did not find a public GitHub repository for qbraid-core, so I read the PyPI distribution instead.

## API reference / OpenAPI (Internet Archive)

- OpenAPI spec `https://web.archive.org/web/20260518090240/https://docs.qbraid.com/openapi-v2.json`: the only pre-cutoff snapshot ("qBraid Runtime API", version "2"). No snapshot exists for 2026-07-19.
- Get Job Result: https://web.archive.org/web/20260518093044/https://docs.qbraid.com/v2/api-reference/rest/get-quantum-jobs-result.md
- Get Job: https://web.archive.org/web/20260607050214/https://docs.qbraid.com/v2/api-reference/rest/get-quantum-jobs
- API Overview: https://web.archive.org/web/20260720072350/https://docs.qbraid.com/v2/api-reference/user-guide/overview. This is the closest snapshot to the cutoff (one day after). Its navigation lists Get Device, Get All Devices, Get Job, Get All Jobs, Create Job, Get Job Result, Get Job Program, Cancel Job, Delete Job and Delete Multiple Jobs. It has no calibrations, compiled-program or group endpoints.
- Get Job Program: https://web.archive.org/web/20260809131747/https://docs.qbraid.com/v2/api-reference/rest/get-job-program. Its navigation matches the 2026-07-20 snapshot.
- Create Job: https://web.archive.org/web/20260809134257/https://docs.qbraid.com/v2/api-reference/rest/post-quantum-jobs
- `https://docs.qbraid.com/api-reference` (seed): the archive has no snapshot.

## SDK documentation (Internet Archive)

- QbraidProvider: https://web.archive.org/web/20260518094236/https://docs.qbraid.com/v2/sdk/user-guide/providers/native.md and https://web.archive.org/web/20260727061656/https://docs.qbraid.com/v2/sdk/user-guide/providers/native. The second is the closest snapshot after the cutoff; its navigation already lists "Device calibrations and connectivity".
- Job Execution (batch/group): https://web.archive.org/web/20260518091325/https://docs.qbraid.com/v2/sdk/user-guide/providers/native/jobs.md
- Device calibrations and connectivity: https://web.archive.org/web/20260809140742/https://docs.qbraid.com/v2/sdk/user-guide/providers/native/calibrations.md. The earliest snapshot is 2026-08-09, after the cutoff. The page says it requires a pre-release qbraid.
- Runtime Components: https://web.archive.org/web/20260720073309/https://docs.qbraid.com/v2/sdk/user-guide/runtime/components
- BraketProvider (incl. "Via qBraid Runtime API"): https://web.archive.org/web/20260720065231/https://docs.qbraid.com/v2/sdk/user-guide/providers/aws

## Current pages (post-cutoff; used only to mark what appeared later)

- `https://docs.qbraid.com/openapi-v2.json` (fetched 2026-11-20). It adds `/jobs/{job_qrn}/compiled-program`, `/jobs/{job_qrn}/program/ascii`, `/devices/{device_qrn}/calibrations`, job-group endpoints and others. No July 2026 snapshot exists.
- `https://docs.qbraid.com/v2/sdk/user-guide/providers/managing-jobs.md` (fetched 2026-11-20). It describes `job.compiled_program()`, which is not in SDK 0.12.2. The archive has no snapshot.
- `https://docs.qbraid.com/llms.txt` (fetched 2026-11-20): page index only.

## Access problems

- web.archive.org intermittently refused connections and CDX queries timed out. I retried until the files above downloaded. The 2026-07-27 native page came back gzip-compressed and I decompressed it locally.
- No snapshot exists on 2026-07-19 itself for any page, so I used the closest snapshots and noted their dates in `cutoff_note`.
- `https://sdk.qbraid.com/` and `https://pypi.org/project/qbraid/` (seeds): I used PyPI only for release dates and files. The SDK API stubs were not needed beyond the tag source.
- I did not use any authenticated access or run any jobs.

## Revision 2026-11-20

This revision applies the R-2 snapshot rules in SOURCE-RULES.md. I looked up snapshots with the CDX API (`to=20260719`, status 200). I read these pre-cutoff snapshots and extracted their text from the archived HTML:

- Get Job Program: https://web.archive.org/web/20260518091835/https://docs.qbraid.com/v2/api-reference/rest/get-job-program. It replaces the 2026-08-09 snapshot; the content is the same and there is a qasm3 example.
- API Overview: https://web.archive.org/web/20260607052705/https://docs.qbraid.com/v2/api-reference/user-guide/overview. It replaces the 2026-07-20 snapshot. Its navigation lists only Devices (Get Device, Get All Devices) and Jobs (Get, Get All, Create, Result, Program, Cancel, Delete, Delete Multiple). There are no calibrations, compiled-program or group endpoints.
- Create Job: https://web.archive.org/web/20260518101203/https://docs.qbraid.com/v2/api-reference/rest/post-quantum-jobs. It replaces the 2026-08-09 snapshot.
- BraketProvider: https://web.archive.org/web/20260607042256/https://docs.qbraid.com/v2/sdk/user-guide/providers/aws. It replaces the 2026-07-20 snapshot. It has the same "Via qBraid Runtime API" Debias example and the same qubit-rewiring text.
- QbraidProvider: https://web.archive.org/web/20260607051310/https://docs.qbraid.com/v2/sdk/user-guide/providers/native. It replaces the 2026-07-27 snapshot. It has the same runtime_options pass-through text, the Azure "no-opt" example and the IonQ noise-seed example. Its navigation has no calibrations page.
- Runtime Components: https://web.archive.org/web/20260624172518/https://docs.qbraid.com/v2/sdk/user-guide/runtime/components. It replaces the 2026-07-20 snapshot and is now cited in Q1.
- The calibrations doc (`.../providers/native/calibrations(.md)`) has no snapshot on or before the cutoff, so it stays at 2026-08-09 and is tagged [snap-after].
- Managing jobs (`.../providers/managing-jobs.md`) and the current openapi-v2.json have no archived copy before the cutoff, so they are tagged [current].
- The other cited snapshots were confirmed as the closest on or before the cutoff: openapi-v2.json 20260518090240, Get Job 20260607050214, Get Job Result `.md` 20260518093044, native `.md` 20260518094236, native/jobs `.md` 20260518091325.

Rows I changed in content (evidence_url, conditions, excerpt and/or cutoff_note):

- **Q1–Q6:** the Get Job Program URL now points to the 2026-05-18 snapshot. Q1 also adds the Runtime Components 2026-06-24 snapshot, as the source for the client-side transpile/prepare steps.
- **QC2:**
  - The navigation check now uses the pre-cutoff 2026-06-07 snapshot.
  - It states that the calibrations endpoint is absent from the pre-cutoff OpenAPI and appears in published OpenAPI and docs only after the cutoff.
  - I added the 2026-05-18 OpenAPI URL.
  - Tags: [snap-after] [current] [snap-before].
- **QC3:** it states that `coupling_map` and the calibrations doc are post-cutoff only. Tags: [snap-after] [current].
- **QC5, QC7:** I added a note that calibration documentation exists only after the cutoff. Tag: [snap-after].
- **QC6:** it states that gate lengths appear only after the cutoff (current OpenAPI). I added the 2026-05-18 OpenAPI URL. Tags: [current] [snap-before].
- **QC10:** I added a note that the calibrations endpoint is documented only after the cutoff and is reachable through qbraid-core 0.3.7 client code. Tags: [snap-after] [current] [snap-before].
- **C1:**
  - The aws URL and excerpt date now point to the 2026-06-07 snapshot.
  - The compiled-program statement is now based on the pre-cutoff OpenAPI (2026-05-18) and navigation (2026-06-07). The endpoint and `job.compiled_program()` appear only after the cutoff.
  - Tags: [snap-before] [current].
- **C2:** the Get Job Program URL now points to the 2026-05-18 snapshot, with the same compiled-program statement as C1. Tags: [snap-before] [current].
- **C3:** I added the native 2026-06-07 snapshot URL, and the note now cites the pre-cutoff snapshots instead of 2026-07-27. Tag: [snap-before].
- **C4:** the native URL now points to the 2026-06-07 snapshot instead of 2026-07-27. Tag: [snap-before].
- **E1:** the Create Job URL now points to the 2026-05-18 snapshot. Tag: [snap-before].
- **E5:** the navigation statement now refers to the pre-cutoff 2026-06-07 snapshot. Tag: [snap-before].
- **E7:** the aws URL now points to the 2026-06-07 snapshot. Tag: [snap-before].
- **S3:** the Overview URL now points to the 2026-06-07 snapshot. Tag: [snap-before].
- **S4:** I added the tag, because the row also cites the searched 2026-05-18 OpenAPI snapshot. Tag: [snap-before].
- **S7:** it states that the compiled-program endpoint (404 wording) exists only after the cutoff. Tags: [snap-before] [current].

Rows I changed only by adding the tag: their `cutoff_note` already described snapshots, so it now starts with [snap-before] and lists the pre-cutoff snapshot dates.
- Q7, QC1, QC4, QC8, QC9
- C5, C6
- E2, E3, E4, E6, E8, E9, E10, E11
- S1, S2, S5, S6

Release versions are unchanged under R-1/R-1a:
- qBraid SDK 0.12.2 is the latest stable release on or before the cutoff; 0.12.3 existed only as dev builds.
- qbraid-core 0.3.7 is the latest release within the SDK pin (`>=0.3.3,<0.4.0`) on or before the cutoff.
