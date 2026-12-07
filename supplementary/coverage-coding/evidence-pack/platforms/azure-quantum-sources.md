# Microsoft Azure Quantum — sources read

Interfaces assessed: data-plane REST API `2026-01-15-preview`; Azure Quantum Python SDK (`azure-quantum`) 3.10.0; QDK 1.30.0. Cutoff 2026-07-19.

## Data-plane REST API 2026-01-15-preview
Read at Azure/azure-rest-api-specs commit `efc04e53244d5aed584ea317dfada2ba87f80122` (2026-07-15, last commit touching `specification/quantum/data-plane/Quantum` before the cutoff; later commits 2026-07-31 onward not used).
- `specification/quantum/data-plane/Quantum/preview/2026-01-15-preview/quantum.json` (OpenAPI 2.0, info.version 2026-01-15-preview)
- `.../common/models-items.tsp`, `models-jobs.tsp`, `models-providers.tsp`, `models-sessions.tsp`, `models.tsp`, `versions.tsp`, `errors.tsp`
- `.../operations/jobs.tsp`
- `.../preview/2026-01-15-preview/examples/Jobs_Get.json`, `Providers_List.json`
- REST reference page https://learn.microsoft.com/en-us/rest/api/azurequantum/dataplane/jobs/get?view=rest-azurequantum-dataplane-2026-01-15-preview — current page (page `updated_at` 2026-01-22); no July 2026 snapshot read.
- https://learn.microsoft.com/en-us/rest/api/azurequantum/ — current page (updated_at 2026-05-21); no July 2026 snapshot read.

## Azure Quantum Python SDK 3.10.0
Tag `azure-quantum_v3.10.0` (commit 62d2f20, 2026-05-27) in microsoft/qdk-python (redirects to microsoft/azure-quantum-python). Files under `azure-quantum/azure/quantum/`:
- `_client/_configuration.py` (default api_version 2026-01-15-preview; sdk_moniker), `_client/models/_models.py`, `_client/_client.py`, `_client/_patch.py`, `_constants.py`, `_workspace_connection_params.py`, `workspace.py`
- `job/base_job.py`, `job/job.py`, `job/workspace_item.py`, `job/session.py`, `job/filtered_job.py`
- `qiskit/job.py`, `qiskit/provider.py`, `qiskit/backends/backend.py`, `ionq.py`, `quantinuum.py`, `rigetti.py`, `qci.py`, `generic.py`
- `cirq/service.py`, `cirq/job.py`, `cirq/targets/target.py`, `ionq.py`, `quantinuum.py`, `generic.py`
- `target/target.py`, `target/target_factory.py`, `target/params.py`, `target/ionq.py`, `target/quantinuum.py`, `target/rigetti/target.py`, `target/rigetti/result.py`, `target/pasqal/target.py`, `target/pasqal/result.py`, `storage.py`, `setup.py`
- Release notes: GitHub releases azure-quantum_v3.3.0 … azure-quantum_v3.10.0 (microsoft/azure-quantum-python)
- PyPI JSON https://pypi.org/pypi/azure-quantum/3.10.0/json (upload 2026-05-27)

## QDK 1.30.0
Tag `v1.30.0` in microsoft/qdk (release 2026-07-09); PyPI https://pypi.org/pypi/qdk/1.30.0/json (`azure` extra requires azure-quantum>=3.8.0).
- `source/qdk_package/qdk/azure/__init__.py`, `job.py`, `qiskit.py` (re-exports of azure.quantum)
- `source/qdk_package/pyproject.toml`
- `source/vscode/src/azure/networkRequests.ts` (apiVersion 2026-01-15-preview), `workspaceActions.ts` (job PUT payload), `treeView.ts`, `providerProperties.ts`
- Release notes: GitHub releases v1.28.0, v1.29.0, v1.30.0

