# F99-02 source reconciliation pilot — 2026-12-31
Status: non-destructive detached candidate / source review partial PASS / science HOLD / Drive archive HOLD.

## Internal source
F99-01 registered graph 5,301 nodes, 9,931 typed relationships, SHA256 `e90a4279cbfd4fd3857e303a4f94cc0a99a445d64a5b5b49df020bef575683e5`.
Entity `LO-HOSP` 湘南慶育病院 = IDENTITY_GEOMETRY_HOLD; Claim `EC010` = 2017-11 establishment, SCIENCE_HOLD. Edge `LI:00624` MENTION_subject_DIRECT_LOCAL_CANDIDATE_REFERENCE links claim to entity, not proved ontology hierarchy.

## Five actual public source references
- [S1 Hospital history](https://keiiku.gr.jp/intro/about/) supports opening in November 2017 and October 2025 change to 50 regional comprehensive care beds; current listed capacity 250. Publication date not supplied.
- [S2 Hospital functions](https://keiiku.gr.jp/intro/feature/) names the hospital as core facility in the municipal Health and Culture Forest concept; describes rehabilitation, regional care, home support. Institutional self-description **does not prove an administrative designation** as 'regional medical hub'.
- [S3 Ministry of Health medical registry](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1424864600&kikanKbn=1&prefCd=14) confirms official name/address at Fujisawa Endo 4360 (site lists last update 2026-07-31); does not resolve GIS polygon geometry.
- [S4 Kanagawa regional medical vision](https://www.pref.kanagawa.jp/docs/f6z/cnt/f533059/p1081122.html) provides policy-level scope, not individual designation.
- [S5 Hospital collaborator list](https://keiiku.gr.jp/intro/hospital-collaboration/) lists collaborations but not measured outcome effects.

## Five candidate conclusions (all NOT adopted)
KP-F99-02-001: opening 2017-11 — supports internal claim, but exact use of 'establishment' vs 'opening' remains to be checked.
KP-F99-02-002: institution and address corroborated — partial support; geometry HOLD remains.
KP-F99-02-003: October 2025 beds change — temporally scoped extension candidate.
KP-F99-02-004: administrative designation as 'regional medical hub' — INSUFFICIENT_EVIDENCE/HOLD.
KP-F99-02-005: medical benefit / land price / employment causal effect size — INSUFFICIENT_EVIDENCE/HOLD.

## Deliverables and limitations
Local package `LIT-KC-LI-001-F99-02_v0.1_20261231_PRIVATE.zip` with source/proposal JSON, CSV, standalone illustrated HTML (inline SVG; no external image), Markdown, source/parent manifest and SHA256/ZIP-CRC PASS. The external URLs were examined through live Web retrieval, but no full immutable page snapshots, autonomous Web agent, or automated promotion into Knowledge Core. Original RC8 and 216 science HOLD unaffected. ZIP binary has not yet been saved and read back from Drive/GitHub. GUI acceptance of the next agent interface remains pending.

Next: source retrieval adapter, evidence comparison and approval workflow with deterministic provenance. Do not equate the current manual-pilot retrieval with an autonomous agent.
