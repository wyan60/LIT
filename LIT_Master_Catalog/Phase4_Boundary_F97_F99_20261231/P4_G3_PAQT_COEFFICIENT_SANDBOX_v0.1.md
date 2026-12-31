# P4-G3 地域活動量・原単位証拠台帳と厳密JOIN監査 v0.1

2026-12-31 / TECHNICAL_CANDIDATE_PASS / SCIENTIFIC_LINKAGE_AND_ES_RECALCULATION_HOLD

## 実行内容
研究責任者承認の非破壊G3を実行し、P4-G1暫定観測10件、P4-G2公式証拠台帳、Phase3派生版に実在する `coefficient_value_inventory.csv` 45行と `K2_36_FORMULA_OCR_CROSSWALK.csv` 36系列を親ZIPの実体から取得し、親ZIP SHA256・各CSVメンバーSHA256を計測した。成果内の `PARENT_LINEAGE_REGISTER.csv` に版・所在・SHAを記録。正式Knowledge Core/原単位DBへの変更なし。

## 主要成果
- PAQT (Place–Activity–Quantity–Time–Evidence) 観測台帳10行。施設/企業単位、観測時点、数量種別、原典ID、暫定状態を保持。
- 原単位レジストリ45行の状態は candidate 38 + legacy 7。対象36系列の式・計算来歴crosswalkを元版から保持。どれも自動科学採用しない。
- 既存観測10件と原単位45件/式36系列の適用接続は、正式な観測→係数ID/Formula ID、適用空間・年次・分母の照合資料を欠くため **確定JOIN 0件 / ABSTAIN 10件**。科学的に関連がないとの断定ではない。名称類似JOINは禁止。
- 病床230床/250床を異なる資料の暫定比較として保持。差20床は算術差であって「増床20床」という観測事実ではない。
- 感度サンドボックス4ケースは1つの暫定比較と3つの明示的な**架空係数**による動作確認のみ。実LIT-ESのサービス評価・経済価値の感度分析ではない。正式ES再計算 **0件**。
- Knowledge Proposal 10件：全件UNREVIEWED、採用0。
- 原版CSVからの非破壊入力生成に関する **26/26規則・否定検査PASS**、抽出済みZIPを一時ディレクトリに展開したポータブル監査 **33/33検査PASS**（うち内部SHAファイル照合を含む）。科学的な独立正解率ではない。

## 保存・来歴
`LIT-P4-G3_Activity_Coefficient_Sandbox_v0.1_20261231_PRIVATE.zip`, 35,550 bytes, SHA256 `b8e5d61e23cf953feae929ecc2821e91b27dd156c8852e50218e98c719330879`.
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `16BhwJWRqBpVLZWp2zfVfH-_2j4Uvn1mj`. **Drive upload / re-materialize / raw byte compare / SHA256 PASS**. ZIP CRC PASS. Included: extracted parent CSV snapshots and lineage manifest, PAQT/EXACT_ID_LINKAGE_AUDIT/KNOWLEDGE_PROPOSALS/SENSITIVITY, formulas & coefficients read-only CSV, Python build and standalone replay verifier, SVG original, self-contained inline SVG HTML report, Markdown/PDF and SHA256 manifest. PDF re-rendered, Japanese text visually inspected.

## G3 limitation and next technical work
G3 actual ES sensitivity calculation requires a defensible formula or coefficient tied to **exact observation object, spatial scale, denominator, valid year, target metric and official/research candidate status**. None established for this current hospital/company sample; hence `ES_SENSITIVITY_HOLD`, not zero impact.

Priority: select facility agriculture PR-GH / PR-FIELD and their existing 2015 LandUse/2017 GeoFM/area/production data; examine exact coefficient/formula IDs, crop, growing area (not roof area by default), yield, electricity, years and spatial support. Then compute a clearly labelled shadow scenario *only if* source and denominator compatibility can be verified. Maintain RC8/Knowledge Core/ES baseline and 216 science HOLD unchanged; no formal coefficient adoption without researcher decision.

Source coordination: [P4-G3 Issue #74](https://github.com/wyan60/LIT/issues/74). Execution here is a local reproducible component, **not** an autonomously running independent Agent or an ES result endorsement.
