# Evidence compilation instructions (one platform per agent)

You compile **primary-source evidence** for a human coder who will rate how well
a quantum computing platform exposes provenance attributes. **You do not rate.**

## The question the human coder will answer per attribute

> Can an authorized user of this platform obtain this attribute **for a
> completed job** through a documented provider interface (SDK, REST/gRPC API,
> generated client), as of the **July 2026 verification cutoff (2026-07-19)**?

Your job: for each of the 41 attributes in `attributes.csv`, find and record the
documentation/source evidence that lets the coder answer this.

## Hard rules

1. **No ratings.** Do not write words like direct, derivable, conditional,
   application_only, unavailable, not_applicable, comprehensive, partial,
   limited, good, weak, or any score. State facts only: what field/method/
   endpoint exists, what it returns, under which conditions, and what you
   searched for and did not find.
2. **Do not read** anything under `/workspaces/` (no local repositories, PDFs,
   papers or notes) and do not search the web for papers, preprints or tables
   about "quantum provenance" coverage. Do not open anything in the
   `qmill-org` GitHub organisation (including the ledger links in
   `platforms.md`); your seed URLs are already extracted for you. Use only the platform's own primary
   sources: official docs, API references, OpenAPI/JSON schemas, SDK source
   code, release notes, official examples. No blogs, forums or marketing pages.
3. **Read sources as of the cutoff:**
   - SDK source: read at the release tag of the listed version
     (e.g. `https://github.com/<org>/<repo>/blob/<tag>/<path>` or
     `raw.githubusercontent.com/<org>/<repo>/<tag>/<path>`), not the default
     branch.
   - Packages/release notes: the listed release and notes up to it.
   - Unversioned docs/API references: try the Internet Archive snapshot
     `https://web.archive.org/web/20260719/<url>` first. If none exists, use
     the current page and put `current page, no July 2026 snapshot` in
     `cutoff_note`.
4. Distinguish clearly, in factual terms, where relevant:
   - returned for a **completed job** vs only chosen at submission and not
     returned afterwards;
   - retained/retrievable from the provider vs existing only in the local
     client process;
   - device data **linked to the specific job** (identifier, job-specific
     snapshot, as-of-time query) vs only current device values (matters for
     QC10);
   - available for all jobs vs only some backends/devices, access paths, plans,
     opt-in settings or retention windows (name the condition);
   - for aggregators (Amazon Braket, Azure Quantum, qBraid): a **common field**
     for all supported providers vs provider-specific or pass-through metadata
     (name the providers);
   - for non-gate platforms, use the analogue columns in `attributes.csv`, and
     say if neither the attribute nor its analogue seems to exist for the
     technology.
5. If a value can be computed from other retrievable fields, say which fields
   (e.g. "`createdAt` and `startedAt` both returned on GET /jobs/{id}").
6. If you could not find evidence, say exactly what you searched (URLs, file
   paths, search terms) in `searched_not_found`. Do not guess.
7. Quote short verbatim excerpts (≤ 40 words) from the source in `excerpt`.

## Output

Write a CSV (RFC 4180, UTF-8, quote every field) to the path given in your task,
with exactly 41 data rows (one per attribute id, in `attributes.csv` order) and
this header:

```
platform,attribute_id,attribute,evidence_url,interface_and_version,field_or_path,excerpt,conditions,searched_not_found,cutoff_note
```

- `platform`: exactly the platform name given in your task.
- `evidence_url`: the exact URL(s) read (snapshot or tag URL); separate several
  with ` | `.
- `interface_and_version`: e.g. `Qiskit IBM Runtime 0.47.0 (tag 0.47.0)`,
  `REST API 2026-04-15`.
- `field_or_path`: field name, method, endpoint, schema path or source file and
  line(s).
- Leave a column empty rather than inventing content.

Also write a short `<platform-slug>-sources.md` next to the CSV listing every
source you read with its version/tag/snapshot, and any access problems
(e.g. archive snapshot missing, page requires login).

When finished, reply with: the output paths, the number of rows written, and
any attributes for which you found no evidence at all.
