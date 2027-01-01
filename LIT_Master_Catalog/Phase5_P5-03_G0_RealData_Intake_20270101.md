# P5-03-G0 実地域学習への移行判定（2027-01-01）

状態：SPEC_READY / P5-01 SOURCE RECORDS ACCESS_HOLD / REAL TRAINING NOT_STARTED。

P5-02 v2.1研究解釈報告を継承。Syntheticで64D/128D、相対位置、Shifted Window、Multi-scale検証が技術PASS。ただし実地域の科学的妥当性はHOLD。

P5-01確定方針：採用11群、原典検証12系列。2015基準。T0 Physical13、T1 構造化地域事実、T2 適格な場所参照付き文字情報、T3 学習後Knowledge Core、EVAL 2015土地利用と既存AE等。既存AE／Global GeoFMのラベル・重み・埋め込みを学習に用いない。2006-06-30は歴史資料代表日、DEM5A 2025-06-20はファイル日付で実測日とは区別。歴史土地利用図は基本学習から除外。藤沢市のみの歴史資料を全域真値へ拡張しない。

G0選択検収：まず既存Master Catalogと専門台帳から11採用群・12証拠系列の個別行を再取得し、現物SHA・ライセンス・CRS/10m格子原点・空間範囲・日付型・欠測・位置照合・時点差を確認する。優先候補Physical13: GSI DEM5A→C11 terrain→C11_Terrain_Physical13_Final10m.tif。ただし原本現物の再取得・SHA照合は未実施。T3/EVALの完全遮断と空間Holdoutを事前に試験。最初は入力ドライランのみ、実データ学習は別ゲート。

正式原稿：このターンで生成された P5-03_G0_PROTOCOL.md と P5-03_G0_DECISION_JA.md。研究責任者が承認した最終学習方法を先取りしない。Workbench RC8無変更。