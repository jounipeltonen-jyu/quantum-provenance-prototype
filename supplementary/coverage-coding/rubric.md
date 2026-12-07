# Coding rubric — provider provenance coverage (Table 6)

Version 1.0 (draft for author review). Once both coders start, the rubric is
frozen; clarifications are appended to the log at the end with a date, and
both coders apply them.

## Unit of analysis

One **platform × attribute** pair: 15 platforms × 41 attributes
([attributes.csv](attributes.csv)), coded in
[coding-sheet-template.csv](coding-sheet-template.csv).

The platform is rated through its **documented programmatic interfaces** (SDK,
REST/gRPC API, generated clients) as of the **July 2026 verification cutoff**.
The question for every row is:

> Can an authorized user of this platform obtain this attribute **for a
> completed job** through a documented provider interface?

## Sources

Allowed: official documentation and API references, OpenAPI or other
machine-readable schemas, maintained SDK source code, release notes, official
examples. The per-platform ledgers in
`quantum-provenance-prototype/supplementary/provider-evidence/` list such
sources and may be used as a reading list.

Not allowed while coding: Table 6, Sections 4.4 and 7.2 of the manuscript,
`supplementary/provider-profiles/platform-specific-findings.md`, the other
coder's sheet, and marketing material.

Record at least one source URL per row in `evidence_url`; one URL may support
many rows.

## Rating scale

Ratings are ordinal (score in brackets). `not_applicable` is excluded from
scoring.

