# Tier0 — A05/A07/A08の保存済みRun証拠の独立監査
2026-12-27｜**原本アーカイブ内部SHA整合122/122 PASS、旧結果行の実行Run認証HOLD**

## 対象
Private Library由来の既存原本ZIPを読取専用で再使用：A05 `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`、A07 `ES-M02-A07_PRIVATE_PR0506_v0.1.zip`、A08 `ES-M02-A08_PRIVATE_remaining_candidates_v0.1.zip`。A05 27系列、A07/A08 9系列に対応し、36系列横断台帳を継承。

| 工程 | コードとINPUT_MANIFESTのSHA | 設定とINPUT_MANIFESTのSHA | アーカイブ内部の出力ファイルSHA | 関連証拠 |
|---|---|---|---|---|
| A05 | PASS | PASS | 38/38 | 27外部入力宣言（このZIPに同梱なし）、27系列の統合ログ |
| A07 | PASS | PASS | 37/37 | 8件の係数算術ログ、PR05/06集計ログ、11原典snapshots |
| A08 | PASS | PASS | 47/47 | 原典15件のSHA 15/15一致、空間保存則と集計ログ |

**検査**：ZIP CRC3/3 PASS、コード・設定SHA各3/3 PASS、出力ファイル122/122一致。これは保管されたコード・設定・出力・段階ログの**アーカイブ整合性証拠**であり、当時の実行エンジンや各評価行の実使用Value/Rule/Runを証明する署名済みレシートではない。

A05 `workflow/INPUT_MANIFEST.json` は27件の外部上流入力を宣言し、今回のA05 ZIP単体には含まれない。別アーカイブの実物は既に存在するが、今回27件のすべてのSHAは横断検証していない。A07/A08でも別保存の空間ラスタ等の全入力再取得は未実施。

**判定境界**：A05の27系列・追加9系列の旧結果の行単位Value ID／Rule ID／Evaluation Run IDの真正性は36/36でHOLD。T4のPR01新規1地域診断Runは旧A05のPR01数値2,622行に遡及して使わない。NULLはゼロではない。科学的採否、Phase2正本現物直接照合、実組織認証、正式shadowは引き続きHOLD（G4 NO-GO）。既存SQLite、A05/A07/A08、GIS、Viewerを変更していない。

次の自律作業はA05の宣言済み27上流入力を、各既存の原本保存物とSHAで個別照合すること。作業は1工程ごとに研究責任者ゲートで停止。完全な監査CSV・コード・図版入りHTML/PDF・SHA/manifestは非公開保存へ分離する。
