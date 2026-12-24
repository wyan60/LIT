# R07-L3 v0.3：Mac実機での増分レイヤ試験受領

2026-12-24 JST。ユーザーがMacBookPro14のTerminalで実行した出力を受領。**ユーザー実機ログに基づく確認**であり、このAIがMacで独立実行した記録ではない。

実行：`python3 tools/test_incremental.py "$PKG"`（展開先 `~/Downloads/LIT-P6-MAP-AUTO-001_v0.3_20261224_PRIVATE`）。7テストの各行が `ok`、`Ran 7 tests in 0.411s`、`OK`。

| Test | Mac result |
|---|---|
| test_add_new_vector_and_raster_to_correct_groups | PASS |
| test_candidate_descriptor_cli | PASS |
| test_hold_denies_raster_only | PASS |
| test_missing_source_denies | PASS |
| test_public_rights_denied | PASS |
| test_registry_removal_excludes_both | PASS |
| test_tampered_sha_denies | PASS |

**テストの意味：** `test_incremental.py` が一時ディレクトリ内に合成レジストリと表示ファイルのコピーを作り、Manifest GeneratorおよびNode分類を検証したもの。**元のGitHub正本台帳、既存Viewer UIへの実際の追加・削除は行っていない。** この結果はMac実機の**隔離増分ロジックPASS**であり、Chrome上で新規レイヤが出現・消失する end-to-end PASSではない。

今後の残ゲート：実際の別派生Viewerにおいて新規ラスタ／ベクトルを登録し、manifest再生成→再読込→表示／削除をChromeで検収すること。AE汎用overlay、科学的採用、利用許諾は従前HOLDを維持。R07-L3以外の工程には着手しない。

状態：`R07-L3_V03_MAC_SYNTHETIC_7_7_PASS__BROWSER_E2E_HOLD__DIRECTOR_GATE`。
