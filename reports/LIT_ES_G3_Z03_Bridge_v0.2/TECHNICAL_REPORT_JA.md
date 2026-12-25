# G3第二増分 v0.2 — Z03選択ブリッジ（2026-12-25）
**G3進行中・科学的未承認・Mac実機検収待ち。**

凍結済み基本設計v1.0とG3 v0.1を維持。既存MapLibre Viewerの`lit:z03Selection`を受信する追加スクリプト`g3_map_bridge.js`を新設し、同一originのpostMessageで親シェルZ03 1–32へ同期。共通操作欄から選んだZ03も地図の既存`__lit_p2.selectZ03`へ送り、元Z03プロフィールと強調表示を再利用する。初期ESM非同期ロードを待って反映。M03は比較対象Aのみ、Bは変更しない。M04はZ03個別分析と誤認しないよう非同期とする。元M01–M06独立HTML、GIS、係数、A05実値、分類は**byte不変**。GH75個別ポリゴン同期や単一MapLibreでの常時表示・T2計算は対象外。

**技術検証**：Node構文検査PASS、bridge入力とイベントを静的検査、元原本ファイル不変照合PASS、ZIP CRC PASS、219ファイルManifest SHA PASS。Mac Chrome GUIのクリック実動作は未実施。
Private Library `/LIT_R07_Private/Integrated_Viewer_G3/LIT-ES-G3-INTEGRATION-001_v0.2_20261225_PRIVATE.zip`、10,131,126 bytes、SHA256 `002c949518d2a3a626c6864fc7bae9315b4c1fc6b12a705e0eea4f2397a69332`。保存後再取得byte一致。

![構成図](G3_Z03_BRIDGE.svg)

**検収ゲート**：G3第二増分は技術静的検査のみPASS、GUI/統合全体G3/G2/G4/G5はHOLD。