| Rating | Score | Use when |
|---|---|---|
| `direct` | 3 | The attribute is returned as a field or artifact associated with the job (or the job's device) by a documented interface, for completed jobs generally. |
| `derivable` | 2 | Not returned as such, but computable deterministically from retrievable fields (e.g. circuit depth from the retained program; queue duration from two timestamps). |
| `conditional` | 1 | Returned or derivable only under conditions: some backends or devices, one access path but not another, opt-in settings, a retention window, or a higher plan. Name the condition in `note`. |
| `application_only` | 0 | Exists only in the submitting application or local SDK process (e.g. a local transpiler seed) and cannot be retrieved from the provider afterwards. |
| `unavailable` | 0 | Applicable to the technology but neither retrievable nor derivable, or the sources are insufficient to show that it is. |
| `not_applicable` | — | The concept does not exist for the platform's technology; use the analogue columns of `attributes.csv` before choosing this. |

## Decision rules

1. **Completed job, not submission time.** Rate what can be obtained after the
   job has finished. A value the user chose at submission but the provider does
   not return is `application_only`.
2. **Job association.** Device data count as `direct` for QC1–QC9 when the
   device or backend resource exposes them. For **QC10** only a link to the
   job (characterization identifier, job-specific properties, or an
   as-of-execution query) counts; current-only values are `unavailable` for
   QC10, historical-by-timestamp queries are `conditional`.
3. **Derivation must be deterministic.** Estimates, sampling, or assumptions
   (e.g. fidelity from an error of a different definition) are not `derivable`;
   rate the underlying field and explain in `note`.
4. **Most conservative reading.** When documentation is ambiguous or silent,
   choose the lower rating and write the reason in `note`.
5. **Undocumented ≠ absent, but rate the documentation.** Do not credit fields
   seen only in community posts or by authenticated experimentation; this study
   rates documented interfaces.
6. **One rating per row.** If several interfaces of the platform differ, rate
   the best documented interface and note the difference.
7. **Technology analogues.** For non-gate platforms use the analogue in
   `attributes.csv`. Use `not_applicable` only if neither the attribute nor its
   analogue exists for that technology.

## Aggregators (Amazon Braket, Azure Quantum, qBraid)

Rate the aggregator's **common** interface. An attribute is `direct` only if
the aggregator returns it for its supported providers in a common field or
artifact. If it is returned for some connected providers only, or passed
through provider-specific metadata, rate `conditional` and name the providers.

## Worked examples (IBM Quantum)

| Attribute | Rating | Why |
|---|---|---|
| E10 Job identifier | `direct` | `job.job_id()`; REST `GET /v1/jobs/{id}` |
| E8 Queue duration | `derivable` | metrics timestamps `created` and `running` |
| QC5 Operation quality | `direct` | backend properties `gate_error` (fidelity itself would not be `derivable` unless the definitions match; rule 3) |
| QC10 Execution-associated characterization | `conditional` | `calibration_id` present for some jobs; properties retrievable by date |
| C4 Random seed | `application_only` | `seed_transpiler` is a local Qiskit setting, not retained with the job |
| S6 Retrieval timestamp | `unavailable` | not included in responses |

## From ratings to Table 6 (fixed before coding)

For each platform and category, over the attributes not rated
`not_applicable`:

```
coverage = mean(score) / 3
comprehensive  if coverage ≥ 0.75
partial        if 0.40 ≤ coverage < 0.75
limited        if coverage < 0.40
```

A category with fewer than two applicable attributes is reported as `n/a`.

**Sensitivity analysis.** The cells are recomputed with the thresholds moved
by ±0.10 (comprehensive 0.65 / 0.85; limited 0.30 / 0.50) and with an
alternative rule (share of applicable attributes rated `direct` or
`derivable`). The paper reports which cells and which headline statements
(execution strongest, compilation weakest) change.

## Agreement

- Attribute level: weighted Cohen's κ (linear weights) on the scores, with
  `not_applicable` treated as its own category in an unweighted κ.
- Cell level: weighted κ on the three-level cell ratings.
- Disagreements are resolved in one joint session; each resolution is logged
  with the reason and the rubric clause it relied on.

## Procedure

1. Both coders (Jouni Peltonen, Vlad Stirbu) code independently from this
   rubric.
2. Neither coder sees the other's sheet before both are submitted.
3. Rubric questions are answered in writing and appended below.

## Clarification log

Note tags used below go at the start of the `note` column so they can be
counted afterwards.

### C-1 (2026-11-20) Which release to read

Read the **latest stable release** (no dev, rc or beta builds) published on
or before **2026-07-19**. Where the ledgers or `platforms.md` list an older
release, this rule wins. Resolved for the cases found in a dry run:

| Package | Read | Listed before |
|---|---|---|
| `qiskit-ibm-runtime` | 0.48.0 (2026-07-14) | 0.47.0 |
| `dwave-ocean-sdk` | 9.4.0 (2026-06-18) | 9.3.0 |
| `amazon-braket-sdk` (Amazon Braket, QuEra) | 1.124.0 (2026-07-14) | 1.123.0 |
| `perceval-quandela` | 1.2.4 (2026-07-02) | 1.2.3 / 1.2.4 |
| VTT QX: `iqm-client`, `iqm-pulla` | 34.0.4, 13.0.4 (2026-06-16) | 34–35, 13–14 (35 and 14 appeared 2026-07-23) |

Versioned REST specifications (for example IonQ v0.4, Azure
`2026-01-15-preview`, Qiskit Runtime REST 2026-04-15) are read as listed.

### C-2 (2026-11-20) Documentation that is not versioned

Use the Internet Archive snapshot of the page, in this order of preference,
and record the snapshot URL in `evidence_url`:

1. closest snapshot on or before 2026-07-19 — tag `[snap-before]`;
2. otherwise the closest snapshot after it — tag `[snap-after]`;
3. otherwise the current page — tag `[current]`.

Rows that rely only on versioned SDK source or a versioned specification need
no tag.

### C-3 (2026-11-20) Documentation behind a login

Rate from **publicly accessible sources only**, the same evidence boundary as
the July 2026 analysis; do not sign in or create accounts to read
documentation. An attribute counts as documented if a public source shows it,
including public SDK or client source code and generated API models. If the
documentation for a row exists only behind a login and the public sources do
not settle it, choose the conservative rating (decision rule 4) and tag
`[docs-login]`. Known cases: IQM Resonance REST documentation (HTTP 401) and
the VTT QX API documentation (sign-in); the public `iqm-client` source and
`docs.meetiqm.com` remain usable for both.

### C-4 (2026-11-20) Sources that no longer resolve

If a listed source neither resolves nor has an archive snapshot, use the
platform's other listed sources and tag `[source-gone]`. Known case:
`docs.quera.com` (QuEra) — use the Amazon Braket Aquila/AHS documentation and
schemas, and Bloqade. `docs.quandela.com` is not on the reading list; for
Quandela use the Perceval documentation and `cloud.quandela.com` (both have
July 2026 snapshots).

### C-5 (2026-11-20) Dependencies of a listed SDK

**Dependencies pinned by a listed SDK: read the version the listed SDK pins**
(e.g. `aqt-connector` 0.3.0 for Qiskit AQT Provider 1.15.0; `qcs-sdk-python`
as allowed by pyQuil 4.17.0). Where the listed SDK allows a range, read the
highest stable release in that range published on or before 2026-07-19, i.e.
what installing the listed SDK at the cutoff would give.

| Dependency | Constraint | Read | Newest at cutoff |
|---|---|---|---|
| `aqt-connector` (AQT) | `qiskit-aqt-provider` 1.15.0: `==0.3.0` | 0.3.0 | 0.4.0 |
| `qcs-sdk-python` (Rigetti) | `pyquil` 4.17.0: `>=0.20.1,<0.22` | 0.21.22 | 0.26.3 |

If the newest standalone release of the dependency would change a rating,
keep the rating from the version read and add
`[newer-dep: <version> would be <rating>]` to the note, so the difference can
be reported as a sensitivity case.

### C-6 (2026-11-20) Parallel release lines

**Parallel release lines: read the highest version number released on or
before the cutoff** (e.g. `pytket-quantinuum` 0.59.1, not the 0.55.6
backport). This applies to C-1 and C-5. `pytket` is accordingly read at 2.18.1
(2026-07-06), which `qnexus` 0.46.0 allows (`>=2.3.1,<3.0`).

### C-7 (2026-11-20) Documentation read from its source repository

**Documentation read from its own source repository at a release tag or a
pre-cutoff commit is accepted in place of a snapshot** (tag `[repo-source]`).
Use the release tag of the version listed in `platforms.md` if the
documentation is versioned with the SDK; otherwise the last commit on or
before 2026-07-19 on the branch the site is published from. Record the tag or
commit URL in `evidence_url`. Pages that are not in the repository (product,
hardware or service pages) follow C-2. Resolved cases:

- Google Quantum AI: Cirq documentation at tag `v1.7.0`
  (`quantumlib/Cirq`, `docs/`).
- Microsoft Azure Quantum: `MicrosoftDocs/quantum-docs` at commit `a616b8e`
  (2026-07-15), the last commit on `main` before the cutoff.

### C-8 (2026-11-20) Scope of `[docs-login]`

C-3 applies per row. Tag a row `[docs-login]` when **both** hold:

1. the platform's own interface documentation (API reference or
   specification) is readable only after signing in; and
