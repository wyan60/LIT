# P5-01 Y06 2015 event-level statement screening v0.1
Date: 2027-01-01
Run ID: P5-01-RUN-20270101-Y06EVENT01
Status: DIRECT_2015_EVENT_CONFIRMED; SCIENTIFIC_TRAIN_HOLD

## Previous state / criteria
Read LIT Master Catalog README+MANAGEMENT_POLICY, P5 Agent runbook, selection criteria v0.2, source/document/statement catalog, previous Y06 spatial decision, last Y06CROSSWALK manifest and Issue #77. No historic data recomputation.

## New independent primary web records
Official Chigasaki City event page C1012634: 2015-03-28, 33 participants (19 children, 14 adults), walk through historical valley landscape including Yanagiyato Pond, meadow and east ridge, workshops, cooperation with Park Association and Yanagiyato nature group.
Official event page C1015891: 2015-11-21, 20 participants (10 children, 10 adults); observation in rice field, soil/wetness, levees and drainage, educational workshop, same associated entities.
These are official detailed descriptions of two observed events. They are more specific than earlier 2016 policy retrospective and do not require assuming an unverified FY2015 KPA report. Page last-updated date (2023-05-17) is separate from event date 2015. Published-at-event-time is NOT verified.
Two event rows and 12 atomic statements are added in separate catalogs. 53 means two-event summed **attendances**, NOT distinct people or all FY2015 activity attendance. Geographic identity 柳谷=谷戸6 previously approved by research lead; exact event-point-to-historic-core polygon remains untested.

## Feature vs label / epistemic boundaries
- Direct event date / cooperating actors / route names: material for a 2015 retrospective regional context **after training corpus and rights gate**, but no inference of 10m feature labels.
- Participant numbers: observation about event participation, not resident population density; repeated attendance unknown.
- Rice field, valley pond, levee, grassland and forest are **narrative mentions** not exhaustive land-cover maps. Do not turn them into pixels or positive labels without independent survey geometry.
- Toad tadpole and dragonfly larvae mentions in official event descriptions: not systematic biodiversity survey, no independent species detection quality or abundance.
- Conserve three relation levels: observed activity relation, source-described ecological interpretation, causal ecological impact. Only the first is supported by these event pages.
- Page current publication is later than 2015; event facts are retrospective. Train-input use requires a scenario explicitly allowing retrospectively published claims plus leakage/rights gate. Independently validate as-of-2015 knowledge if strict historical availability is needed.
- Combined source C1 A direct 2015 event; C2 A independently authored municipal records vs current LIT models (source independence not model training guarantee); C3 B geography named/route without event polygon; C4 A; C5 B original official HTML content read but byte snapshot/SHA not independently verified; C6 B rights review pending; C7 U regional text-density bias unmeasured.

## Technical validation
12 statements are separately grounded to page C1012634 or C1015891, non-destructively registered. GitHub roundtrip and Git blob IDs in run manifest. Source original HTML bytes SHA not verified; self-contained report generated with embedded SVG, separate SVG source. Browser GUI, formal Drive save/readback not completed.
No scientific model training, release, AE labels or Phase3/4 asset changes.
## Next work
Cross-check whether specific site names correspond to archived detailed survey plots and dated 2015 field observation records; don't convert event route names into 10m labels. Extend text-corpus coverage beyond the well-documented Y06 and evaluate geographic sampling bias. If no additional source available, mark missing evidence and move to another valley rather than over-exploring one area.
