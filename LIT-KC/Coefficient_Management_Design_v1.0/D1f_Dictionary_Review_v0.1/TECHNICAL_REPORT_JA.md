# D1f — Phase2辞書とPhase3評価系列の意味的対応の限定検証

2026-12-28｜**SOURCE_DEFINITION_REVIEW_PASS / CONTEXT_CANDIDATES_ONLY / SEMANTIC_BRIDGE_HOLD**

## 1. 使用した原典
- Phase2辞書生成時の元指標定義：[85項目Metric Registry v02](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-04_Profile/data/LIT-P1-04a_Metric_Registry_v02.json)。移行コードで `indicator_dictionary` に引き継がれる原典。実SQLite辞書全行を今回直接再取得したわけではない。
- AE景観の5/10/15区分：[C12の30行凡例](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C12_landscape_validation/EV1a_LandUse/data/C12_Landscape_Legend_5_10_15_v01.csv)。Phase3のES16とは定義体系が異なるので自動1対1変換はしない。
- Phase3：K2原典36系列 `K2_36_SOURCE_EVIDENCE_MATRIX.csv`、およびD1eの候補36行。

## 2. 原典指標の構成
Phase2の85指標：Spectral=10、Terrain=13、Thermal=2、Land Use=27、Morphology=24、Institutional Context=9。これらは景観・土地利用の状態を記述する変数であって、Phase3の12基本指標／36評価系列と同一の指標ではない。元のENV-07c1移行は `REGISTRY_PASS_VALUE_AUDIT_PENDING`、class_indicator_candidate=1275も `unverified_candidate` である。

## 3. 実施結果
Phase3の36系列（A05 27、A07/A08 9）に対し、意味・対象空間・土地利用の観点からPhase2の17種類の指標を**関連するコンテキスト変数**として選び、計76ペアを [候補CSV](https://github.com/wyan60/LIT/blob/main/LIT-KC/Coefficient_Management_Design_v1.0/D1f_Dictionary_Review_v0.1/PHASE2_CONTEXT_CANDIDATES.csv) に登録した。これは説明・参照の候補を列挙しただけで、既存原単位式への導入、計算来歴の証明、Phase2辞書とPhase3実DBとの意味的外部キー確定ではない。**正式ブリッジ認定0件、旧A05 Value/Rule/Runの新規認証0件。**

特に、PR-01とLU_103/LU_104、PR-02とLU_101、PR-04とLU_220、EN-01と森林・農地の区分、EN-04と建物被覆/階数は関連付けて考察できるが、対応が科学的に妥当でも旧計算の入力資産IDや係数適用を裏付けるわけではない。

## 4. 正式リンクに必要な条件
(1) Phase2実辞書の原本値・版・SHA、(2) Phase3原単位定義と実際の適用条件、(3) 同一概念か／関連背景変数か／計算入力かの関係型、(4)単位・分母・年次・空間単位とES16/AE階層の整合、(5)実計算のRule・Run証拠、(6)科学的用途判断・承認者・適用範囲。証拠が不足すれば `HOLD` とし、自動JOINしない。原本DB、既存Viewer、EN01炭素評価は無変更。

## 5. 推奨ゲート
D1fの成果はU01検索画面での**参考タグ**としては設計可能。U02/U03の「計算に使った原単位・入力」リンクの正式表示はまだ不可。Phase2辞書の主キーとPhase3原単位の機能的な関係を同一IDとして扱わず、`RELATED_CONTEXT_CANDIDATE` と `DIRECT_COMPUTATIONAL_DEPENDENCY` を厳格に区別する。次のゲートは参照可能な既存原典と実計算式・Ruleの限定監査であり、自動的にD2本番接続へ進めない。
