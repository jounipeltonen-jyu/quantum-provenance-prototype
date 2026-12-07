# VTT QX: sources read

Platform: **VTT QX**. Cutoff: 2026-07-19. The interface stack is the IQM software stack (IQM Client 34–35, IQM Pulla 13–14) pointed at `https://qx.vtt.fi`, plus VTT's own service documentation.

## SDK source (PyPI release sdists)

The GitHub repository `iqm-finland/iqm-client` (seed) has no tags after `22.4`, so there are no tag URLs for these versions. I read the PyPI source distributions instead. Release dates are the PyPI upload dates.

| Package | Version | Released | Role | URL |
|---|---|---|---|---|
| iqm-client | 34.0.4 | 2026-06-16 | Primary (latest release before the cutoff) | https://files.pythonhosted.org/packages/36/bf/deab2effc6ce0c02a025bc7e1b994f3131d1c9a287c3bc8e38ad0be1b645/iqm_client-34.0.4.tar.gz |
| iqm-client | 35.0.0 | 2026-07-23 | Compared by diff and CHANGELOG (VTT Q50 page lists `<= 35.0.0`) | https://files.pythonhosted.org/packages/a2/14/cd7533ee4122cabccecc768e4a9ca788b76b5765c1b71b80c47eec98d25d/iqm_client-35.0.0.tar.gz |
| iqm-station-control-client | 12.1.4 | 2026-06-16 | Released with client 34.0.4; holds the RunRequest, observation, SQA/DQA, and run/sweep models | https://files.pythonhosted.org/packages/51/f7/21ec500b7386bc3bd7ceb4b0fc6bd2dd3ec9b5e1169c3a65c9dfcfbfa453/iqm_station_control_client-12.1.4.tar.gz |
| iqm-station-control-client | 13.0.0 | 2026-07-23 | Downloaded; not used for evidence | https://files.pythonhosted.org/packages/70/cd/984d61e6a01f5ceea9278ce1a604db0fd8aea1fd894f42cd2f915194e88e/iqm_station_control_client-13.0.0.tar.gz |
| iqm-pulla | 13.0.4 | 2026-06-16 | Primary pulse-level client | https://files.pythonhosted.org/packages/72/47/650be44fed0539c8b9ee191e5d5f191858b40bd270c575cf7d11025dca2f/iqm_pulla-13.0.4.tar.gz |
| iqm-pulla | 14.0.0 | 2026-07-23 | Compared by diff and CHANGELOG | https://files.pythonhosted.org/packages/ff/58/91036cdf7d92d35e14c7d186b7ffaa0ba283a81efd5bd9c71a00a7dce41e/iqm_pulla-14.0.0.tar.gz |

Files read in iqm-client 34.0.4:

- `src/iqm/iqm_client/iqm_client.py`
- `src/iqm/iqm_client/models.py`
- `src/iqm/iqm_server_client/iqm_server_client.py`
- `src/iqm/iqm_server_client/models.py`
- `src/iqm/qiskit_iqm/iqm_job.py`
- `src/iqm/qiskit_iqm/iqm_provider.py`
- `src/iqm/qiskit_iqm/iqm_backend.py`
- `src/iqm/qiskit_iqm/iqm_target.py`
- `src/iqm/cirq_iqm/iqm_sampler.py`
- `INTEGRATION_GUIDE.rst`
- `docs/user_guide_qiskit.rst`
- `CHANGELOG.md`

Files read in iqm-station-control-client 12.1.4:

- `interface/models/circuit.py`
- `observation.py`
- `observation_set.py`
- `dynamic_quantum_architecture.py`
- `static_quantum_architecture.py`
- `run.py`
- `sweep.py`
- `jobs.py`
- `client/qon.py`

Files read in iqm-pulla 13.0.4:

- `src/iqm/pulla/pulla.py`
- `src/iqm/cpc/compiler/compiler.py`
- `CHANGELOG.md` (from 14.0.0)

## VTT QX service documentation (Internet Archive)

None of these pages has a capture dated 2026-07-19. For each page I used the capture closest to the cutoff:

- **2026-04-15 13:22:18 capture:** I used this for every page below except the Q50 page.
  - `https://web.archive.org/web/20260415132218/https://qx.vtt.fi/docs/` (the first capture of this page was 2026-03-14)
  - `.../docs/access/qx.html`
  - `.../docs/access/qx-job-submit.html`
  - `.../docs/calibration.html`
    - The 2026-04-15 page is "Published March 17, 2026".
    - The archive's nearest capture is from 2026-10-04 ("Published September 29, 2026", after the cutoff). It describes calibration twice daily and the path `GET /api/devices/{device}/calibration/metrics/latest`. I did not use it for evidence.
  - `.../docs/result-storage.html`
  - `.../docs/faq.html`
  - `.../docs/usage-calculation.html`
  - `.../docs/booking-system.html`
  - `.../docs/advanced/visualize-metrics.html`
  - `.../docs/advanced/advanced-qc.html`
  - `.../docs/advanced/dynamic-quantum-architecture.html`
  - `.../docs/advanced/submit_pulse_jobs.html`
  - `.../docs/examples/intro-to-qiskit.html`
  - `.../docs/examples/intro-to-cirq.html`
  - `.../docs/examples/intro-to-qrisp.html`
  - `.../docs/devices/q5.html`
  - `.../docs/devices/demo.html`
