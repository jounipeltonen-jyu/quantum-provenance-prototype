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
- Get Jobs `GET /api/v2/jobs`: https://web.archive.org/web/20260313164039/https://docs.pasqal.com/cloud/api/core/operations/get_jobs_api_v2_jobs_get/ (see Revision 2026-11-20; post-cutoff 2026-08-13 snapshot no longer used)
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
- Get Device Specs By Device Type: https://web.archive.org/web/20260414154130/https://docs.pasqal.com/cloud/api/core/operations/get_device_specs_by_device_type_api_v1_devices_specs__device_type__get/ (see Revision 2026-11-20)
- Get Status History: https://web.archive.org/web/20260313165254/https://docs.pasqal.com/cloud/api/core/operations/get_status_history_api_v1_devices__device_type__status_history_get/
- Get Queue: https://web.archive.org/web/20260517030108/https://docs.pasqal.com/cloud/api/core/operations/get_queue_api_v1_devices__dt_name__queue_get/
- Get Workload v2: https://web.archive.org/web/20260608021457/https://docs.pasqal.com/cloud/api/core/operations/get_workload_api_v2_workloads__workload_id__get/
- Create Workload: https://web.archive.org/web/20260608020920/https://docs.pasqal.com/cloud/api/core/operations/create_workload_api_v1_workloads_post/
- Billing API overview: https://web.archive.org/web/20260711023948/https://docs.pasqal.com/cloud/api/billing/
- Billing Get Contract Jobs History: https://web.archive.org/web/20260517031727/https://docs.pasqal.com/cloud/api/billing/operations/get_contract_jobs_history_api_v1_contracts__project_id__jobs_get/ (see Revision 2026-11-20)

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

## Revision 2026-11-20

Applied SOURCE-RULES.md (R-1, R-2). R-1 check: pasqal-cloud 0.23.0 (2026-06-30) and Pulser 1.8.0 (2026-05-04) are the latest stable releases on or before 2026-07-19 (pulser-core 1.9.0rc1/1.9.0 are 2026-07-30/2026-08-05; pasqal-cloud 0.24.0 is 2026-09-08), so versions are unchanged.

Pre-cutoff snapshots re-read (replacing the post-cutoff ones):
- Get Device Specs By Device Type: https://web.archive.org/web/20260414154130/https://docs.pasqal.com/cloud/api/core/operations/get_device_specs_by_device_type_api_v1_devices_specs__device_type__get/ — same response fields (data.device_type, data.specs). Device-type enum values FRESNEL8 and FRESNEL2_RD, the nullable `data` ("Any of ... null"), and the generated example appear only post-cutoff/current.
- Get Jobs: https://web.archive.org/web/20260313164039/https://docs.pasqal.com/cloud/api/core/operations/get_jobs_api_v2_jobs_get/ — same field set as 2026-08-13. Only post-cutoff: per-field descriptions (e.g. for runs, progress, start/end_timestamp, slurm_job_id, slurm_cluster_name), 'required' marking on start_timestamp/end_timestamp/variables/errors/progress/parent_id/slurm_*, and the example object. Pre-cutoff, these fields have only names and types.
- Billing Get Contract Jobs History: https://web.archive.org/web/20260517031727/https://docs.pasqal.com/cloud/api/billing/operations/get_contract_jobs_history_api_v1_contracts__project_id__jobs_get/ — fields identical to the 2026-08-13 page (id, contract_id, created_at, status, consumption).

The 2026-08-13 snapshot URLs were removed from evidence_url. Quoted descriptions that came from the post-cutoff Get Jobs page were replaced with identical or near-identical wording from the pre-cutoff Create Batch snapshot (2026-07-11, response data.jobs[]). Example device-spec values from the live public-specs endpoint (read 2026-11-20) are now marked [current] in `conditions`.

Rows with content changes:
- QC1: Added pre-cutoff (2026-04-14) Get Device Specs By Device Type snapshot URL for the endpoint named in field_or_path. Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC2: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC3: Added pre-cutoff (2026-04-14) Get Device Specs By Device Type snapshot URL for the endpoint named in field_or_path. Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC4: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC5: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC6: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC7: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- QC10: Get Device Specs By Device Type now read from 2026-04-14 snapshot (was 2026-08-13); response fields identical (device_type, specs). Device-type enum values FRESNEL8 and FRESNEL2_RD appear only in the post-cutoff/current page. cutoff_note rewritten with R-2 tag(s).
- E1: Excerpt for 'variables' re-quoted from the pre-cutoff Create Batch snapshot (2026-07-11); previous wording ('... for this job') matched the post-cutoff Get Jobs page. cutoff_note rewritten with R-2 tag(s).
- E3: Excerpt re-attributed to pre-cutoff Create Batch snapshot; the 'runs' description on Get Jobs appears only in the post-cutoff 2026-08-13 page. cutoff_note rewritten with R-2 tag(s).
- E4: Get Jobs URL switched to 2026-03-13 snapshot (progress listed, no description); excerpt re-quoted from pre-cutoff Create Batch snapshot. cutoff_note rewritten with R-2 tag(s).
- E6: Billing page now read from 2026-05-17 snapshot (fields identical to post-cutoff); Get Jobs switched to 2026-03-13 snapshot; timestamp excerpt re-quoted from pre-cutoff Create Batch snapshot (earlier wording 'processing the job' was post-cutoff Get Jobs). cutoff_note rewritten with R-2 tag(s).
- E9: Excerpt re-attributed from post-cutoff Get Jobs to pre-cutoff Create Batch snapshot; noted that the 'required' marking of timestamps appears only post-cutoff. cutoff_note rewritten with R-2 tag(s).
- E10: Added pre-cutoff Create Batch snapshot URL (2026-07-11), the source of the quoted field descriptions. cutoff_note rewritten with R-2 tag(s).
- E11: Added pre-cutoff Create Batch snapshot URL (2026-07-11), the source of the quoted field descriptions. cutoff_note rewritten with R-2 tag(s).
- S1: Live device-spec example values (read 2026-11-20) tagged [current] in conditions. cutoff_note rewritten with R-2 tag(s).
- S5: Excerpt replaced with pre-cutoff (2026-03-13) Get Jobs content; the emulator-cluster descriptions are stated as post-cutoff only. cutoff_note rewritten with R-2 tag(s).

Rows where only `cutoff_note` changed (R-2 tag added, note made row-specific; no evidence change): Q1, Q2, Q3, Q4, Q5, Q6, Q7, QC8, QC9, C1, C2, C3, C4, C5, C6, E2, E5, E7, E8, S2, S3, S4, S6, S7.

Tagging used: [snap-before] for rows citing docs.pasqal.com snapshots (all now dated on or before 2026-07-19); [current] for rows citing the live public-specs response; no tag for rows that rely only on versioned SDK/Pulser source (Q2, C4, C6, S4).
