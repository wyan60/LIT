# Design_15 T1 — A07/A08追加9系列の独立アーカイブ・系譜監査
2026-12-27｜Issue #37｜REUSE・読取専用｜**原本完整性・工程来歴PASS／行単位実行・科学的承認HOLD**

## 原本検証
| 原本 | サイズ | SHA256 | ZIP CRC | 内部SHA |
|---|---:|---|---|---|
| ES-M02-A07_PRIVATE_PR0506_v0.1.zip | 2,841,957 bytes | 073e2267a0c8798ca921bc1a28bd6919dbdf9482941d1a521763746274754fb8 | PASS | 37/37 PASS |
| ES-M02-A08_PRIVATE_remaining_candidates_v0.1.zip | 7,282,445 bytes | 7cbc5f26895afd7b32a59861c7e23b0c3955c2ee5ba7738f3816a6941ba7043c | PASS | 47/47 PASS |

Private Libraryの元ZIP実体を取得し、元RUN_MANIFESTのSHA・内部SHA256SUMS・ZIP CRCを再検証した。A07の4市町×商工2種類の8候補は数値分子/土地分母による算術照合PASS。A08は6系列の集計保存が原本でPASSと記録。地理演算の新規独立再実行は行っていない。

## 9系列の監査
- A07: `PR05_Municipal2015`、`PR06_Municipal2015`：4市町の係数候補の計算一致。Phase3 DB正式value_idへの個別行連結はHOLD。
- A08: `EN03_Households2015`、`EN03_Spatial2023Factor`：2015年主世帯面積配分と2023年係数の時点差を保持。
- A08: `EN04_SupportedGFA`、`EN04_ElectricCO2_Q1`、`EN04_ElectricCO2_median`、`EN04_ElectricCO2_Q3`：原単位適用可能な延床面積と2015年度電力由来CO₂の条件付きシナリオ。全燃料CO₂とは別。
- A08: `PR03_NonfacilityResidual`：4市町ともNULL/HOLD。**K13-4の計算法と4市町露地面積分離は既存確定。未計算の分子を推測して埋めない。**

## 27+9系列の接続
A05の27変種はDesign_09の工程・単位・分母の検証を再利用。36系列の階層別対応はDesign_15 T0の `PHASE3_36_VARIANT_LINEAGE_GATE_v0.1.csv` を継承。A05行単位の value_id/rule_id/set_id/evaluation_run_id は未立証。A07/A08の9系列も新しい正規の評価Run IDが保証されたという意味ではない。

## G2-04の式とKnowledge Core
Design_03の7テーブルFormula/Variable Registryは提案であり、既存正式SQLiteを改変しない。G2-04 `NDVI = f(PC2, PC5, PC10)` はNDVIを目的変数とする中間検証モデルで、EN01炭素密度／EN02純年間CO₂フローの採用式ではない。Formulaの依存・適用・時点を区別し、NID係数への無断置換禁止。

## HOLD・停止条件
- 実Mac Phase3/Phase2正本SQLiteのバイト現物SHA、スキーマ、全value_id/rule_idの照合は未実施。
- A07/A08独立GIS計算再実行、個別結果行の署名済みRun証明、独立科学的妥当性検証は未実施。
- 既存A05・A07/A08・原単位DB・Viewer・GISを**変更していない**。実体のある非公開数値・詳細CSV・全member SHAはPrivate archiveに限定。
- **研究責任者の明示的検収まで次工程へ進まない。**

成果物：非公開 ZIP `LIT-KC-DESIGN-15-T1_v0.1_20261227_PRIVATE.zip`（2原本ZIPは含まず）、非公開内部CSV×3・Run manifest・技術報告PDF/HTML/MD。保管先の再取得検証が必要。
