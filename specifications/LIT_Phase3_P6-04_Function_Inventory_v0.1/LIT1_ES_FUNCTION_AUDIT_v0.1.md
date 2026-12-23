# P6-04 LIT 1徹底棚卸し・LIT-ES機能比較 v0.1
2026-12-23｜GitHub保存コード・正式受入・技術報告・ES専門台帳に基づく選択的監査

## 1. 結論
**LIT 1は既存MapLibreと基本操作を保全する。LIT-ESは同じ地図機能を独立アプリに継承し、土地利用景観16区分を基底地図とする。A05 Canvas Viewerを地図エンジンとして使わず、その12指標・比較・状態表示を回収する。**
二つのViewerは別アプリであり、AE景観15区分とES土地利用景観16区分を同一の分類辞書・コードとして扱わない。必要なData/Knowledge/Computation/出典/Toolのみ共通化。

## 2. 調査範囲と証拠の強さ
1. **コード直接確認**：Phase2 ENV-07f1 MapLibre v1.1生成スクリプト（GitHub note）、LIT-ES A05 `viewer_template.html`、ビルドコード。
2. **実機受入の保存証跡**：ENV-07f1ブラウザ7項目PASS、108座標試験、技術報告V。Phase2 v1.0 Local Research Editionの藤沢・同一Mac・loopback限定正式承認、630ファイル、Report VIII 2535 hash照合。
3. **検証済み演算記録**：Reports II〜IV（Data Core、Knowledge Core、景観構成/隣接/パッチ/カルテ、中心帰属と面積按分、11規則、10任意領域の数値検証）。
4. **LIT-ES既存資産**：ES-M02-A02/A05/A06 RUN_MANIFEST、A05 HTMLテンプレート、Master Catalog ASSET/DATASET/LOCATION_REGISTER。
5. **未回読のローカル資産**：Phase2最終Release内部の正式API契約・07f2/07f3統合UIの実体、Private Library内A05完成HTML、A02 GIS実ファイル。存在と過去受入は記録されるが、この監査で新たにバイト検証したわけではない。

**設計仕様v0.5のA1/A2/A3、API例、AI、3D、他サイト等の将来機能は、実装と混同しない。** 再利用の確定はソース/データの実体回収および必要なLIT-ES試験を経る。

## 3. 判定語の定義
- **REUSE / REUSE_COMPONENT / REUSE_POLICY**：証拠のある実装・表示部品・運用方式を同じ責務で使う。ESデータへの接続検証は別。
- **REUSE_METHOD**：再現済みアルゴリズムを使えるが、ES16に対応する新しい演算結果を無検証で流用しない。
- **RECOVER / RECOVER_UPDATE / RECOVER_TEST**：保存先と来歴のあるコード・結果・UIを実体回収し、内容/依存/入力の一致を検証してから利用。
- **UPDATE / UPDATE_OPTIONAL / REUSE_EXTEND**：既存実装をコピーしてES固有の分類・項目・スキーマ等だけ変更、元版不変。
- **NEW / NEW_LATER / NEW_OPTIONAL**：既存に対応する実装が確認できないか、新しい専門機能。優先順位を分ける。
- **HOLD / RECOVER_HOLD / KEEP_LIT1**：科学的承認・権限・公開・意味の不一致等により適用保留、またはLIT1固有でESに持ち込まない。

