# LIT Knowledge Core T6 — 互換性・導入前監査（2026-12-27）

**独立監査28/28 PASS／正式DB統合と科学的採用HOLD**。

対象はPhase3原単位DB（17表・45値）、T5独立Provenance DB（10表）、T4診断レシート。原本をread-onlyで直接照合。T5とDesign_03の7表契約で同名表は3表だけ、同名列一致は `kc_variable` 3/7、`kc_formula` 5/7、`kc_formula_io` 4/5。残りの `kc_formula_applicability`、`kc_formula_asset_binding`、`kc_model_dependency`、`kc_external_key_bridge` はT5内に同名表がなく、Design_03の仕様を満たすものではない。

T4実登録Value/Rule・実行レシートとT5結果の参照整合、偽実行者認証、偽科学承認・偽本番昇格拒否を独立テスト。元DB・A03・A05・GIS・Viewerは一切改変していない。Phase2 Knowledge Coreの現物は今回直接検査しておらず、既往監査のみを参照。

**T6結論**：既存IDを維持する独立Registry方式を継続。適用条件・データ資産バインド・モデル依存DAG・外部IDブリッジの4機能を別版で検証し、実行認証と科学的判断を分離。G2-04 NDVI–AE-PCAはNDVI中間候補式に保持し、EN-02炭素フローへ無検証で採用しない。研究責任者ゲートで停止。

詳しい成果はGitHub公開HTML、Private ZIP、図表入りPDF、`T6_SCHEMA_COMPATIBILITY.csv`、`T6_TESTS.csv/JSON`、`T6_READONLY_AUDIT.json`、`t6_audit.py`。