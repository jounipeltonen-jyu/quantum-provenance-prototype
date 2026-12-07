# Pasqal — sources read

Verification cutoff: 2026-07-19. Interfaces assessed: Pasqal Cloud OpenAPI 3.0.2, `pasqal-cloud` 0.23.0, Pulser 1.8.0.

## SDK / library source (release tags)

- `pasqal-cloud` at tag `0.23.0` (commit 3417a367; PyPI upload 2026-06-30): https://github.com/pasqal-io/pasqal-cloud/tree/0.23.0
  - `pasqal-cloud/pasqal_cloud/job.py`, `batch.py`, `http_client.py`, `pasqal_cloud_client.py`, `pasqal_cloud_connection.py`, `utils/jsend.py`, `endpoints.py`, `device/device_types.py`, `device/configuration/{base_config,emu_free,emu_tn,result_type}.py`
  - `CHANGELOG.md`, `README.md`, `docs/advanced-usage/use-cloud-client.md` (at tag)
  - Note: at 0.23.0 `pulser-pasqal` is merged into this repo; `pulser-pasqal` 0.23.0 is a deprecation shim pinned to pasqal-cloud 0.22.0.
- Pulser at tag `v1.8.0` (commit 39ca3ba7; GitHub release 2026-05-04): https://github.com/pasqal-io/Pulser/tree/v1.8.0
  - `pulser-core/pulser/devices/_device_datacls.py`, `noise_model.py`, `channels/base_channel.py`, `json/abstract_repr/serializer.py`, `json/abstract_repr/schemas/{sequence,device,results,config}-schema.json`, `backend/{remote,qpu,results}.py`, `result.py`, `sequence/{sequence,metadata}.py`, `register/{mappable_reg,register,_layout_gen}.py`
- Release notes: https://github.com/pasqal-io/Pulser/releases/tag/v1.8.0 ; pasqal-cloud CHANGELOG at tag 0.23.0.
- PyPI release dates: https://pypi.org/pypi/pasqal-cloud/json , https://pypi.org/pypi/pulser/json

## API reference (docs.pasqal.com, Internet Archive snapshots)

Snapshot = latest Wayback capture on or before 2026-07-19 unless noted.

