# LIT Knowledge Core — K1/K2統合検収候補 v0.2

**2026年12月27日｜資産 LIT-KC-K1K2-CONSOLIDATION-002｜研究責任者検収用｜未承認**

## 1. 目的・到達点
旧K1/K2設計v0.1と、その後のK2単位・時空間・Formula・A04直接監査を既存原本のまま統合した。12指標・36系列・既存キー・歴史的HOLDを保持し、研究責任者が意味論と評価モデルを採否判断できる証拠・例外一覧を作成する。**正式Knowledge Core・原単位DB・A02/A03/A04/A05/A07/A08・Viewerは変更していない。K3/K4は未着手、shadowはNO-GO。**

## 2. ソースと監査方法
5つの既存成果ZIPを接続済みGoogle Driveから直接取得、SHA256を実バイトから計算、各ZIP CRC PASSを確認した。元のCSV（全36キー）を読み、キー・ソース群・指標IDの一致を検査。追加A04は元の独立監査結果（10系列×14,551行=145,510行PASS）を**再利用**し、旧GIS/SQLite行値の再計算は行っていない。K1 v0.1のPPP関連候補は将来Nexusへの参照として残し、現行ESの意味モデルから除外する。

## 3. 定量的結果
- 統合36系列（A05 27、A07/A08 9）、12指標、キー重複0。
- 原本から結果単位の表記確認35/36。**PR03_NonfacilityResidual**は最終結果が出力されておらずHOLD。
- A04の10系列を最新の上流コード・保存結果照合として登録。元のFormulaクロスウォークの「A04未照合」は監査時点の証拠レベルとして保持し、v0.2の最新根拠を別列に記録。
- A04 EN04_CO2は全14,551行NULLを維持。**NULL≠0**。
- 36系列の評価年は、保存ラベルだけで歴史的な個別Run対象年を認証できないためUNRESOLVED。
- 36系列 × Value/Rule/Runの**108欄はHOLD**。PR01旧数値2,622行はROW_TRACE_CANDIDATE、歴史的ROW_VERIFIED=0。新規PR01 34セルRunの行証拠技術PASSは旧Runへ割当てない。
- 今回新たに実行した18項目の構造・保護テストは**18/18 PASS**。テストは科学的妥当性や歴史的Runの真正性を測定しない。

## 4. K1意味構造
LandscapeClass・LandUse・SpatialUnit・Facility・Function・Observation・Indicator・Value・Rule・Formula・Parameter・ExecutionRun・Result・Evidence・Claim・Decisionなどを既存v0.1候補とクロスウォークした。新しいエッジや概念の正式採否は未承認。

**研究責任者既決のスコープ**：現行LIT-ESにPlace–Program–Peopleを組み込まない。一般的なPlace/People/Program候補は将来FEW Nexusへの参照として履歴保全する。景観区分≠土地利用≠施設≠機能であり、空間単位は現行ESでも必要。

## 5. K2 Model Matrix：O（観測）→C（原単位・式）→R（結果）
統合表 `K2_36_SERIES_INTEGRATED_MATRIX.csv` は既存指標・系列IDを主キーとして、単位、分母、集約、観測年、原単位参照年、土地利用年、景観年、評価年、観測空間・適用空間、上流Formula、証拠確度、旧行Value/Rule/Run状態を個別に管理する。競合した確定単位表記は0件だが、未認証の年・空間条件はHOLDのまま。

### EC/PR/EN代表3経路
- **EC01_mean**：O＝A02 area-weighted roadside-price proxy; time unresolved。C＝weighted mean of raw value; currency interpretation conditional。R＝raw 値/m² 仮定; Z03/GH50/GH75。根拠＝A02/A05 source code; K2 units matrix。判定＝SCIENTIFIC_HOLD; cannot certify as observed land price。
- **PR01_Forest2024**：O＝Kanagawa timber output and forest denominator; H27 forest area proxy。C＝ES-K12 Rule candidate and A02 Value 0.1059322033898305 JPY/m²/year。R＝A03 to A05 2622 stored numeric matches; source year candidate 2024。根拠＝A02/A03/A05 read-only SHA; Tier1 PR01 evidence。判定＝TRACE_CANDIDATE; historic ROW_VERIFIED=0; science HOLD。
- **EN01**：O＝H27 10m forest and paddy area; A02 candidate carbon coefficients。C＝A04 EN01 stock = forest_m2 × cf + paddy_m2 × cp。R＝t-C stock; 14,551 per original series, 4,312 numeric/10,239 NULL。根拠＝A04 source code; 14-band raster; A04→A05 14551/14551。判定＝Purpose-scoped calculation consistency PASS; external science validity separate HOLD。

## 6. A04環境性の増分更新
元の `K2_Formula_OCR_v0.1` の10系列の証拠レベルを上書きせず、別列 `current_formula_proof_level` と差分表にA04実コード及び保存結果照合を追記した。EN01はt-Cストック、EN02はt-CO₂/yearのフロー。EN04の一次エネルギーMJ/year、電力kWh/year、未算定全燃料CO₂を区別。A04→A05の**145,510/145,510比較PASSは既往監査結果の引用**であり、今回再実行した処理ではない。

## 7. 検証・未解決・研究責任者判断
- 構造18項目 PASS：36キー・12指標・27+9、単位35/36、A04十系列・14,551×10、NULL、108旧ID、年次36HOLD、PPP非導入、EC仮定、stock/flow、G2-04 NDVI中間変数の維持、非本番、ZIP CRC。
- **科学的採用は別ゲート**。G2-04の `NDVI ~ PC2 + PC5 + PC10` はNDVIを中間目的変数とする検証でありEN01炭素密度の最終式ではない。指標別に目的変数・説明変数・関数形・適用条件を設計する。
- **未解決**：PR03残差出力、旧36系列の歴史的Value/Rule/Run、36系列個別正式評価年、元原単位の独立科学精度、K1候補関係の正式採用、K3/K4開始可否。

## 8. 保存・復元・停止
成果：K1概念/関係審査CSV、K2統合36系列表、A04増分差分、5原本SHA、EC/PR/EN経路、10項目の未解決判断、18検査ログ、入力ソース/出力manifest、図版SVG、HTML、PDF、実行スクリプト。全入力はDriveの既存保存先から取得し、今回のパッケージは原本ZIP自体を含まない。検証用スクリプトの再実行では**新規統合物のみ**を更新する。研究責任者の統合設計・意味論ゲートで停止し、既存DB/Viewer/原単位値を変更しない。
