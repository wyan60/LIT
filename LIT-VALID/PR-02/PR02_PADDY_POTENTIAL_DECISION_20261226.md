# PR-02 水田生産：原単位の用途・評価方針に関する研究責任者判断
2026-12-26｜研究判断（用途承認）｜係数・既存計算は非変更

## 研究責任者による採用方針
PR-02は市町村別の農業生産統計に基づく「水田生産潜在性」の代理評価とする。2026-12-26の提案「市町村別の農業生産統計に基づく、水田生産潜在性の代理評価。2015年の既存基準系列を維持し、2024年を年次感度分析に用いる。実際の生産実績を個々の水田に直接帰属させず、既存係数DBや評価結果も変更しない」に研究責任者が「はい」と回答し、用途方針を承認した。

## 既存資産の照合
- `LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv`: PR-02 / PR-PADDY、水田生産原単位、JPY/m2/year、paddy_area、市町村単位。既存 scientific_approval=not_established。
- `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02_DM01_result_catalog_v2.0/METRIC_CATALOG.csv`: PR02_Paddy2015=CURRENT_DIAGNOSTIC（2015 baseline）、PR02_Paddy2024=SENSITIVITY（2024 comparison）、いずれも NOT_APPROVED、異年次シナリオは非合算。
- A03 公開方法資料 `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A03_productivity_v0.1/TECHNICAL_REPORT_JA.md`: PR-01/02 は県・市町別既存候補。面積・用途・係数カバレッジを区別。

## 解釈・表示
- Viewer推奨名：「水田生産の潜在性（市町村別統計による代理評価）」。
- 面積当たりの地域代表生産額から水田の生産機能を推定する。各筆の実際の収量・売上・利益・持続可能な最大生産能力を直接証明しない。
- 市町村別統計の対象作物・分子・分母（水田面積と作付面積）・年次・価格水準・転作や休耕の条件は、解釈時に留保する。

## 採用と検証の分離
- APPROVED: 評価目的「水田生産潜在性」・市町村別統計による代理評価の使用方針。
- RETAIN: 2015年診断基準、2024年感度分析、異年次非合算。
- HOLD: 係数個別値の科学的精度・全筆の実測との一致、分母・年次差・地理的適用条件の独立妥当性確認、既存A05行単位系譜のVERIFIED化。
- NO CHANGE: 原単位DB、既存係数値、A03/A05、Viewer実装、計算Run。既存METRIC_CATALOGの`NOT_APPROVED`は、個別係数の科学的検証が未完であることを表し、本用途承認とは矛盾しない。

本記録は研究判断の追記であり、数値再計算・追加精度検証・図版入り技術報告の完成を意味しない。