2. the public sources do **not** establish that the attribute, as defined in
   `attributes.csv`, is obtainable for a completed job — whether they show
   nothing, or show only a related value (e.g. current rather than
   job-linked, or only while the job runs).

Do not tag a row that public sources settle as obtainable, or that is
`not_applicable` for the technology. The tag marks every row whose rating
could be higher if the login-only documentation were read; it does not change
how the row is rated (still C-3 and decision rule 4). Borderline cases
therefore are tagged.

### C-9 (2026-11-20) JavaScript-rendered snapshots

**Snapshots of JavaScript-rendered pages: render them in a browser** before
concluding that they are empty.

### C-10 (2026-11-27) Which interface supplies the attribute

**The rating does not depend on whether the attribute comes from the REST or
gRPC API, the provider's SDK, or a generated client** (rule 6): rate the best
documented interface and name it in `interface_and_version`. If the
interfaces differ, say so in `note` (e.g. "SDK only; not in the REST
schema"). An SDK counts only for what it **retrieves from the provider** for a
completed job, tested by asking whether the value is available after fetching
the job by its identifier in a new session:

- the SDK returns a provider field → `direct`;
- the SDK computes the value deterministically from retrieved fields →
  `derivable`;
- the SDK holds the value only in the submitting process (local objects,
  options, transpiler settings) → `application_only`.

"One access path but not another" under `conditional` means a different route
to the platform (e.g. a device reached directly but not through an
aggregator, or a dedicated or premium access mode), not API versus SDK.

### C-11 (2026-11-28) QC9 on platforms that run their own hardware

**An operator implied only by which service was called does not count.** QC9
needs a field, or a statement in the documented device or job resource, that
names the organisation operating the hardware. The service endpoint is not a
retrievable field (rule 3), and first-party platforms can also list systems
hosted or operated by partners, so the inference is not safe. Rate
`unavailable` and add the tag `[first-party]` after any source tags. The
sensitivity analysis reports these rows as `derivable` as an alternative
reading.

### C-12 (2026-11-28) S3 "recorded or selectable"

**As the definition says: `direct` if the API version is recorded with the
job or is selected explicitly in every documented request** (path segment
such as `/v1/` or a version header), so that the version a record was
obtained through is explicit. `conditional` if only some endpoints are
versioned; `unavailable` if the API is unversioned or its version appears only
in documentation.

### C-13 (2026-11-28) S1 values that are current only

**S1 follows the QC10 rule (rule 2)**, because the definition asks for the
version that ran the job: recorded with the job `direct`; queryable by date
`conditional`; current only `unavailable`.

### C-14 (2026-11-28) Values fixed by a versioned specification

**A value fixed by the versioned interface specification for all devices of
the platform** (for example a native operation set enumerated in the schema)
**is `derivable`**: it is obtainable deterministically, but not returned by an
endpoint. If devices differ and no device resource exposes the value, rate
`unavailable`.

### C-15 (2026-11-28) Values computed from results or stored programs

**`derivable` when the computation is deterministic and documented:**
- shots from the length of a per-shot result, or the total of counts, when the
  documentation implies one entry per requested shot; if post-selection or
  filtering can drop shots, the result gives executed shots only, so rate what
  is returned and note it;
- program attributes from a stored program when the job records its format
  (for example `inputDataFormat`) and the format is publicly specified. For an
  aggregator, if the format of some providers is not publicly specified, rate
  `conditional` and name them.

### C-16 (2026-11-28) Retention windows

**`conditional` if the documented retention is shorter than 30 days or is
triggered by retrieval** (for example, deleted 24 hours after first being
queried); `direct` if 30 days or longer, or unlimited. Name the window in
`note` in both cases. A value derived from a source that is `conditional` is
at most `conditional`. The sensitivity analysis reports all documented
retention windows as `conditional` as an alternative reading.

### C-17 (2026-11-28) S7 with a narrow scope

**`direct` only if the interface indicates availability for values in
general** (for example per-field status or reason codes across the record).
An indicator that covers only some values is `conditional`; name the values
it covers.

### C-18 (2026-11-28) Fields whose meaning is not documented

**Credit a field only when a public source establishes that it carries the
attribute**: a schema description, an SDK docstring, or SDK code that sets or
uses it with that meaning. A suggestive name alone is not enough (rules 3 and
4). For example, a client library version recorded with a job is not the
version of the compiler that produced the program unless documented as such;
it may still be S4 if documented as the submitting client. An undescribed
field is rated as if absent, with its name in `note`.

### C-19 (2026-11-28) Official sources not on the ledger's list

**Official public sources that are not on the ledger's list may be used**
(Sources: the ledgers are a reading list). Read them as of the cutoff (C-2
and C-7) and name them in `evidence_url`; an extra tag such as
`[vtt-qx-docs]` after the source tags is allowed.

### C-20 (2026-11-29) Values obtainable only through a query filter

**A value that a documented query filter returns deterministically for a
given job counts as `derivable`** (for example, listing jobs filtered by the
job identifier and each documented value of a field shows which value the job
has). It is not `direct`, because no response returns it as a field. For
**S2**, a coarse value counts if it identifies the route through which the job
was submitted (for example the provider's own client or API versus an
aggregator or partner channel); it need not distinguish SDK from REST. If the
documented values include an unknown or default value that some jobs carry,
the attribute is available only for the other jobs: rate `conditional` and
name the condition.

### C-21 (2026-11-29) Scope of a retention window

**C-16 applies to every value served by the resource that expires, not only
to result data.** If the documentation says the job itself stops being
retrievable (for example, 24 hours after its result is first queried), the
job's identifier, status, device, timestamps and durations obtained from it
are `conditional` too, unless another documented interface keeps them. If only
the result data expire, only the values obtained from the result are affected.

### C-22 (2026-12-01) The cutoff is a parameter of a coding round

**Each coding round has one cutoff date; every date in this rubric is that
cutoff.** For the first round the cutoff is **2026-07-19** (“July 2026”). A
later round, which repeats the coding to see how provider interfaces have
changed, sets its own cutoff and records it at the top of `platforms.md`
together with the interfaces and versions read at it. All rules are then read
with that date in place of 2026-07-19. The tables in C-1, C-5, C-6 and C-7
resolve cases for the first round only and are redone for a later one.

The attributes, rating scale, decision rules and the rule from ratings to
Table 6 stay unchanged between rounds, so that rounds can be compared with
`coverage.py compare`. A change to any of them makes a new rubric version, and
a comparison across rubric versions must say so.

### C-23 (2026-12-01) S2 access method: submission route, recorded by the provider

**S2 concerns the route through which the job was submitted, as recorded by
the provider.** The interface used to retrieve the record is known to
whoever retrieves it and is captured by the record producer, not obtained
from the provider, so it does not count for S2. The submission route is a
choice made in the submitting application: if the provider does not record
and return it, rate `application_only` (rule 1), as for S4, not
`unavailable`. If the provider records it as a returned field, `direct`;
through a query filter, C-20 applies. An identity of the submitting user or
account is not an access method.

### C-24 (2026-12-06) Values available by default

**A value that the provider returns by default for completed jobs is rated as
if no condition applied** (`direct` or `derivable`), even if the user can
suppress it, for example by submitting a private job or opting out of usage
data; name the option in `note`. `conditional` is for values that require a
non-default choice, plan, device, or route, or that expire within 30 days or
on retrieval (C-16). Added during the resolution of round 1; it applies to the
resolved ratings, not retroactively to the two independent codings.

### C-25 (2026-12-06) `[docs-login]` does not set the rating

**The tag marks a row; the rating still follows from what the public sources
show.** If they do not show that the value is obtainable, rate `unavailable`
(the definition covers "the sources are insufficient to show that it is").
Rate `application_only` only if they show that the value exists only in the
submitting application or client, for example a choice made at submission
that the provider does not keep. Rule 4 limits the rating to what the public
sources support; it does not move a row towards `application_only`.

### C-26 (2026-12-06) Derivable for every accepted program

**A program attribute is `derivable` only if it can be computed
deterministically for every kind of program the platform accepts and
stores.** If it can be computed only for some, for example straight-line
circuits but not programs with run-time control flow (loops, branches,
dynamic qubit allocation), rate `conditional` and name the program kinds. The
condition must lie in the program, not in missing tooling: a value that is
determined by the stored program but for which no tool exists is still
`derivable`. Added during the resolution of round 1; it applies to the
resolved ratings, consistently across platforms (Q4–Q6 for IBM Quantum,
Amazon Braket, Microsoft Azure Quantum and Quantinuum were reviewed under it).
