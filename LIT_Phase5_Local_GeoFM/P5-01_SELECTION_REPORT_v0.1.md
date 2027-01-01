# P5-01 素材選別と適合性一次判定 技術報告 v0.1
2027-01-01 · Status: CATALOG_SCREENED / ORIGINAL_BYTES_AND_RIGHTS_HOLD

## 目的
2015基準の独立Local GeoFM（64D/128D）研究に供するマルチモーダル素材を七条件で一次選別し、基礎学習・派生・文字情報・独立検証を混同しないようにした。高解像度衛星画像は基本学習の対象外。既存AE/Global GeoFMの埋め込み・教師・重みを使わない。

## 実施
Master Catalog README/MANAGEMENT_POLICY既読。DATASET_REGISTER / ASSET_REGISTER / REFERENCE_REGISTER / LOCATION_REGISTER / OPEN_ISSUESの必要レコードを選択照合。C11 4都市合成監査JSON、A08原典manifest、2015/2020人口候補manifestを既存GitHubで照合。判定規程と18件の候補台帳を保存・回読。

## 判定結果
- 候補レコード総数18（同一原典の別所在・派生・文字群等を含む。独立した原典18件ではない）。
- HOLD_PENDING_EVIDENCE: 16
- EXCLUDE_TRAIN: 2（2020人口は未来情報、2017景観区分/NDVI-PCAは時点/既存分類学習漏洩リスク）。これらは保存し、評価等の別用途を検討する。
- ELIGIBLE_TRAIN（正式受入）: 0。原本バイト、利用条件、学習特徴と正解ラベルの分離が未確認のため。
- 既存H27統合監査報告値: 土地利用12,198ポリゴン、建物18,071ポリゴン。今回GPKG現物を再検査した数ではない。

## 重要な技術判断
1. 文章文書と文章中の各主張の時点は異なる。著述年が後でも2015時点の事実を記述する場合がある。ただし後年の知識を含む学習は別途確認/科学的承認までHOLD。
2. 原始H27のLUSEH27のような属性は地理的な事実の記録と、評価の正解ラベルとが混ざる場合がある。土地利用の自律的形成という評価目的に照らし、クラス列を独立検証へ隔離しうる。対象を固定した学習前に判定。
3. Physical13/T4は重複派生の可能性を持つ。全てを独立特徴量の数として数えず系譜を調べる。
4. 台帳登録のSHAやGit blob SHAは、未取得原本の新規独立SHA確認を意味しない。
5. C7の情報量偏在は原則除外条件ではなく測定・層化・重み感度試験の対象。希少な地域記録を排除しない。

## 次の非破壊作業
G1a 地形・土地利用・建物・人口等の現物取得条件とsource-id照合（権利と原本を非公開保持）
G1b 地域文字資料の文書カタログとstatement-level抜き出し（place/time/provenance）
G2a 2015 valid time、source publication、後年knowledgeの時間漏洩判定
G2b 生データ、派生特徴、教師・評価専用を分けて独立性を再判定
G2c coverage/bias（文書密度と地理範囲）をマップ化
実験・学習はP5-01科学的受入後。既存Phase3/4資産の上書き禁止。

## 参照成果
- P5-01_SELECTION_CRITERIA_v0.1.md
- P5-01_MATERIAL_CATALOG_SCREENING_v0.1.csv
- agent/P5_AGENT_RUNBOOK_v0.1.md
- agent/P5_AGENT_PROGRESS_20270101.md
