# P4-G1 暫定証拠の使用・G2引継ぎ v0.2（2026-12-31）

研究責任者方針：「一致・不一致があれば暫定値として使用し、次へ進む」。証拠の未取得を理由にP4-G1を停止せず、出典付き暫定値を保持し、適用可能性の判定に応じてサンドボックスで利用する。

## 実装内容と実行結果
P4-G1の既存観測10件および独立監査10問を実ファイルから再利用し、3つの台帳を生成：
1. `PROVISIONAL_OBSERVATIONS.csv`: 出典ID、値、単位、施設／企業スコープ、時点の記述、有効日確認状態を保持。10件すべて `PROVISIONAL_SOURCE_REPORTED`、正式採用なし。
2. `PROVISIONAL_APPLICABILITY.csv`: 条件一致候補2件（Q04 2020-04の理学療法士50人、Q06 FY2025-03のMAX連結売上918億円）、HOLD8件。条件一致候補は対象・時点・指標が明示された**未承認の評価サンドボックスに限る**。既存原単位・LIT-ESに反映しない。
3. `PROVISIONAL_COMPARISONS.csv`: 湘南慶育病院の異なる資料の230床／250床を併記。算術的差は20床だが有効観測日が確定していないため、**「20床増床」「年次変化」とは断定しない**。競合する値を一意に統合しない。

## Scientific guardrails
- 病床収容能力を年間患者数に転換しない。連結企業売上を工場売上へ配分しない。分母・観測時点が不明な値を原単位にしない。
- 一致は科学的採用ではなく、条件付き使用可否。HOLDされた問いはその問いの評価入力として使わず、観測レコードとして保持し比較や探索には利用できる。
- 全レコード `NOT_ADOPTED` / approval=NO。Phase3 RC8、Knowledge Core、正式原単位DB、科学的HOLD 216件は無変更。
- 今回は既存登録資料の再利用・規則照合であり、新しい外部Web/PDF取得や独立したGold Label精度試験は未実行。

## Output and verification
`LIT-P4-G1_Provisional_Evidence_v0.2_20261231_PRIVATE.zip`
SHA256 `52c4d9d4d20e1059159a0feec69c3b90b7a3daed6320070fcc86ab2917e9be05`, 11,239 bytes. 10 deterministic integrity/negative tests PASS, original ZIP member CRC and member SHA PASS, standalone illustrated HTML (inline SVG), SVG original, MD/PDF, source and run manifest.

Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file id `1xLCgB5DDaw0M-Z2_7EUtQST2htXvHPOM`: uploaded, rematerialized, SHA256 and exact byte compare PASS.

## Next scope
P4-G2 can now reuse provisional evidence as **read-only, explicitly unapproved, typed observations** for query planning and sensitivity proposals. Do not treat conditional input candidates as formally approved coefficient values or auto-promote to authoritative Knowledge Core. For independent extraction accuracy measurement, separately construct verified reference labels from accessible documents as a later parallel validation lane.

Referenced policies: [P4-G1 Evidence Continuity](P4_G1_EVIDENCE_CONTINUITY_POLICY_20261231.md), [P4-G1 independent audit](P4_G1_INDEPENDENT_EVIDENCE_AUDIT_v0.1.md).