## 4. 全53機能の比較表
### 地図UI
| ID | 機能 | LIT 1のエビデンス・実装状態 | LIT-ES判断 | 具体的な作業 |
|---|---|---|---|---|
| F01 | MapLibre表示・ズーム・移動 | 07f1実装・利用者ブラウザ受入 | **REUSE** | MapLibre設定/レイヤーをES16へ置換 |
| F02 | 全域復帰・Fit bounds | 07f1ブラウザPASS | **REUSE** | ES16の有効領域boundsを設定 |
| F03 | 大中細分類ラスタ切替 | AE 5/10/15ブラウザPASS | **UPDATE** | ES16用の型別分類表示へ置換、AE階層と混同しない |
| F04 | 分類凡例・色定義 | 07f1ソースとブラウザPASS | **UPDATE** | ES16辞書/パレット取得・未承認シナリオを明示 |
| F05 | ラスタ透明度スライダー | 07f1ブラウザPASS | **REUSE** | 既存UI継承 |
| F06 | Z03区域境界表示・切替 | 07f1ブラウザPASS | **REUSE** | Z03版と帰属の相違注記を継承 |
| F07 | ベースマップ/一般地図タイル | 07f1は背景地図なし | **NEW_OPTIONAL** | 必要性とライセンスを別判断、初期必須ではない |
| F08 | 座標表示・マウス移動 | 07f1ブラウザPASS | **REUSE** | 既存mousemoveと表示を継承 |
| F09 | セルクリックと10m grid row/col | 07f1ブラウザPASS・座標108試験 | **REUSE** | ES16属性バイナリに接続 |
| F10 | 選択セル境界ハイライト | 07f1ブラウザPASS | **REUSE** | 既存cellPolygonを用いる |
| F11 | 選択Inspector属性表示 | 07f1ブラウザPASS | **UPDATE** | ES16の型ID/用途/施設/GHシナリオを表示 |
| F12 | クリック座標と格子中心の分離 | 07f1本体は未分離、P6-04隔離JS試験 | **UPDATE** | ES用Context Adapterに追加し実クリック受入 |
| F13 | 画面レスポンシブ/スマホ | 07f1 CSSにmedia指定・端末試験未確認 | **RECOVER** | 実端末/ブラウザ受入の再検証 |
| F14 | Z03内セル属性と分類履歴の閲覧 | 07f1の14属性とInspector | **UPDATE** | ES分類履歴・GH50/75を別情報とする |
| F15 | サイト追加・他自治体向け配布 | Phase2 formal scope藤沢のみ | **HOLD** | 他地域実証・データ契約の検証後 |
| F16 | 地図ラスタ3層・i32属性・GeoJSON生成 | 07f1 generator実行成功・hash監査 | **UPDATE** | ES16データ用のエクスポータを版分離で作成 |
| F17 | 既存固定地域カルテのViewer連動 | 07f2 ReportVI ZIP登録、現在ソース未回読 | **RECOVER** | 既存release内のUIを回収・起動・機能照合 |
| F18 | 任意領域分析のViewer操作 | 07f3 ReportVII ZIP登録、現在ソース未回読 | **RECOVER** | 選択UI/実API契約をreleaseから回収し試験 |

### 空間分析
| ID | 機能 | LIT 1のエビデンス・実装状態 | LIT-ES判断 | 具体的な作業 |
|---|---|---|---|---|
| F19 | 10m共通格子・分類/有効マスク | 167245セル、固定原点、Data Core監査PASS | **REUSE** | ES16独立マスク・属性・分類版の整合を追加確認 |
| F20 | GeoFM Raw64ベクトル参照 | 64次元データ移行・限定100セル照合 | **KEEP_LIT1** | ES16ベース地図の必須入力にしない |
| F21 | GIS85指標の属性・NULL管理 | 85指標・92 band、照合114920件PASS | **REUSE_SELECTIVE** | ES指標12件とは別。関連するGIS指標のみ参照 |
| F22 | 景観構成比・分類面積 | 07e1再現PASS | **UPDATE** | 土地利用景観16分類定義に再適用するなら別Run |
| F23 | 多様性 Richness/Shannon/Pielou/Simpson | 07e1再現PASS | **UPDATE_OPTIONAL** | 分類数16で定義/分母/正規化を変更、過去値を流用しない |
| F24 | 4近傍隣接・混在度 | 07e2再現PASS | **UPDATE_OPTIONAL** | ES16格子で再実行・適用可否を独立確認 |
| F25 | 8近傍パッチ・連結性 | 07e3再現PASS | **UPDATE** | ES16型/同質ポリゴンとの定義差を維持 |
| F26 | 地域景観カルテ・85指標プロファイル | 07e4再現PASS、86,955長形式行 | **RECOVER_UPDATE** | UIと計算/SQL参照を回収、ESプロフィールに接続 |
| F27 | 中心点帰属・面積按分crosswalk | 07e5a候補322904ペア、不一致0 | **REUSE_METHOD** | 既存幾何演算を同等条件で利用、ES16で追加照合 |
| F28 | 建物/農地筆とセル重なり | 07e5b建物18071・農地6138、候補245409照合 | **REUSE_METHOD** | ES対象面積/分母別に過剰重複・年次を制御 |
| F29 | 11空間演算規則R01-R11 | 07e5c SQLite規則・正常/拒否試験PASS | **REUSE_METHOD** | ES16分類、機能量/単位の適用ゲート付き |
| F30 | 任意領域10ケース演算 | 07e6 310構成/26350profile/30構造/20地物集計PASS | **RECOVER** | API/実行コードと処理時間を確認しES用に流用 |
| F31 | Z01とZ03の独立所属・差分 | Z01/Z03差1,611（有効1,553）保持 | **REUSE** | 境界差を補正せず整合を保持 |
| F32 | ES専用16型分類/施設農業GH50/75 | LIT-ES A02で候補GIS保存、科学承認未了 | **RECOVER** | ES16地図ラスタの基盤、候補状態付き |
| F33 | 同質景観ポリゴン | ES A02 7255/7264候補、地物受入 | **RECOVER** | ES独自の型内分析・GIS選択 |

