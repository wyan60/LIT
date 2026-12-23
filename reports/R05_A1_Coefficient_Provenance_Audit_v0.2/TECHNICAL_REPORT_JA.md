# R05-A1 v0.2｜Rule・Source・Runの既存証拠回収

2026-12-23｜**SOURCE_EVIDENCE_PARTIAL_PASS / A05_APPLIED_VALUE_ID_HOLD / DIRECTOR_GATE**

## ES-K19既存監査の再利用（本工程では再計算していない）
元の[ES-K19区切り報告](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md)を実読。baseline45の係数定義・登録規則リンク45/45、元DB内lineage 312/312、原典ファイル23/23 SHA（45係数に直接使う18/18）、規則16件使用/2件未使用を**既存Mac実査記録**として回収。算術一致41/45、不一致1（EN-03のRULE-EN-HOUSEHOLD-K14-V01）、未評価3（GH配分RULE-PR-GH-K15-FOOTPRINT-V01）。学術的承認や元原典再抽出ではない。

## A03実コードから明示的ID対応を新規照合
[ES-M02-A03 config](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/config.json)の**9シナリオ・15明示value_id**を、[登録値45台帳](../../LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv)と比較し、**15/15 IDが実在**することを本工程で直接検査した。対応はPR01 1、PR02(2015)4、PR02(2024)4、PR03 1、PR04 GH3、PR05 1、PR06 1。

**重要な区別**：A05の[統合config](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/config.json)ではPR03を訂正済みアーカイブで置き換えているため、A03の旧PR03 IDをA05最終使用値と断定しない。その他8シナリオもvariant key一致と元Runで実際に値が使われた証拠を区別する。A04のEN04はK18u候補Q1/median/Q3の用途・規模別条件でありbaseline採用ではない。EN03はK14旧Z03再利用。

## 検証状態
| 接続 | 状態 |
|---|---|
| baseline45→DB内Rule/Source/Observations | 既存K19 Mac監査を回収・引用PASS、算術未解決4件 |
| A03シナリオ→明示ID→baseline45 | **実データ新規15/15照合PASS** |
| A03→A05最終行の実使用value_id | **未立証/HOLD** |
| A04環境指標→候補個別ID/出典 | **未立証/HOLD** |
| 全27変種のlineage・科学的承認 | **HOLD** |

今回の成果は、[CSV監査表](https://github.com/wyan60/LIT/blob/main/reports/R05_A1_Coefficient_Provenance_Audit_v0.2/A03_EXPLICIT_VALUE_ID_AUDIT.csv)を含む`LIT-P3-R05-A1-001_v0.2_20261223_PUBLIC.zip`、7,784 bytes SHA-256 `d8bf0dcf09dac840057a012b98fd7d0ee1341785b83e0e4ea6f67996e912bedd`。Private Library `/LIT_R05_Private/`に保存・再取得、元バイト一致。元DB、A05値、正式Release不変。

**残るR05-A1の確認：PR03訂正、A04 K18u値選択、A05 27変種にどのRunで個別値を適用したか。R05-A2へは進まず研究責任者検収で停止。**
