# P6-04 LIT-ES Viewer実装基盤の確定 v0.3
2026-12-23｜ユーザー判断を反映した設計修正｜実装・実ブラウザ受入未実施

## 1. 決定
LIT-ES Viewerは**LIT 1の既存MapLibre Viewerの地図表示・地図操作・セル選択・Z03・Inspectorの機能をほぼ継承**する。LIT 1の既存Viewerそのものは保全する。**LIT-ESのベース地図は土地利用景観16区分**である。LIT 1のAE景観15区分をベース地図にしない。両Viewerは独立アプリとして配布可能。Data/Knowledge/Computation等は必要な部分だけ共通基盤を使う。

以前のv0.2二Viewer方針は維持。v0.1「単一共通Viewer」、およびES Viewer再利用監査v0.1で記した「A05 Canvas ViewerをViewer実装の出発点とする」提案を修正する。A05のCanvas UIを地図エンジンとして継承するのではなく、**評価表示・比較機能の参照実装**として再利用する。旧文書は履歴保存。

## 2. 継承・置換・追加
| 資産・機能 | 判定 | LIT-ESにおける使用 |
|---|---|---|
| Phase2 LIT 1 MapLibre viewer v1.1（note repo ENV-07f1） | REUSE | 画面基盤、拡大縮小・移動・凡例・レイヤー切替・クリック・選択輪郭・座標系・Inspectorの共通機能 |
| LIT 1 AE景観15区分 | KEEP_SEPARATE | LIT 1 Viewer専用の主たる分類、ESにそのまま転用しない |
| ES-M02-A02 土地利用景観16区分候補ラスタ | REUSE_DIAGNOSTIC | **ES Viewerベース地図**。GH50/GH75の候補・版・検証状態を明示。正式閾値未承認の場合は候補として表示 |
| ES-M02-A02 Z03・同質景観ポリゴン候補 | REUSE_DIAGNOSTIC | レイヤー・選択対象として段階的に追加。候補GH50/GH75の差は維持 |
| ES-M02-A05比較Viewer / payload / template | REUSE_COMPONENTS | 12指標27変種、Z03/同質ポリゴン評価単位、欠測・条件付き値、カード・比較・集計表示の参照元。Canvasレンダラ自体は新ES Viewerの基本地図にしない |
| ES-M02 A03/A04/A06/EV | REUSE_DIAGNOSTIC | 評価・機能面積・プロフィール・根拠の参照、科学承認HOLDを維持 |
| ES原単位DB / P6-02 Mission | CONNECT_LATER | 単位・適用条件・来歴・ScenarioOverrideのES専用機能 |
| P6-04 Selection Adapter v0.1 | REUSE_CONCEPT_UPDATE | 既存LIT 1用AE15契約のままES16に流用しない。ES専用classification_system_id/version/codeを出す薄いAdapterへ分離 |

## 3. 想定構造
```text
LIT 1 Viewer (既存・保全)                LIT-ES Viewer (独立追加)
 MapLibre / AE景観15区分                  MapLibre UI・操作機能を継承
 cellAt / selection / Z03                土地利用景観16区分を主ベース地図
 Inspector / map controls                Z03・ポリゴン・ES評価・原単位・シナリオ
          |                                         |
          +--------------共通API/Contracts----------+
                     Data / Knowledge / Computation
              各応用固有の分類DB・Method・UIは分離
```
共通Contextを使用可能にするが、両Viewerの同時描画・常時同期やAE15/ES16の無根拠なCrosswalkは必要ない。

## 4. 最小実装・受入順序
1. Phase2 MapLibreソースの既存地図機能を再利用する別アプリ作業コピーを作る（元Viewer無変更）。
2. ES-A02の16区分ラスタ・メタデータの既存正本所在を確認し、ベースレイヤーとして表示。空間格子・NoData・GH50/GH75・分類ラベルを照合。
3. LIT 1由来のクリック・セルInspectorをES16の属性とZ03へ接続。クリック位置とセル中心は別管理する。
4. A05由来の12指標・27変種・Z03/ポリゴン比較・欠測/保留表示をES Viewerの右側評価パネル等へ接続。
5. 次に原単位DB、適用条件、ScenarioOverride、Knowledge Core/説明を順次追加。未承認値や関係を自動的に正式化しない。

## 5. 初回受入
- ES16が基底レイヤー。AE15はESのデフォルト主地図ではない。
- 地図移動・拡大・凡例・クリック・Inspector・Z03が既存LIT 1と同等の操作性を保つ。
- 選択セルのES16分類値・Z03・版・クリック点・セル中心の整合を確認する。
- GH50/GH75の分類候補を科学的採用済みと誤表示しない。
- A05評価指標/欠測状態の読み出しが既存の実データと一致する。
- 既存LIT 1 Viewer、元ES診断ファイル、原単位DBとGIS原本を不変とする。

## 6. 既存参照
- note: LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh
- LIT_Master_Catalog/ASSET_REGISTER.csv、DATASET_REGISTER.csv、LOCATION_REGISTER.csv
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json
- LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/viewer_template.html
- specifications/LIT_Phase3_P6-04_Two_Viewer_Architecture_v0.2.md
- specifications/LIT_Phase3_P6-04_ES_Viewer_Reuse_Audit_v0.1.md（本決定により土台Viewerの推奨を更新）
