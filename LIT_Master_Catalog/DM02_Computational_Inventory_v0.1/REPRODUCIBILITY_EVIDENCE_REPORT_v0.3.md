# DM02-2 代表6工程 再現性証跡照合 v0.3
2026-12-22 | 既存証拠の回読。上流再計算なし。

## 要約
Phase1 GEE / Phase2 localの代表6工程について、ソースコード・過去の監査記録・保存成果・制約を結合した。最も強い証跡はENV-07e1（生成されたPython、ログ、summary、入出力SHA参照、比較表）。Phase2 Technical Report III v1.1にはENV-07e1〜07e4で**96,624比較行、1,792,075属性比較、差異0**を記載（歴史的記録。今回の実行ではない）。P2-07e6に10領域検証、P2-07f1に過去の利用者ブラウザPASS記録がある。GEEでの現行Asset一覧／Export完了、Mac上の現在の再実行、科学的精度受入は未検証。

## 再現性水準の読み方
R1 = 保存結果・証拠が確認可能、R2 = 保存コードと環境から再実行可能、R3 = 原資料から全系列を再現可能、R4 = 試行錯誤・採否まで追跡可能（LIT Cross-phase specification v0.7）。この報告の「historical R2 evidence」は**過去に独立再現の結果が保存されている**ことのみを表す。DM-T08に相当する本調査時点の再実行成功は主張しない。R3/R4総合認定なし。

## 代表工程別
### DM02-C01 GEE landscape classification
- Stage: P1-03e; implementation: LIT-P1-03e_Final_Asset_Audit_Export_v01.js
- Existing evidence: P1-03e_Final_Candidate_Audit_v01.json; run/trace: 2026-12-13 submitted console PASS
- Inputs: GEE candidate, C11 baseline, GIS corrected image
- Outputs: audit JSON; formal Export task created
- Historical level: R1 output audit recorded
- Directly read this pass: GitHub code + audit JSON read
- HOLD: GEE current Asset existence, Export completion, runtime dependencies
- Disposition: HOLD_LIVE

### DM02-C02 GEE composition and diversity
- Stage: P1-04d1; implementation: LIT-P1-04d1_Composition_Diversity_v01.js
- Existing evidence: P1-04e1_Integrated_Card_Audit_v02.json; P2 ENV-07e1; run/trace: P1 consolidated audit + P2 independent comparison
- Inputs: formal landscape raster, Z03, 85-profile tables
- Outputs: 990 composition + 99 diversity; matched P2
- Historical level: R1 output + historical cross-implementation comparison
- Directly read this pass: GEE code, P1 consolidated audit, P2 output summary/log
- HOLD: original GEE Run/task logs and current Assets, fresh run
- Disposition: REUSE_HISTORICAL

### DM02-C03 GEE adjacency and mixing
- Stage: P1-04d2; implementation: LIT-P1-04d2_Adjacency_Mixing_v01.js
- Existing evidence: P1-04e1_Integrated_Card_Audit_v02.json; P2 Technical Report III v1.1; run/trace: P1 consolidated audit + P2 ENV-07e2 reproduction
- Inputs: 10m landscape, Z03, composition/diversity
- Outputs: 333659 edges; 67889 fine different edges; 0 P2 comparison mismatch
- Historical level: R1 output + historical cross-implementation comparison
- Directly read this pass: GEE source, integrated audit, P2 comparison report
- HOLD: individual GEE logs/asset current status and fresh run
- Disposition: REUSE_HISTORICAL

### DM02-C04 Local composition and diversity reproduction
- Stage: P2-07e1; implementation: LIT_ENV-07e1_Composition_Diversity_Reproduction_v1.0.sh; generated composition_diversity.py
- Existing evidence: ENV-07e1/.../composition_diversity_summary.json; composition_diversity_log.txt; SHA256SUMS.txt; run/trace: ENV-07e1_20261218_080836_zzdfWf
- Inputs: Data Core SHA256 71964d2a…; Knowledge Core SHA256 6cb1ad47…; DuckDB 2.0.1
- Outputs: 1089 rows; 21285 field checks; 0 mismatches; 5.32907e-15 max delta
- Historical level: R2 historical replay evidence (not freshly repeated)
- Directly read this pass: GitHub saved generated code, summary, log; source SHA references
- HOLD: live Mac input DB, dependency environment replay; DM-T08
- Disposition: REUSE_HISTORICAL