### ES評価
| ID | 機能 | LIT 1のエビデンス・実装状態 | LIT-ES判断 | 具体的な作業 |
|---|---|---|---|---|
| F34 | 経済性の価格代理・原単位 | ES A01/A02診断、承認保留 | **RECOVER_HOLD** | 地価代理と正式価格を区別、再評価条件付き |
| F35 | 生産性評価・用途分母 | ES A03、PR03訂正版あり | **RECOVER** | 計算式/参照Runを利用、ESパネル追加 |
| F36 | 環境性評価・欠測/部分評価 | ES A04、K14再利用、EN03/EN04制限あり | **RECOVER_HOLD** | 欠測と未承認を保持して表示 |
| F37 | 12指標・27変種/評価単位別表示 | A05 Canvasテンプレ実コード、105技術チェック | **RECOVER** | 地図エンジンではなく指標/評価UIを移植 |
| F38 | Z03/GH50/GH75/クリック単位選択 | A05 Canvas実装、実ブラウザ未受入 | **RECOVER_TEST** | MapLibre上でES16/GH候補のID結合検証 |
| F39 | 評価値の欠測・HOLDステータス | A05テンプレ判定状態確認 | **REUSE_COMPONENT** | 状態と理由をそのまま表示、ゼロ補完禁止 |
| F40 | ESプロフィール/景観型・ストックフロー | A06 1728行/204チェック、科学承認未了 | **RECOVER** | 比較パネル/プロファイルへ接続 |
| F41 | 原単位の表示・出典/適用条件 | ES係数台帳/P6-02 Mission・EN03実Mac診断PASS | **UPDATE** | ES専用Inspector・警告、read-onlyから |
| F42 | 原単位変更ScenarioOverrideと即時再計算 | P6-02設計、現在Viewer未実装 | **NEW** | パラメータ入力・適用範囲・Run・差分の契約後 |
| F43 | 複数シナリオ比較・感度 | A02 GH50/75、A03 PR複数案等診断あり | **RECOVER_UPDATE** | 既存試算を選択比較、未承認を保持 |

### データ／知識
| ID | 機能 | LIT 1のエビデンス・実装状態 | LIT-ES判断 | 具体的な作業 |
|---|---|---|---|---|
| F44 | DuckDB/Parquet/GeoParquet Data Core | 26資産/移行・read-only監査PASS | **REUSE** | 機能別テーブル・権限を維持 |
| F45 | SQLite Knowledge Core分類/85指標/原典 | Mac実DB照会PASS、1,275候補は未検証 | **REUSE_EXTEND** | LIT1 AE辞書は維持、ES16辞書は独立 |
| F46 | Knowledge graphの部分可視化 | DM02設計、実ブラウザ未実装 | **NEW_LATER** | 必要時にESにも共通UI契約を採用 |
| F47 | AI対話・原典参照・解釈 | Pilot B/C/K1実DB診断PASS、AI呼出しなし | **NEW_LATER** | 説明/質問のUIを両Viewer別に実装可能 |

