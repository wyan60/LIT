# LIT Knowledge Core Design_15 T3 — 実行レシート・証拠契約検証

2026-12-27｜研究責任者ゲートで停止｜既存原本の改変なし

## 結論
- **独立合成契約試験：17/17 PASS。** Design_09の`evaluation_run / evaluation_result / lineage_evidence / result_dependency`構造に対し、使い捨てSQLiteで唯一性・孤児拒否・評価Run名前空間・証拠種別・外部キー・quick_checkを検査。
- **A05原本の技術整合はT2でPASS**（27変種、392,877行、数値103,352、NULL289,525、全行科学的未承認）。
- **Mac Phase2/Phase3係数DB正本の今回の現物検証はHOLD**。過去Mac監査ログではPhase2 6表/Phase3 17表の確認記録があるが、原本バイトは今回取得していない。
- **A05のValue/Rule/Set/Runの行単位認証HOLD**。既存A05評価行にこれらの列は存在せず推測連結しない。
- **G2-04のNDVI–AE-PCA式はNDVIを目的変数とする中間式**。炭素フローEN02を直接評価する正式式として採用しない。

## 検収階層
| 層 | 検証対象 | 現状 |
|---|---|---|
| L0 | 正本所在 | Master Catalogで記録済み |
| L1 | 原本バイト・SQLite | A05 T2 PASS / Mac係数DB T3未アクセス |
| L2 | 値・RuleのID存在 | Design_07：547件IDENTITY_ONLY |
| L3 | 意味・対象年・単位・適用景観 | 実原単位未検査 |
| L4 | 認証計算Run・レシート | Design_12の実ID＋合成係数だけ |
| L5 | 実データ再演算 | HOLD |
| L6 | 科学的精度と研究責任者採用 | 別ゲート |

## 重要な検出点
Design_09候補SQLは`verification_status='ROW_VERIFIED'`という文字列を許すが、**真のRun証拠の照合をSQLだけでは強制しない**。今回追加した`eligible_row_claim`は使い捨て検査内の**提案判定関数**であり、既存DBの本番制約ではない。真正性には原本SHA、登録係数の実値・規則・適用条件、実行エンジン認証、結果再演算、承認権限の全てが必要。

2026-12-20に監査されたPhase3原単位DBのSHAは`a0dc5119…`、2026-12-26にMacから報告されたSHAは`a9c5c3e2…`であり、**異なるSnapshot**を混同しない。新規直接照合前に変更系譜を確認。

## T4への提案（未実行）
研究責任者のゲート後に**1指標の新規診断Run**で、原本係数DBのread-only SHA/PRAGMA→Value・Rule・適用条件→Run ID事前割当→認証済み入力/式/係数/結果の同時保存→独立再演算→証拠判定を試行する。旧A05と原単位DBは無変更。HOLD/NULLを0へ置換しない。Scientific ADOPTEDやViewer組込みは別ゲート。

## 保存
Google Drive既存`GeoAI Platform/C_series/LIT開発`配下に完全版図表入りHTML・PDF、テストコード、17テストのCSV/JSON、SHAマニフェスト・成果ZIPを別版保存予定。GitHub公開版の論点と状態は本MDを正として回読。**実SQLite、実A05行計算、認証Run、科学的採用は実施していない。**
