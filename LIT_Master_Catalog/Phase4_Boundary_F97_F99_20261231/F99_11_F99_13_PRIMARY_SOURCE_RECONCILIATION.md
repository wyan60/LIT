# F99-11〜F99-13 一括実装・原典照合（2026-12-31）

**Execution status:** DETACHED_TECHNICAL_TEST_PASS / DRIVE_ZIP_BYTE_READBACK_PASS / SCIENTIFIC_HOLD / ORIGINAL_EXTERNAL_PDF_BYTES_ACCESS_HOLD / NO_AUTONOMOUS_AGENT.

## Aim
Test geographic evidence reasoning with *separately scoped* hospital and manufacturing records. Route source statements to target entity, time, unit, geographic/organizational support and quantity role; never make an observation a coefficient by inference.

## Actual retrieval and source limitations
Four live Web sources inspected, with URL and PDF/page section locator:
- 湘南慶育病院, 地域包括ケア病棟のご紹介 (2024-06-01): https://keiiku.gr.jp/common/pdf/inpatient_ward02_2024.pdf ; 230 beds in PDF hospital overview; 2020-04 historic PT/OT/ST = 50/38/10 and reported home-return-rate 88.4%, **not 2024 staffing/outcome**.
- 湘南慶育病院 current online overview: https://keiiku.gr.jp/intro/about/ ; 250 beds, **current page lacks a confirmed effective date**.
- MAX investor presentation Sep 2025: https://www.max-ltd.co.jp/about/ir/upload_file/m008-m008_04/kojin_202509.pdf ; page 9: consolidated FY2025-03 revenue 918 × 100 million yen, 2466 consolidated employees.
- MAX Integrated Report 2026: https://www.max-ltd.co.jp/about/ir/upload_file/m000-/Integrated_Report_2026S.pdf ; production-site descriptions for Tamamura and Fujioka, **no usable plant-level monetary sales**.

Web PDF text was available for inspection, but direct retrieval of the PDF original bytes to the execution container failed, and screenshot endpoint requests returned an error. Thus `original_pdf_sha256=null` for every source. No complete PDF-original SHA, source-page snapshot nor page-position byte audit is claimed. Page locators are reported with this limitation.

## Executed computation and negative tests
- 4 source entries, 10 typed observations, 10 questions, 10 Knowledge Proposals.
- 4 matching-condition candidates requiring researcher review; 6 HOLD.
- Candidate statuses consistently `UNREVIEWED / NOT_ADOPTED`; source observations `SOURCE_REPORTED_UNREVIEWED`.
- Hold cases: undated current hospital beds used as a 2026 dated value, beds as annual patient flow, 2020 home-return rate as 2026, consolidated MAX sales as Tamamura plant revenue, factory products as numerical output, output coefficients without denominator.
- Python unit test suite PASS (8 test methods incl. 10 parameterized question cases); ZIP member SHA/CRC PASS; PDF report locally rendered and inspected; HTML includes inline SVG and is self-contained.

## Formal artifact
`LIT-KC-LI-001-F99-11_F99-13_v0.1_20261231_PRIVATE.zip` = 22,294 bytes; SHA256 `88d28c9fb88652362509ed322179f878c13dbeb3ff1634de543e4f8b6ad5208a`.

Stored to Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1b25eyPzrrDUhSgvoq5v--ztt7kvyHYwZ`. Re-materialized, exact byte compare and SHA256 PASS. Archive contains reproducible Python, source/observation/question/decision/proposal CSV+JSON, Markdown, standalone illustrated HTML, SVG original, PDF, SHA manifest and test log.

## Preservation / gate
Frozen Phase3 RC8, current Knowledge Core, formal coefficient DB and 216 scientific gates unchanged. This is an agent-compatible **deterministic reasoning component**; the work was executed within the current session, **not** an autonomous separately running background Agent.

Next technical blocker is reliable acquisition of full original PDFs, document-level SHA, exact page/section/table extraction and science reviewer cross-check. No scientific coefficient or production write is authorized.
