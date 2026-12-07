# Source-reading rules (supersede the "Reading sources" section of INSTRUCTIONS.md)

Settled 2026-11-20. These describe only WHICH sources/versions to read; they say
nothing about ratings, and you still must not rate.

R-1 Releases. Read the latest stable release (no dev/rc/beta) published on or
    before 2026-07-19. Resolved: qiskit-ibm-runtime 0.48.0; dwave-ocean-sdk
    9.4.0; amazon-braket-sdk 1.124.0; perceval-quandela 1.2.4; iqm-client
    34.0.4 and iqm-pulla 13.0.4 (VTT QX). Versioned REST specs (IonQ v0.4,
    Azure 2026-01-15-preview, Qiskit Runtime REST 2026-04-15) are read as listed.
R-1a Dependencies pinned by a listed SDK: read the version the listed SDK pins
    (e.g. aqt-connector 0.3.0 for Qiskit AQT Provider 1.15.0; qcs-sdk-python
    as allowed by pyQuil 4.17.0).
R-1b Parallel release lines: read the highest version number released on or
    before the cutoff (e.g. pytket-quantinuum 0.59.1, not the 0.55.6 backport).
R-2 Unversioned documentation: use Internet Archive snapshots in this order of
    preference: (1) closest snapshot on or before 2026-07-19 -> tag
    [snap-before]; (2) otherwise closest after -> [snap-after]; (3) otherwise
    current page -> [current]. Put the tag at the start of `cutoff_note`.
    Rows relying only on versioned SDK source or a versioned spec need no tag.
    Find snapshots with the CDX API, e.g.
    https://web.archive.org/cdx/search/cdx?url=<url>&to=20260719&output=json&filter=statuscode:200
R-2a Documentation read from its own source repository at a release tag or a
    pre-cutoff commit is accepted in place of a snapshot (tag [repo-source]).
R-2b Snapshots of JavaScript-rendered pages: render them in a headless browser
    (e.g. Playwright/Chromium) rather than concluding they are empty.
R-3 Public sources only; never sign in. Public SDK/client source and generated
    API models count. If a row's documentation exists only behind a login,
    tag [docs-login].
R-4 If a listed source neither resolves nor has a snapshot, use the platform's
    other listed sources and tag [source-gone]. QuEra: use Amazon Braket
    Aquila/AHS docs and schemas, and Bloqade. Quandela: use Perceval docs and
    cloud.quandela.com (both have July 2026 snapshots); docs.quandela.com is not
    on the reading list.

Revision procedure: edit ONLY the affected rows of your existing CSV in place
(same header, 41 rows, same order, all fields quoted). Apply R-2 tags to the
`cutoff_note` of every row you touch, and also to untouched rows whose
cutoff_note already describes a snapshot/current page. Append a section
"## Revision 2026-11-20" to your sources.md listing each changed row id, what
changed, and why. Still no ratings and no rubric vocabulary.
