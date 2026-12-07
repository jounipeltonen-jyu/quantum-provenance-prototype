# Platforms, interfaces and versions assessed

Companion to [rubric.md](rubric.md) and the
[second-coder brief](../second-coder-brief.md).

- **Coding round:** first round; rubric clarifications C-1 to C-26.
- **Verification cutoff:** July 2026. All 15 platforms were last verified on
  **2026-07-19**.
- **Evidence boundary:** public documentation, API references and
  machine-readable schemas, maintained SDK source code, package releases and
  release notes. Coding uses these public sources only; authenticated access
  and job runs are not part of the coverage coding.
- **Reading list:** the per-platform evidence ledgers in the public prototype
  repository,
  [`supplementary/provider-evidence/`](https://github.com/qmill-org/quantum-provenance-prototype/tree/main/supplementary/provider-evidence).
  Their evidence content is identical to release `v0.1.0`, the one cited in the
  submission; only headings and file links were fixed afterwards. Use the
  ledgers' source lists only. Do not use
  `supplementary/provider-profiles/platform-specific-findings.md`.

Platform names match the `platform` column of
[coding-sheet-template.csv](coding-sheet-template.csv).

## Hardware providers

| Platform | Technology | Interfaces and versions assessed | Ledger |
|---|---|---|---|
| AQT | Trapped ion | AQT Public API 1.1.1 (OpenAPI 3.1); Qiskit AQT Provider 1.15.0 | [aqt.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/aqt.md) |
| D-Wave | Quantum annealing | SAPI `/sapi/v2` with version-3 solver representations (`dwave-cloud-client`); Ocean SDK 9.4.0 (ledger: 9.3.0) | [d-wave.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/d-wave.md) |
| Google Quantum AI | Superconducting | Quantum Engine API client surface in `cirq-google`; Cirq 1.7.0 | [google-quantum-ai.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/google-quantum-ai.md) |
| IBM Quantum | Superconducting | Qiskit Runtime REST API 2026-04-15; Qiskit IBM Runtime 0.48.0 (ledger: 0.47.0); Qiskit SDK 2.5.0 | [ibm-quantum.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/ibm-quantum.md) |
| IonQ | Trapped ion | IonQ Quantum Cloud API v0.4 (OpenAPI); Qiskit IonQ Provider 1.1.1 | [ionq.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/ionq.md) |
| IQM Resonance | Superconducting | IQM REST API (OpenAPI, aligned with IQM Client 34.0.4); IQM Client 34.0.4; `qiskit-on-iqm` (supplementary) | [iqm.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/iqm.md) |
| Pasqal | Neutral atom (analog) | Pasqal Cloud OpenAPI 3.0.2; `pasqal-cloud` 0.23.0; Pulser 1.8.0 | [pasqal.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/pasqal.md) |
| Quandela | Photonic | Quandela Cloud (public documentation); Perceval 1.2.4 (`perceval-quandela`) | [quandela.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/quandela.md) |
| Quantinuum | Trapped ion | Quantinuum Nexus HTTP API (OpenAPI); `qnexus` 0.46.0; `pytket` and `pytket-quantinuum` (supplementary) | [quantinuum.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/quantinuum.md) |
| QuEra (Amazon Braket) | Neutral atom (analog) | Aquila through Amazon Braket: Braket API with the AHS program and result schema; Amazon Braket SDK 1.124.0 (ledger: 1.123.0); Bloqade (supplementary) | [quera.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/quera.md) |
| Rigetti | Superconducting | Rigetti QCS HTTP OpenAPI and gRPC services; pyQuil 4.17.0; `qcs-sdk-python` (supplementary) | [rigetti.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/rigetti.md) |
| VTT QX | Superconducting | IQM interface stack used by VTT QX: IQM Client 34.0.4, IQM Pulla 13.0.4 (ledger: 34–35 and 13–14; 35 and 14 appeared after the cutoff); VTT service documentation | [vtt-qx.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/vtt-qx.md) |

## Aggregators

Rate the aggregator's **common** interface (rubric, aggregator rule), not a
backend-specific pass-through.

| Platform | Interfaces and versions assessed | Ledger |
|---|---|---|
| Amazon Braket | Braket service API (API Reference); Amazon Braket SDK 1.124.0 (ledger: 1.123.0) | [amazon-braket.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/amazon-braket.md) |
| Microsoft Azure Quantum | Data-plane REST API `2026-01-15-preview`; Azure Quantum Python SDK 3.10.0; QDK 1.30.0 | [azure-quantum.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/azure-quantum.md) |
| qBraid | qBraid Quantum Runtime API; qBraid SDK 0.12.2 | [qbraid.md](https://github.com/qmill-org/quantum-provenance-prototype/blob/main/supplementary/provider-evidence/qbraid.md) |

## Reading sources as of the cutoff

Settled in the rubric's clarification log (C-1 to C-4): the latest stable
release on or before 2026-07-19 for packages; Internet Archive snapshots for
unversioned documentation, tagged by how close they are to the cutoff; public
sources only, with login-gated documentation tagged; and what to use when a
source no longer resolves. Versions above already follow C-1; where they
differ from the evidence ledgers, the ledger value is shown in brackets.
