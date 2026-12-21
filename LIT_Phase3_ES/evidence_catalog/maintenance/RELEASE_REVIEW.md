# Public release audit and exclusions

This GitHub repository is **public**. Do not upload raw DECC records, the original nonresidential/residential CSV files, the source ZIP, any individual-building microdata, restricted papers, or an unreviewed whole-directory archive.

## 2026-12-21 publication status

- 12 indicator histories, a common maintenance skill, chronological stage notes, source references, and outstanding issues: published.
- LIT-ES v1.0-rc1 binary archive: retained locally, **not** mirrored.
- The 45-row baseline coefficient values and K18u 249-row candidate register: the detailed CSVs are retained in the user's local catalog; **not yet mirrored here**. Those raw tables require checksum validation, column-level review, and small-sample disclosure review. Their absence must not be mistaken for missing original research.
- Mac source availability: 32 matched, 31 copied/verified, one baseline release ZIP excluded from ordinary copy. Not a completeness audit of all original sources.

## Pending transfer protocol

Transfer any candidate CSV only after: (1) verify provenance and SHA-256; (2) inspect every column and value for restricted records, personal locations, confidential paths or licensing; (3) suppress potentially identifying small-n results; (4) verify units, years, and code version; (5) commit and read back.

**Do not silently replace approved reference values.**