- Core API overview ("public_apis.core_fast.main (0.1.0)", "OpenAPI version: 3.0.2"): https://web.archive.org/web/20260517022033/https://docs.pasqal.com/cloud/api/core/
- Get Job `GET /api/v2/jobs/{job_id}`: https://web.archive.org/web/20260517025132/https://docs.pasqal.com/cloud/api/core/operations/get_job_api_v2_jobs__job_id__get/
- Get Batch `GET /api/v2/batches/{batch_id}`: https://web.archive.org/web/20260711021530/https://docs.pasqal.com/cloud/api/core/operations/get_batch_api_v2_batches__batch_id__get/
- Get Jobs `GET /api/v2/jobs`: https://web.archive.org/web/20260313164039/https://docs.pasqal.com/cloud/api/core/operations/get_jobs_api_v2_jobs_get/ (field list); field descriptions quoted from post-cutoff snapshot https://web.archive.org/web/20260813083004/https://docs.pasqal.com/cloud/api/core/operations/get_jobs_api_v2_jobs_get/ (same field set)
- Get Job Results Link: https://web.archive.org/web/20260711030651/https://docs.pasqal.com/cloud/api/core/operations/get_job_results_link_api_v1_jobs__job_id__results_link_get/
- Get Batch Results Link: https://web.archive.org/web/20260313174751/https://docs.pasqal.com/cloud/api/core/operations/get_batch_results_link_api_v1_batches__batch__id__results_link_get/
- Get Full Results / Get Results (batch): https://web.archive.org/web/20260608020123/https://docs.pasqal.com/cloud/api/core/operations/get_full_results_api_v1_batches__batch__id__full_results_get/ , https://web.archive.org/web/20260711014544/https://docs.pasqal.com/cloud/api/core/operations/get_results_api_v1_batches__batch__id__results_get/ (response schema not specified)
- Create Batch: https://web.archive.org/web/20260711020043/https://docs.pasqal.com/cloud/api/core/operations/create_batch_api_v1_batches_post/
- Add Jobs: https://web.archive.org/web/20260711014839/https://docs.pasqal.com/cloud/api/core/operations/add_jobs_api_v2_batches__batch_id__jobs_post/
- Get All Batches: https://web.archive.org/web/20260414151557/https://docs.pasqal.com/cloud/api/core/operations/get_all_batches_api_v1_batches_get/
- Rebatch: https://web.archive.org/web/20260414150644/https://docs.pasqal.com/cloud/api/core/operations/rebatch_jobs_api_v1_batches__batch__id__rebatch_post/
- Get Devices v2: https://web.archive.org/web/20260414153756/https://docs.pasqal.com/cloud/api/core/operations/get_devices_api_v2_devices_get/
- Get Public Devices v1: https://web.archive.org/web/20260414154108/https://docs.pasqal.com/cloud/api/core/operations/get_public_devices_api_v1_devices_get/
- Get Public Device Specs: https://web.archive.org/web/20260711015151/https://docs.pasqal.com/cloud/api/core/operations/get_public_device_specs_api_v1_devices_public_specs_get/
- Get Device Specs By Device Type: only snapshot found is post-cutoff https://web.archive.org/web/20260813091845/https://docs.pasqal.com/cloud/api/core/operations/get_device_specs_by_device_type_api_v1_devices_specs__device_type__get/ (current page also read)
- Get Status History: https://web.archive.org/web/20260313165254/https://docs.pasqal.com/cloud/api/core/operations/get_status_history_api_v1_devices__device_type__status_history_get/
- Get Queue: https://web.archive.org/web/20260517030108/https://docs.pasqal.com/cloud/api/core/operations/get_queue_api_v1_devices__dt_name__queue_get/
- Get Workload v2: https://web.archive.org/web/20260608021457/https://docs.pasqal.com/cloud/api/core/operations/get_workload_api_v2_workloads__workload_id__get/
- Create Workload: https://web.archive.org/web/20260608020920/https://docs.pasqal.com/cloud/api/core/operations/create_workload_api_v1_workloads_post/
- Billing API overview: https://web.archive.org/web/20260711023948/https://docs.pasqal.com/cloud/api/billing/
- Billing Get Contract Jobs History: only post-cutoff snapshot https://web.archive.org/web/20260813093134/https://docs.pasqal.com/cloud/api/billing/operations/get_contract_jobs_history_api_v1_contracts__project_id__jobs_get/

## Narrative documentation (snapshots)

- Send a job to Fresnel: https://web.archive.org/web/20260711025618/https://docs.pasqal.com/cloud/fresnel-job/
- Batches of jobs: https://web.archive.org/web/20260517023854/https://docs.pasqal.com/cloud/batches/
- Run your first job: https://web.archive.org/web/20260517031821/https://docs.pasqal.com/cloud/first-job/
- Emulators: https://web.archive.org/web/20260517021813/https://docs.pasqal.com/cloud/emulators/
- Understand your sequence: https://web.archive.org/web/20260608023255/https://docs.pasqal.com/cloud/sequence/
- Glossary: https://web.archive.org/web/20260608020420/https://docs.pasqal.com/cloud/glossary/
- Cloud SDK usage, Batches & Jobs: https://web.archive.org/web/20260608025843/https://docs.pasqal.com/cloud/pasqal-cloud/usage/batches_jobs/
- Third-party integration: https://docs.pasqal.com/cloud/third-party-integration/ (current page, no July 2026 snapshot; page text did not extract, not used)

## Live API response (current, not as of cutoff)

- `GET https://apis.pasqal.cloud/core-fast/api/v1/devices/public-specs` (unauthenticated), read 2026-11-20: device types FRESNEL_CAN1 and FRESNEL; used only to show which spec fields are populated (e.g. `default_noise_model`, `pulser_version` 1.8.0). Values are current, not July 2026.

## Access problems / notes

- The raw OpenAPI JSON was not found at `https://apis.pasqal.cloud/core-fast/{openapi.json,docs,api/openapi.json,api/docs,api/v1/openapi.json}` (all 404); the rendered OpenAPI reference on docs.pasqal.com was used instead.
- The Wayback CDX/availability API was intermittently unresponsive; a few pages needed retries. Some operation pages only have snapshots after the cutoff (noted above). The 2026-05-17 Get Job snapshot has no field descriptions; descriptions for the same fields were taken from the July 2026 Get Batch / Create Batch snapshots.
- The rendered API docs do not show response schemas for `GET /api/v1/batches/{id}/full_results` and `/results`.
- `logs_link` content and User Portal logs require login; not inspected.
