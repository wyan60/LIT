# LIT Knowledge Core Design_15 T2 — A05原本の独立読取検証
2026-12-27｜研究責任者「次へ」｜A05実体の検証PASS／Mac正本係数DB・行単位系譜HOLD

## 判定
- A05 Private Library保存の`ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip`を読取専用で再使用。16,727,397 bytes、SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`、ZIP CRC PASS。
- アーカイブ内`evaluation_PRIVATE.sqlite`実体 63,029,248 bytesを読取専用・immutableで開き、`PRAGMA quick_check = ok`・`foreign_key_check = 0`を確認。
- `metrics` **27変種**、`values_long` **392,877行**、`units` **14,551**、各系列14,551行、`series/unit_id/metric_key`自然キー一意。数値 **103,352**、NULL **289,525**、全392,877行`scientific_approval = NOT_APPROVED`。
- `values_long`のカラムに`value_id`、`rule_id`、`set_id`、`evaluation_run_id`は**存在しない**。Design_09工程系譜DOCUMENTED 27/27を継承、旧結果の各行に一意な原単位・Rule・実行Runを認証済みとして割り当てることは**禁止**。
- 2026-12-26 MacのDesign_04監査ログにはPhase2 Knowledge Core 6表/Phase3 coefficient DB 17表の読取検査記録が存在。ただし**今回の作業環境にはその正本SQLiteがない**。その現物SHA/PRAGMAは今回未実施。過去ログを新規直接検証とみなさない。
- G2-04 `NDVI = f(PC2, PC5, PC10)`はNDVIを目的変数とする中間モデル。EN-01炭素密度・EN-02年間純CO₂フローの直接的に採用済みの式とはしない。

## 状態
| 工程 | 検収 |
|---|---|
| T2a A05実体のSQLite技術整合・値欠測・状態 | PASS |
| T2b Mac正本Phase2・Phase3係数DBの現物同時監査 | HOLD（現物未アクセス） |
| T2c A05行単位Value/Rule/Set/Runの実行証明 | HOLD（元列不存在） |
| T2d 科学的精度、Formula正式昇格、Viewer結合 | HOLD |

## 保存・再現
非公開の27キー行監査CSV、実体SHAとSQL列名の監査manifest、Run判定は別Private ZIPに保存。外部公開用本文は内容を限定。元DB・A05/A07/A08原本・GIS・Viewerへ一切書き込んでいない。上流証拠はDesign_03/07/09/12/13/15 T1を参照。次工程は正式Mac係数DBのread-only現物アクセス方法と旧Runの実行証拠の有無を評価し、研究責任者ゲートで停止。