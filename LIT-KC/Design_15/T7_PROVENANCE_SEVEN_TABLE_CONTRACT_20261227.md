# LIT Knowledge Core Design_15 T7 — Design_03全7表の独立Provenance契約検証
2026-12-27｜実データT4/T5をread-onlyで参照｜**隔離DB技術検査38/38 PASS・正式KC/科学HOLD**

## 実施対象
T4の実PR-01実行レシート、T5独立レジストリ、Phase3原単位DBの2026-12-26確認済み版（SHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`）。元DBの読み取りは `mode=ro&immutable=1`、入力3件の前後SHA不変を確認。Phase2正本はT7では未取得。

## Design_03の7表実装
| テーブル | 独立DBの行数 | 機能 |
|---|---:|---|
| kc_variable | 7 | 観測・係数・出力変数 |
| kc_formula | 2 | PR-01候補、G2-04 NDVI中間候補 |
| kc_formula_io | 7 | 入出力役割 |
| kc_formula_applicability | 3 | PR01の10300/10400とG2-04の区別 |
| kc_formula_asset_binding | 2 | 実Phase3係数DB、A03森林面積アーカイブ |
| kc_model_dependency | 0 | 未検証の依存リンクを創作しない |
| kc_external_key_bridge | 5 | Phase3 Value/Rule、T5 Run/Resultなど |

既存Phase3原単位のValue・Ruleが実在し、T5のRun・Result参照に接続可能であることを検証。ただしT7では**新規評価Runを実行していない**。

## 38件の検査
- 7表スキーマ、SQLite `quick_check`・外部キー、元SHA、T4レシート、T5 Run/Result、正本Value/Rule参照を検査。
- PR01はH27森林コード10300/10400、地域Z03:4、土地利用年2015、分母 `forest_eligible_m2` に条件限定。県平均係数の参照年2024とは区別。
- 誤景観コード・地域・年次・分母は候補式の選択をHOLD。適合した場合も `CANDIDATE_DIAGNOSTIC_ONLY` であり、`ADOPTED` や実行者認証の証拠にはしない。
- 孤児Formula IO/Asset Binding/Dependency、重複Bridge、不正状態、偽値ID、モデル依存DAGの循環、偽科学的採用を拒否。
- G2-04の `NDVI=f(PC2,PC5,PC10)` は**NDVIを目的変数とする中間研究候補**。係数・実データBindingの移行はせず、EN-02炭素フローの直接推計式に転用しない。

## 判定
**技術互換性検査38/38 PASS**。7表の独立SQLiteを作成でき、T4/T5の来歴とともに空間・時間・式の適用条件を管理できることを確認。科学的精度、エンジンの暗号認証、Phase2正本との実接続、旧A05の行単位系譜、正式KC移行・Viewer統合は**HOLD**。既存Phase2/3 DB、A03/A05、GIS、Viewerに変更なし。

完全版はPrivate ZIP `LIT-KC-PROVENANCE-T7-001_v0.1_20261227_PRIVATE.zip`（独立SQLite・スクリプト・38ログ・manifest・図表入りHTML/PDF）。研究責任者の検収ゲートで停止。