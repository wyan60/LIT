# M04-A1 既存42相関の再現性監査 v1.0
2026-12-25｜**保存済み診断入力からの再現性 PASS／上流独立再生成・科学的採用 HOLD**

## 根拠
Private Libraryから既存M04-GEOAI-TRIAL v0.1 と M04-DIAG v0.1 の実ZIPを直接取得。両原本についてZIP CRC・内部Manifest全数SHA照合PASS。元データ・Viewer・原単位を改変しない。

## 結果
既存試作に含まれる7景観特徴×6 ES系列の42組について、保存済み散布X/YからSciPyのSpearman順位相関を**独立に再計算**。報告された小数第4位と**42/42組一致**。散布値の出所について、AE特徴CSVとES診断JSONに対して延べ**1,022観測点のX・Yがすべて一致**。Z03 32件中有効31件、ペア別n=16–31。NULLは0へ置換しない。

## 技術的限界
今回の再現性は**既存AE特徴CSV＋既存ES診断JSON → 散布データ → 相関**まで。原GISからのAE構造統計の独立再生成、およびA05計算からのES診断値独立再生成は行っていない。オリジナル42相関計算の当時のScript/Runログ完全系譜も別途HOLD。共通サンプル相関の独立検査、多重比較・自己相関・景観面積による交絡分析、科学的解釈は後続工程。

## 資産とゲート
新規計算スクリプト、42組検算CSV、検証JSON、図版入りMD/HTML、SHA manifestをPrivate ZIPとして保全。成果 `LIT-ES-M04-A1-001_v1.0_20261225_PRIVATE.zip`、7,938 bytes、SHA256 `28ba52f53ea141ed0f2da1249d649b9e5733b105aa9b59bf62b647b44e7a2249`。Private Library `/LIT_R07_Private/M04_Agent/`、保存先再取得照合済み。Private地域別散布点と評価値は公開GitHubに置かない。

**A1研究責任者検収ゲートで停止。A2未実施。科学的承認・G3/G4/G5 HOLD。**

![A1再現性の検証範囲](A1_LINEAGE.svg)
