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