### 運用・横断基盤
| ID | 機能 | LIT 1のエビデンス・実装状態 | LIT-ES判断 | 具体的な作業 |
|---|---|---|---|---|
| F48 | ローカルAPI/loopback運用 | Phase2 v1.0正式受入、API結果2件再起動前後確認 | **RECOVER** | 実release API契約・ルートを回収して確認 |
| F49 | Release/Restoration/manifest SHA管理 | 630files、別ホスト/外部運用未受入 | **REUSE_POLICY** | ES別release・manifest/rollback設計 |
| F50 | 5連動表現・ResearchContext | DM02上位設計のみ | **NEW_LATER** | 別Viewer、必要な表現を任意実装 |
| F51 | Data/Knowledge/Computation/Tool Layer共有 | P6-01〜04横断設計と一部Mac接続PASS | **UPDATE** | 最小Read-only契約から統合 |
| F52 | ES分類の客観精度・係数科学承認 | A02/A05科学承認未了 | **HOLD** | 診断表示と承認済成果を分離 |
| F53 | 公開配備・他ホスト・認証・共同編集 | Phase2範囲外 | **HOLD** | 権限・許諾・独立受入後 |

## 5. 成果物と具体的な接続元

### Phase2実装からの継承
- 07f1 v1.1 `LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`：`src/grid.js`（Proj4、`cellAt`、`cellPolygon`）、`src/main.js`（MapLibre、3レベル凡例/切替、Z03、opacity/fit、クリックとInspector）、`export_map_data.py`（DuckDB/SQLite→3 PNG、i32、GeoJSON、metadata）、CSS（responsive規則あり、端末受入別）。
- Report V：10m/431×402/167245有効セル、14属性、108地点・1456属性照合、ブラウザ7項目受入。MapLibre 6.22.0、Proj4 2.15.0、Vite 8.4.4が当時のロック版。機能の原ソース上書き禁止。
- Reports II〜IV：85指標、DuckDB/SQLite、30クラス辞書、1,275未検証関係、景観構成/多様性・混在/パッチ/カードの再現、地域・任意領域演算。**演算機能がViewerへ組込み済みとは限らない**。
- 07f2固定地域カルテUI／07f3任意領域UIはZIPや正式Releaseに保存された記録があるが、ここでは詳細の直接ソース確認をしていない。これらは**RECOVER**とし、むやみに新作しない。
- Phase2最終Local Research Editionは同一ホスト・ローカル運用のみ正式受入。実装範囲は設計書の全T01–T20や全AI/3D機能ではない。

### ESからの回収
- A02：16土地利用景観候補ラスタ（GH50/GH75）、同質景観候補ポリゴン、Z03×16・機能面積。候補のステータスを保持、分類の正式閾値は自動採用しない。
- A03/A04：生産性・環境性の計算、PR03訂正版など。元Runを参照し、当面再計算しない。
- A05：12指標27変種392877行、105機械チェック、Canvas UIの系列・指標選択、カード、数値/欠測・保留、クリック選択。実ブラウザ描画受入はまだない。
- A06/EV：地域・景観プロフィール、ストックフロー等。必要な後続パネルの候補。
- ES係数台帳：値・分母・地域・年次・適用条件をMissionで参照。P6-03 EN03実Mac試験は診断Context接続の成功であり、正式科学採用ではない。

## 6. 推奨のモジュール境界
```text
LIT 1 Viewer (既存・不変)        LIT-ES Viewer (別アプリ)
 MapLibre / AE景観15              MapLibreと操作系を継承
 既存セル・Z03・Inspector          ベース地図：土地利用景観16
          │                                  ├─ ES専用セルInspector
          └── MapLibre部品/契約 ────────────┤
                              A05評価UI部品 ┤─ 12指標・評価比較
                              ES A02データ ─┤─ GH50/GH75候補
                             ES A03/A04等 ──┤─ 既存Runと値
                                             └─ 係数・Scenario (新規)
                 共有 Data/Knowledge/Computation/Catalog
```

## 7. 初回の実装順（重複開発防止）
1. **RECOVER-01（最優先）**：Phase2正式Releaseの実Viewer構成、07f2/07f3/正式API契約を所在確認し、既存の全機能を実体で再点検。必要な部分だけ別作業コピーへ抽出。対象に対応する既存RUN/SCRIPT_REGISTERの記録が不足する場合は親アーカイブのハッシュ台帳で補う。
2. **RECOVER-02**：A02のGH50/GH75候補ラスタ・分類辞書・Z03・同質ポリゴンとA05完成Viewer payloadを、既存Private Libraryの登録所在から読み取り専用で確かめる。新規値計算なし。
3. **BUILD-01**：LIT 1のMapLibre操作系の別版にES16表示データ（既存A02、別エクスポート）をつなぎ、拡大/移動/凡例/クリック/Z03/Inspectorを実ブラウザで比較。旧Viewerは変更しない。
4. **BUILD-02**：A05から指標選択・評価状態・カード・集計・シナリオ候補を取り出し、ES16地図選択とリンク。位置ID/型ID/区域IDを混同しない。
5. **BUILD-03**：P6-02係数Mission・出典/適用条件を読み取り専用表示。原単位編集・即時計算は基準シナリオ保全とRun連携が整ってから別工程。
6. **HOLD**：未承認GH閾値、地価単位、EN03 125m新派生、独立科学精度、他ホスト配備・公開権限、AE15→ES16自動分類換算。

