# P5-01 G1b 地域文字情報・記述候補の一次選別報告 v0.1
Date: 2027-01-01
Run type: Interactive connector execution, not a scheduled Agent run
Status: DOCUMENT_INDEXED / CLAIM_INDEXED / SCIENTIFIC_TRAINING_APPROVAL_HOLD

## Scope and evidence
Applied approved P5-01 temporal screening v0.2 (2015 target; 2013–2017 reference, 2010–2020 review, older stable histories by content-specific temporal applicability). Selected public existing evidence from GitHub LIT-KC/Regional_Ontology_v0.1_20261229, Phase4 P4_G3, and wyan60/note C08 original survey audit. Source document contents remain largely in separately preserved restricted archives.

## Outputs
- P5-01_TEXT_DOCUMENT_INDEX_v0.1.csv: 10 indexed document/document-group records; a source index record is not identical to one discrete original document. Original 2005/2008 research reports distinct.
- P5-01_STATEMENT_CANDIDATES_v0.1.csv: 7 provenance-linked assertion/audit candidate rows, only those explicitly supported by public source indexes. NOT a dump of 10 historical claims from private report.
- Current source-screening catalog v0.2: 18 records, 16 HOLD, 2 EXCLUDE_TRAIN; 2017 C11 classification is temporally within proposed +/-2 year range but remains EXCLUDE_TRAIN owing to label leakage.
- GitHub registered for reports and catalogs, fresh fetch readback required at closeout.

## Grounded observations
- 2005 and 2008 original regional research report volumes retained privately. Joint index: 14 selected sections/articles, 10 historical claim candidates, still SCIENCE HOLD. No full 2006 master's thesis; not conflated.
- Regional literature index: 16 source candidates, 6 relation candidates, original acquisition and scope unresolved.
- Y06 (historic valley 6, Yanagiyato): 8 source records (7 web), 12 relations and 5 gaps; geometry alignment HOLD. 2006 observation after park opening, cannot be pre-intervention baseline.
- D02-01: eight figure label points from 2006 historical map are *not* surveyed valley boundary polygons. Prior georeference residuals not independent accuracy guarantee.
- P4-G3: 18 historical regional context candidates, zero certified current Z03 geometrical joins; name-based matching is not training truth.
- C08 original 2015 urban planning survey inspection: source geometries and code schemas described; H27 classification labels must not leak into unsupervised landuse category discovery. Survey audit created in 2026, not 2015 text authored in 2015.

## Processing boundary
No private original files were downloaded, indexed at full text, transformed, or redistributed. No new maps or embeddings or model training. GitHub blob SHA refers to indexed public reports, not original source SHA validation. No member of the 7 assertion rows is thereby accepted as a 2015 training fact.

## Remaining work to resume
1. For 2005/2008 research report sources, locate registered restricted archive, inspect bytes with authorized read-only scope, split their 10 recorded historical claim candidates by observation/claim creation time/valid period/geography, assign statement-level source location and C1–C7.
2. For Y06, verify source URLs and 2015 validity; isolate pre-2015 knowledge versus current retrospective description.
3. For C08/H27, inspect original rights and source SHA, quarantine ground truth field(s).
4. Create explicit source and statement registry with source_count per area and comparison of text coverage bias.
5. Develop standalone embedded-figure HTML/PDF with validation and update Master Catalog only after archive readback.

## Follow-on
Tracking Issue #77. Separate scheduled Agent follows the established scope, non-destructive; scientific adoption remains HOLD.
