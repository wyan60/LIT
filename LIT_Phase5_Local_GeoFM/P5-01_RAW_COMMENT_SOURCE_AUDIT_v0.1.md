# P5-01 Historical field-comment source audit v0.1
Run: P5-01-RUN-20270101-COMMENT01
Status: ORIGINAL_TEXT_BYTES_VERIFIED / COMMENTS_METADATA_READ / ETID_CROSSWALK_HOLD / SCIENCE_TRAIN_HOLD
Date: 2027-01-01

## Resumption and scope
Read LIT Master Catalog README, MANAGEMENT_POLICY, Phase5 runbook, screening criteria v0.2, source indexes, last RESP01 manifest and Issue #77. Avoided rescanning old Y06 activities and did not modify Phase3/4 assets. Research-lead authorizes non-destructive work without routine GO gates. Boundary: original comments, student identifiers, photo URLs, coordinates stay restricted and do not appear in public outputs.

## Newly recovered original material
Google Drive named **調査ポイントファイルwith-ID.txt**, file ID **1pv2pJfW_1WiZkHpjMcBHLXOwg4C-2KVM**, 305373 bytes. Independent SHA256 **d956031e27e1d4fb187469709c78d7386e69b436638c465fcc095234cb7f5b07**, matching provider metadata. UTF-8 decoding failed, CP932 decoding succeeded. TSV contains fields ET-ID, student ID, booklet type, booklet number, latitude, longitude, comment, photo URL. CSV/TSV record parsing preserves multi-line comments (2104 physical lines become 1748 data records + header). These 1748 rows have eight populated fields. There are 1653 distinct comment strings (not 1653 independent documents) and 45484 Unicode characters in comments; 1739 unique coordinate pairs (not 1739 distinct field visits). Source URLs are protected, not republished.

## Aggregate source and bias diagnosis
The 1748 text records are distributed across booklet types A/B/C/D as 534/320/471/423; comments are present in all 1748 parsed records. Student-ID strings are 112 distinct values, but they are **identifiers in the source table, not a verified count of unique research participants or interview respondents**. The number of distinct (student ID, booklet type, booklet number) keys is also 112; this is source-structure evidence only.
The previously verified point workbook/archived derived point profiles report 1661 mapped point records. The difference **1748-1661 = 87** is newly documented and unexplained pending exact ET-ID linkage. Do not presume record loss, duplicates, geofiltering, booklets or events caused it. Prior provenance script processes records from point XLS only; it does not establish row-level parity with the independently found TXT.
Booklet types are not valley IDs. The TXT contains no independent direct valley column; **no A→Y01 correspondence is inferred**. Only source-level global and booklet-type aggregates are exported; raw coordinates/identifiers/sentences/photos remain private.

## Scientific screening
C1 B: source creation/modified years and statement valid-time unverified at comment level; C2 B: raw historical comments predate existing AE/Global GeoFM but user/response records may repeat; C3 B: numeric coords, CRS assumption needs verification and per-valley ET-ID join absent; C4 A: substantive local observation wording exists; C5 A for original TXT bytes plus decoding/record parsing, not all upstream respondents; C6 U: individual comment reuse rights, consent and redistribution unresolved; C7 U: sampling, row/booklet duplicates, and regional bias. No official TRAIN input adoption. Sources used as **non-public audit and provenance**, not label supervision.

## Further run queue without GO
1. Within the same non-destructive workflow attempt exact ET-ID relation between original point XLS and this TXT without publishing any identifiers, then publish only per-valley aggregate counts where robust.
2. Probe source keywords/related-term workbook (already separately byte verified) for whether they are derived from comments or distinct documents; do not count derived workbooks as independent sources.
3. Search any filled survey forms distinctly from the blank 2009 A3 template; if none in connected accessible corpus mark NOT_FOUND_IN_SEARCH not NONEXISTENT.
4. Build future T0/T1/T2/T3 ablation only after scientific training-input approval.
5. Archive evidence and self-contained figure; Master Catalog/Issue #77 tracking; original private content stays untouched.