## Azure Quantum documentation
web.archive.org could not be reached from this environment (repeated TCP connection failures to web.archive.org:443; archive.org availability API reachable). The availability API reported snapshots near the cutoff for some pages (e.g. /azure/quantum/ 20260719003048, provider-rigetti 20260716115118), but none could be opened. Instead, the docs were read from their public source repository MicrosoftDocs/quantum-docs at commit `a616b8e42a90ecc67d4cf2bd62c1d87238d84cb1` (2026-07-15, last commit before 2026-07-19). The live https://learn.microsoft.com/en-us/azure/quantum/how-to-work-with-jobs page (updated_at 2026-10-23) was also opened for comparison only; evidence cites the commit version.
Articles read (`articles/*.md`): how-to-work-with-jobs, how-to-submit-jobs, how-to-work-with-sessions, provider-ionq, provider-quantinuum, provider-rigetti, provider-pasqal, qc-target-list, release-notes (points to GitHub releases), azure-quantum-job-cost-billing, quickstart-microsoft-provider-format, quickstart-microsoft-qiskit, quickstart-microsoft-cirq, install-overview-qdk, overview-azure-quantum, quantum-computing-target-profiles, provider-global-availability, pricing, hybrid-computing-integrated, hybrid-computing-interactive, azure-quantum-quotas.

## Access problems / notes
- web.archive.org unreachable (see above); `cutoff_note` in the CSV records this per row.
- Pasqal device specifications are shown in docs via the Pasqal package `pulser_azure` (`AzureConnection.fetch_available_devices()`); that package's source was not read.
- Provider-own documentation (IonQ, Quantinuum, Rigetti, Pasqal sites) linked from Azure docs was not read; only Azure Quantum's interfaces were assessed.

## Revision 2026-11-20
Applied SOURCE-RULES.md (R-2, R-2a). Only the `cutoff_note` column changed; all other columns, the row order and the row count (41) are unchanged.

Internet Archive retry (CDX API, 2026-11-20; the service was intermittently offline, so queries were retried):
- `learn.microsoft.com/en-us/rest/api/azurequantum/dataplane/jobs/get`, both the exact URL and the `?view=rest-azurequantum-dataplane-2026-01-15-preview` variant, with `to=20260719` and with a prefix match over all dates: no captures returned. A prefix query on `.../azurequantum/dataplane/` did work and returned other pages (e.g. sessions?view=…2026-01-15-preview at 20260415111147), but no Jobs - Get page. The page therefore stays **[current]** (page metadata updated_at 2026-01-22).
- `learn.microsoft.com/en-us/rest/api/azurequantum/` (index page): CDX lists captures up to 20241102174350 (≤ cutoff), and https://web.archive.org/web/20241102174350/https://learn.microsoft.com/en-us/rest/api/azurequantum/ opened (HTTP 200). This page is **[snap-before]**. It is listed only in this sources file and is not cited in any CSV row, so no row changed because of it.

Changed rows:
- QC8, E9, E10, S3: `cutoff_note` now starts with **[current]** and records the CDX result above for the REST reference page Jobs - Get. Reason: R-2, step 3 (no snapshot before or after the cutoff).
- Q1, Q4, Q6, QC1, QC2, QC3, QC4, QC5, QC6, QC7, QC9, C1, C2, C3, C4, C6, E1, E2, E3, E4, E5, E6, E7, E8, E11, S7: `cutoff_note` now starts with **[repo-source]**. The earlier note about web.archive.org being unreachable is replaced by a statement that the docs were read from MicrosoftDocs/quantum-docs at the pre-cutoff commit a616b8e (2026-07-15). Reason: R-2a.
- Not changed (they rely only on the versioned spec or the SDK/QDK tags, so no tag is needed): Q2, Q3, Q5, Q7, QC10, C5, S1, S2, S4, S5, S6.

R-1 check: azure-quantum 3.10.0 (2026-05-27) is the latest stable release on or before 2026-07-19, since 3.11.0 came out on 2026-07-30. QDK 1.30.0 (2026-07-09) is likewise the latest before the cutoff (v1.31.0 is from 2026-07-30). The versions read are unchanged.
