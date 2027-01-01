# P5-04 G6-D | 研究責任者による複合系入力の簡素化方針
2027-01-01 · Issue #80

## 研究責任者の最新判断
- **PLATEAUに利用可能な建物高さはない**。利用可能と確認された属性は**階数**と**用途**。先行の属性辞書に height_m 列名があっても利用可能な観測値の証明ではない。高さを学習候補にしない。
- **PLATEAU建物とH27建物は単一の建物地物群**として扱う。両資産を別独立モダリティ・独立教師・二重重みづけしない。統合時は地物重複と時間差の必要最低限の確認だけを行い、盲目的な単純結合・重複カウントは避ける。学習入力候補は建物形状、階数、用途のみ。
- **農地筆は筆ポリゴンの形状のみ**。農地種別・用途分類・行政属性・編集年を説明変数にしない。ただし観測・編集・公開年などは出典/時間メタデータとして保持する。2015現況と2021筆情報を無条件で同一視しない。
- 属性の網羅的監査を行わず、**目的選択型の最小検証**とする。Geom validity / duplication / provenance / time / rights (necessary checks) only.
- Morphology24 is derived from building and parcel data: prevent double counts; when equivalent geometry tokens computed, do not also treat derived features as independent observations.
- Exclude existing H27 **land-use classification labels**, AE/Global GeoFM embeddings/labels and KC ontology as teachers or learning inputs. Building use property should be considered only if it is an independent per-building original property, not a posthoc landscape label and source rights/time permit.
- Natural→composite→text curriculum and 10m anchored 64D representation remain unchanged; no real multi-training until source eligibility decisions.

## Clarification about prior G6-C
Previously G6-C flagged the missing property-semantic examination and proposed systematic nested-properties expansion. **That plan is superseded**. User asks for targeted building geometry/floors/use and farmland polygon shape, not all properties. Metadata presence `height_m` does not establish usable data.

## Next minimal G6-D engineering
1. Read only relevant building polygon features and `floors_ag`/floor information, `usage` from original properties, plus a source provenance key; for H27 choose physical shape, avoid decoding unrelated ITEM fields.
2. Select one building representation with a documented overlap-resolution strategy, without assuming which source is authoritative for a given polygon. No wholesale field auditing.
3. Read parcel geometry only and retain time/source metadata; no farm class labels.
4. Prototype 10m anchor geometry tokens, preserving original polygon footprint and observation year; isolated internal validation, no private source publishing.
5. Halt for science/rights decisions before actual training on new restricted sources.

**Status:** RESEARCH_DIRECTOR_INPUT_SCOPE_FIXED / IMPLEMENTATION_AND_SCIENCE_ADMISSION_PENDING. No data rewriting, source merging, independent external Agent or model training executed at this stage.

## 2027-01-01 source-first correction (supersedes height-unavailable assertion)
**Important:** The claim that C03 PLATEAU building height is unavailable was WRONG. Actual upstream CityGML `bldg:measuredHeight` mapping `height_m` was recorded in C03 2026-11-11 original extraction, and prior actual saved attributes confirmed **17,007/17,142 non-null heights**. Keep building group unified and avoid irrelevant field audit, but treat height as **observed candidate**, not automatically included or ruled out; retain scientific and usage decision. [Evidence and precise limits](P5-04_G6D_PLATEAU_ORIGINAL_SOURCE_VERIFICATION_20270101.md).
