# P5-01 研究責任者判断：歴史的土地利用図の時点・空間範囲の不整合 v1.0

判断日: 2027-01-01

## 正式決定
歴史的土地利用図は時点と対象空間範囲が異なるため、独立Local GeoFMのT0/T1/T2の学習入力・土地利用自動分類の教師として原則採用しない。歴史的研究素材としては採用済みのまま原典・根拠・来歴を保全する。

将来必要になった場合にのみ、(1)藤沢市エリア FUJISAWA_AREA、(2)研究対象全域 STUDY_AREA_FULL を別空間スコープで評価する。藤沢市西北部などの原資料範囲を藤沢市全域と自動同一視しない。原図の未観測地域を補完・外挿しない。観測年、分類定義、区域、分母が違うものを一体の時系列・変化量として計算しない。歴史的共通支持域での比較は科学的目的があるときに改めて判断する。

HC01–HC03、HC10-B等の1954–2000年の歴史的割合や図は当時の研究対象範囲限定の歴史記述として保持。2006年頃の歴史素材と2015年基準を分離。H27 2015土地利用は独立評価用に保持し教師流用しない。現行DEM5A/Physical13とPhase3/4凍結成果は不変。

## Gate
Research materials: ACCEPTED.
Historic landuse -> T0/T1/T2: EXCLUDED.
Historic landuse -> T3 historical context: conditional.
Historic landuse -> EVAL: scope- and epoch-matched specific comparison only upon future director decision.
Rights and direct-model-specific input scientific gate unchanged.

## Agent次工程
歴史的土地利用図の全域整合・時系列統合を当面の優先課題から外す。T1/T2の他の地域文書とstatementの時点/権限/地理支持を先に構造化し、必要時に2つの空間スコープを独立検証する。