- **Q50 page (`devices/q50.html`):**
  - `https://web.archive.org/web/20260415132203/https://qx.vtt.fi/docs/devices/q50.html` [snap-before]. This is the primary capture since the 2026-11-20 revision. The page is "Published March 17, 2026". It lists `iqm-client >= 33.0.0, < 34.0.0` and `iqm-pulla >= 12.0.0, < 13.0.0`.
  - `https://web.archive.org/web/20260720011301/https://qx.vtt.fi/docs/devices/q50.html` [snap-after]. I now cite it only in QC8, for the client-version statement. The page is "Published June 26, 2026". It lists `iqm-client >= 34.0.0, <= 35.0.0` and `iqm-pulla >= 13.0.0, <= 14.0.0`.
  - Apart from the published date and the client versions listed above, the text of the two captures is identical.
- **Images:** `https://web.archive.org/web/20260415132219/https://qx.vtt.fi/docs/img/{job-details.png, circuit-job-result-type.png, dqa-qubit-mapping.png}`. These are screenshots of the dashboard UI showing job details: timestamps, calibration set ID, result type and qubit mapping.

## Other

- `https://docs.meetiqm.com/` (seed) returns a 301 redirect to `https://docs.iqm.tech/`.
- I looked at the IQM Client docs capture `https://web.archive.org/web/20260719/https://docs.iqm.tech/iqm-client/` (taken 2026-06-16; it documents 34.0.3) for orientation only. The evidence comes from the 34.0.4 sdist.
- `https://www.vttresearch.com/en/ourservices/quantum-technology` (seed) is a marketing page, so I did not use it.

## Access problems

- **VTT QX REST API reference (`https://qx.vtt.fi/api/docs/`):** it redirects to a Microsoft sign-in page and has no archive capture, so I could not read it.
  - Common OpenAPI paths (`/api/openapi.json`, `/api/docs/openapi.json`, `/api/swagger.json`, etc.) returned 404.
  - Because of this, the REST paths for the VTT-specific fields below are not documented publicly:
    - `is_converted_measurement`
    - `calibration/metrics/...`
    - `/api/devices/{device}/quantum-architecture`
- **Notebook download:** `qx.vtt.fi/docs/access/qx-api-access.ipynb` returned 404 and has no capture.
- **Stale client versions in VTT pages:** the VTT example pages captured 2026-04-15 target iqm-client 33 (Q5 and Demo list `>=33,<34`). Some notebooks use older client APIs: `result.request`, `get_run_counts`, and `client._api` (the visualize-metrics page lists `iqm-client==20.3`).
- **Web.archive.org connectivity:** some requests failed with connection errors and had to be retried.

## Revision 2026-11-20

I applied SOURCE-RULES.md R-1 to R-3. The versions read already match R-1: iqm-client 34.0.4 and iqm-pulla 13.0.4. iqm-station-control-client 12.1.4 was co-released with iqm-client 34.0.4.

### R-2: Q50 page snapshot

The Q50 page has a capture from before the cutoff, 20260415132203, which I found with the CDX API using `to=20260719`. I replaced the 20260720011301 capture with it.

The two captures differ only in:

- the "Published" date: March 17, 2026 vs June 26, 2026;
- the listed client versions: iqm-client `>=33.0.0,<34.0.0` and iqm-pulla `>=12.0.0,<13.0.0` vs iqm-client `>=34.0.0,<=35.0.0` and iqm-pulla `>=13.0.0,<=14.0.0`.

No hardware, topology, native-gate or operator text differs between them.

Rows changed:

- **QC1, QC3, QC4, QC9:** `evidence_url` now points to the 20260415132203 capture. `cutoff_note` describes the capture and the difference above.
- **QC6:** the same switch, because this row also cites the Q50 page (no gate durations in either capture). `conditions` now names the 2026-04-15 capture.
- **QC8:** the old `conditions` text said "VTT Q50 page lists <=35.0.0", which comes from the after-cutoff capture. It now gives both captures' version ranges. I added both Q50 capture URLs and tagged the row [snap-before] [snap-after].

### R-2: tags on other rows

- **Q7, C6:** `evidence_url` already cited VTT snapshots, but `cutoff_note` did not describe them. I added the 2026-04-15 capture note and the [snap-before] tag.
- **[snap-before] prefix only:** these rows' `cutoff_note` already described a VTT docs snapshot (all captures 2026-04-15, before the cutoff), so I added the tag and changed nothing else:
  - Q2, Q3, Q4
  - QC2, QC5, QC7, QC10
  - C1, C2, C3, C5
  - E2, E3, E5, E7, E8, E9, E10, E11
  - S2, S5
- **No tag:** Q5, Q6, C4, E1, E4, S1, S3, S4 and S6 rely only on versioned SDK source.

### R-3: [docs-login]

- **Q1, E6, S7:** tagged [snap-before] [docs-login]. The VTT QX REST reference (`qx.vtt.fi/api/docs/`) is behind Microsoft sign-in. Each row's `cutoff_note` now names what could only be checked there:
  - **Q1:** whether the reference defines a job-level operation summary.
  - **E6:** whether a per-job `qpu_seconds` field is exposed.
  - **S7:** the REST path that returns `is_converted_measurement`.
- All other evidence in these rows comes from public iqm-client/iqm-pulla source and public VTT docs snapshots.