## 8. 未確認事項・確認範囲の厳密化
- `Phase2 release`内部の実行JS/HTTP API、07f2・07f3の完成版UI、A05 Private HTML / A02 private rasterは**この工程で直接バイト取得・再実行していない**。台帳所在・以前の受入に基づく要RECOVER。
- 07f1は実Viewer、07e1〜e6は実演算、DM02 AI/Knowledge Graphは設計/限定pilot。これらを一律に「LIT1 Viewer実装済み」とはしない。
- ES16の地図ベースとなるGH50/GH75のどちらかを勝手に正式固定しない。用途別科学的判断・検証が必要。
- 現時点ではES Viewer実装コードとGIS成果の新規生成は行っていない。分類・係数・正本DBは不変。
- 分類15/16は**別アプリの独立体系**。両Viewer同期もCrosswalkも必須ではない。

## 9. 主な根拠（GitHub実ファイル）
1. `wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`（MapLibre実装、生成JS）
2. 同`/evidence/20261218_ENV-07f1_Technical_Report_V_v1.0/browser_acceptance.txt`、`index.html`
3. 同`/evidence/20261218_ENV-07b-07d_Technical_Report_II_v1.0/LIT_Phase2_Technical_Report_II_v1.0.md`
4. 同`/evidence/20261218_ENV-07e1-07e4_Technical_Report_III_v1.1/report.md`
5. 同`/evidence/20261218_ENV-07e5-07e6_Technical_Report_IV_v1.0/LIT_Phase2_Technical_Report_IV_v1.0.md`
6. 同`/03_design_records/20261219_ENV-07f4g_formal_acceptance.md`、`20261219_Phase2_Closure.md`
7. `wyan60/LIT/LIT_Master_Catalog/ASSET_REGISTER.csv`、`DATASET_REGISTER.csv`、`LOCATION_REGISTER.csv`
8. `wyan60/LIT/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json`
9. 同`ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json` と `viewer_template.html`
10. 同`ES-M02-A06_stock_flow_profiles_v0.1/RUN_MANIFEST.json`
11. `specifications/LIT_Phase3_P6-04_ES_MapLibre_Inheritance_v0.3.md` と分類体系独立決定v1.0。

## 10. 本監査の状態
**DOCUMENTED_INVENTORY_PASS / PRIVATE_RELEASE_IMPLEMENTATION_PENDING_REVIEW**。
このレジストリは初期の全機能比較台帳であり、53機能を対象。利用者への実機受入をもって全面完了とするものではない。詳細CSV `FUNCTION_COMPARISON_REGISTER_v0.1.csv`が一行ごとの追跡正本。


## 追補（2026-12-23）F54レポート機能
本報告作成後、ユーザーの現行Viewer確認とGEE実コード調査によりZ03小地域レポート・CSV出力、独立PDF印刷HTMLの存在が判明。機能比較CSVは53件から**54件**へ増補した。本文中の「53機能」は初版棚卸し時点の数である。詳細は[機能F54追補](REPORT_FEATURE_F54_ADDENDUM_v0.1.md)を参照。最終Phase2 Releaseでの欠落確定は未確認、RECOVER扱い。

## 追補（2026-12-23）F55 PDFの保留を独立管理
研究責任者の確認：GEE版ではPDFを生成できず延期した。比較台帳は**55機能**へ改訂。F54はZ03レポート生成とCSV（RECOVER）、F55はPDF出力（NEW_HOLD）。独立印刷HTML v04は参考資産であり、PDF実装済みの根拠ではない。詳細：REPORT_FEATURE_F54_ADDENDUM_v0.1.md。