### DM02-C05 Local arbitrary-region analysis
- Stage: P2-07e6; implementation: LIT_ENV-07e6_Arbitrary_Region_Analysis_v1.0.sh; generated arbitrary_region_engine.py
- Existing evidence: Technical Report IV; ENV-07e6 evidence ZIP SHA256 75ec9213…; run/trace: ENV-07e6_20261218_093918_qgRSS2
- Inputs: frozen Data/Knowledge Cores; geometry WKT; EPSG:32654; earlier e5a/e5b/e5c
- Outputs: 10 regions; validation comparisons PASS; 276594 geometry candidates
- Historical level: R1 archived result with reported run verification
- Directly read this pass: GitHub wrapper source and historical report
- HOLD: individual archive member replay, Mac executable environment, independent outside-ROI tests
- Disposition: REUSE_HISTORICAL

### DM02-C06 MapLibre full-grid Viewer build
- Stage: P2-07f1; implementation: LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh; generated JS/Python sources
- Existing evidence: Technical Report V; browser_acceptance.txt; rebuild_log.md; run/trace: ENV-07f1_20261218_103120_VNqeZd
- Inputs: Data/Knowledge cores, ENV-07e4/07e6, Node 26.15.0, npm 11.21.3
- Outputs: 173262 cells x 14 attributes; MapLibre viewer; user browser PASS on 2026-12-18
- Historical level: R1 artifact + recorded user browser acceptance
- Directly read this pass: GitHub generator source, historical build log and browser acceptance
- HOLD: current release runtime and fresh UI regression test; DM-T08
- Disposition: REUSE_HISTORICAL


## 特筆事項
- P1-03eの最初の監査JSONは「formal_export_task created / registration pending」と明記。後続Phase1 Asset Catalogは正式分類の登録・回読を記載。時点の異なる記録を両方保存し、現在GEE実体が確認できるまでは「Export未完了」と断定しない。
- P1-04e1の統合監査では、8入力資産の件数整合、1023カード、Mismatch=0、Exportタスク生成済み。ただしGEEの独立ライブ実行ではない。
- P2-07e1の実行ログは入力Data CoreとKnowledge CoreのSHA-256を明示し、再現対象のGEE原コードblobを記録。完全な環境再現には実DB原本・DuckDB spatial拡張・Pythonパッケージを要する。
- P2-07f1は利用者による2026-12-18ブラウザPASSが**記録されている**。Phase3 ES診断Viewerのブラウザ未確認と混同しない。
- P2 ShellはPythonやJSを埋め込み出力するため、コード管理単位はwrapper + generated member + config + dependency versionsのexecution bundleとする。
- P1とP2のShannon・Simpson／隣接演算は同一方法の別実装として識別。4近傍隣接と8近傍パッチは異なる方法。NULLと0、Z00越境とZ03内側の違いを契約に明示する。

## 保存・管理
詳細6行は[REPRODUCIBILITY_EVIDENCE_MATRIX_v0.3.csv](REPRODUCIBILITY_EVIDENCE_MATRIX_v0.3.csv)。研究方法候補IDは前版v0.2に記載。正式なScript/Run/Workflow/Computational Asset registerへの昇格は**既存IDの重複確認と実体取得後**とする。既存計算、台帳、資産に変更なし。

## 次の優先事項
1. P2-07e1の実体・環境をMac release/operationsで確認、ハッシュと実行manifestを抽出（既存アーカイブ優先）。
2. P1-03eと04系列の現在のGEE Asset存在・Code Editor実装との対応は許可された接続が使える時のみ照合。
3. P2-07e6と07f1は外部依存・実ブラウザ再受入が必要となった時にUPDATEし、凍結成果を上書きしない。
4. 複数実装に同一Method IDを付ける前に入力条件・近傍・欠測・出力許容差を確定。

## 出典
- [Phase1 03e audit JSON](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-03_Integration/data/LIT-P1-03e_Final_Candidate_Audit_v01.json)
- [Phase1 04e1 audit JSON](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-04_Profile/data/LIT-P1-04e1_Integrated_Card_Audit_v02.json)
- [Phase2 Technical Report III v1.1](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/evidence/20261218_ENV-07e1-07e4_Technical_Report_III_v1.1/report.md)
- [Phase2 Technical Report IV](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/evidence/20261218_ENV-07e5-07e6_Technical_Report_IV_v1.0/LIT_Phase2_Technical_Report_IV_v1.0.md)
- [Phase2 Viewer browser acceptance](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/evidence/20261218_ENV-07f1_Technical_Report_V_v1.0/browser_acceptance.txt)
- [Phase2 07e1 summary](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/evidence/20261218_ENV-07e1-07e4_Technical_Report_III_v1.1/evidence/ENV-07e1_20261218_080836_zzdfWf/composition_diversity_summary.json)
