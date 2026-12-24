# LIT Phase3-6 次期開発工程表 v1.0
2026-12-23｜研究開発実行計画・提案版｜未承認課題を正式採用に昇格させない

## 0. 基本方針（確定事項と計画案を区別）
**確定方針**：LIT 1 Viewer（AE景観15区分、Phase2正式受入版）を保全。LIT-ES Viewerを独立アプリとして追加し、LIT 1 MapLibreの地図操作・セル選択・Z03・Inspectorを最大限継承。ただしベース地図は**土地利用景観16区分**（A02のGH50/75は候補状態）。A05 Canvasは地図の基本実装ではなく評価表示UIの再利用源。共通バックエンドは必要な部分のみ共享する。両Viewerの常時同期や15→16自動変換は不要。

**今回の提案**：実装開始前にReleaseとPrivate Libraryの残る実体を回収してから、最小のMapLibre ES Viewerを作り、計算・原単位・報告・知識/AIをゲート別に接続する。工程番号は依存関係を表し、**開始日・工期・完了日を保証しない**。科学的承認と技術試験は別ゲートとする。

## 1. 作業区分
- **LIT 1保全・機能回復**：既存正式Releaseを上書きせず、P1 GEE v13のZ03レポート生成/CSVの継承差分を調査して回復。PDFは独立F55 NEW_HOLD（GEE期に実現せず延期した）。
- **LIT-ES専用Viewer**：A02 ES16候補地図→MapLibre UI→A05既存評価12指標27変種→原単位/適用条件→ScenarioOverride→分析/レポート。
- **共通Core・知識・AI**：既存のData/Knowledge/Computation/Catalog/Tool/Runを選択的に共有。係数DBの意味・根拠・適用を区別し、5表現は各Viewerで必要なものだけ実装。
- **HOLD**：GH50/GH75正式判定、地価代理原単位の科学採用、125m国勢メッシュ新派生/EN03置換、分類精度、他ホスト/公開版の受入。

## 2. 工程・成果・受入ゲート
| 工程 | 優先 | 系統 | 主な実施内容 | 合格・判断のゲート | 先行工程 |
|---|---|---|---|---|---|
| R00 | P0 | 共通 | 正式Release・55機能再照合 | 元資産を読取専用照合し未回収をHOLD表示 | — |
| R01 | P0 | ES | 土地利用景観16区分地図入力の固定 | 10m座標/NoData/面積/分類版/候補区分の再照合、GH閾値未承認を明示 | R00 |
| R02 | P1 | ES | 独立MapLibre Viewer基盤 | 実ブラウザでクリック/座標/領域/分類とLIT1操作の回帰を受入、LIT1本体SHA不変 | R01 |
| R03 | P1 | ES | A05評価の地図連動 | 既存評価値・ID・分母・NULL・ステータスがA05と完全一致、81組合せ回帰 | R02 |
| R04 | P1 | LIT1 | GEE Z03レポート・CSV継承差分の回復 | Z03/5-10-15/85指標・構成/欠測/CSV行を照合、元LIT1保全 | R00 |
| R05 | P2 | 共通+ES | 原単位Mission・評価来歴の読取表示 | 原単位の警告と根拠・Runが逆引きできる。承認なし自動適用・DB書込なし | R03 |
| R06 | P2 | ES | シナリオ・係数変更と計算 | scenario独立保存・次元/空間/年次gate・再計算結果・SHA/run manifest・原本不変 | R05 |
| R07 | P2 | ES | 空間分析とプロフィールの段階接続 | 適用可能なMethodのみ再利用、幾何・面積保存、欠測をゼロ化しない | R03 |
| R08 | P3 | LIT1+ES | レポート生成・正式PDF出力を分離整備 | HTML/CSV先行合格。PDFは独立ブラウザ/印刷検証後のみPASS、未達ならHOLD | R04 R05 |
| R09 | P3 | 共通 | Knowledge Graph・AI対話の段階統合 | ユーザー選択Contextと根拠リンク一致、AI未承認推論が公式値へ昇格しない | R05 |
| R10 | P3 | 共通 | 独立Viewer・数値・資料の総合受入 | 実ブラウザ/数値回帰/異常入力/再起動/成果SHA/リンク・図版・権限を確認、未実装拡張は別記 | R02 R03 R05 R06 R07 R08 R09 |
| R11 | LATER | 共通 | 他地域・外部公開・長期運用 | 科学/権限/移植性・復旧試験等の独立受入が必要 | R10 |

## 3. 開発順序の実務判断
**最短の技術実証経路**は R00 → R01 → R02 → R03。これで「ES16地図を操作し、選択した場所の既存12指標評価を表示」できる。ここまでを**M1：LIT-ES Viewerの初期実動作受入**とする。科学的に未承認な結果は診断候補として扱う。

**LIT 1保全系**は R00 → R04 で並行可能。Z03レポート・CSVが既に最終Releaseに存在すれば再実装せず、動作確認だけで閉じる。存在しなければGEEコードから最小移植。PDFはR08の独立オプションとして扱い、LIT 1/ESの主機能完成を阻害しない。

**第二マイルストーン M2**：R05（係数Missionの根拠付き読取）とR07（既存集計・地域比較の再利用）。既存値の来歴、欠測、係数適用条件をViewerから逆引きできる。

**第三マイルストーン M3**：R06のScenarioOverrideと基準比較。原単位の変更は正式DB更新ではなくシナリオ別入力。単位・時点・地域・活動量・分母・収支に妥当性gateを設ける。結果Runのfingerprint、入力/コード/版を保存する。初期にすべての係数をブラウザ内再計算することは求めない。

**第四マイルストーン M4**：R08/R09のレポート・知識/AI。HTML・CSVの検証とPDFの成否を切り分ける。知識グラフ・AI対話の導入は研究上重要だが、まずR02/R03の地図と実評価の正確な接続が優先。数値演算をAIに任せない。

**最終ゲート M5**：R10。同一Mac/藤沢のLocal Research Edition候補として、実ブラウザ・再現性・保存/復元/来歴・回帰・権限を確認する。形式的な技術受入は科学的な全指標承認を意味しない。R11は将来別工程。

## 4. 既存機能55件と回収対象
正本：`specifications/LIT_Phase3_P6-04_Function_Inventory_v0.1/FUNCTION_COMPARISON_REGISTER_v0.1.csv`（F01–F55）。作業工程別の対応IDは`STAGE_REGISTER.csv`を参照。

主要な既存ソース：
- LIT 1：`wyan60/note/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh`、Phase2 07f2/07f3技術報告、`~/LIT/LIT_Phase2_v1.0/release`と運用アーカイブ。
- P1 GEE：「Explorer β v13」`buildReportWorkspace`・Z03レポート・CSVと、独立印刷用HTML v04。印刷/PDF統合は延期の記録あり。
- ES A02：16土地利用景観候補、GH50/GH75別ラスタ/ポリゴン、Z03。A03/A04：診断計算。A05：12指標27変種の比較Viewer/評価DB、未承認・欠測表示。A06/EV：プロフィール・型内比較。
- P6-02/P6-03：係数MissionとKnowledge Core読み取り/EN03実Mac診断試験。実ViewerのContext接続は未実施。
- Main catalog：ASSET/DATASET/LOCATION、ES専門evidence_catalog、Run/Workflow/Computational Assetおよび保留台帳。

## 5. 回収・利用・実装・検証のルール
1. 各工程開始時、既存GitHub/Mac/Private Library/Driveの所在、SHA/CRC、版、原典、利用条件を選択照合。**所在不明とアクセス不可と未登録を混同しない。**
2. 成果の再利用判定はREUSE（同条件で出力再利用）、UPDATE（変更依存だけ処理）、RECOVER（原コード/Runを回収検証）、NEW（追加実装）、HOLD（科学・権限・証拠不足）を明示。
3. 元のPhase2受入Release・LIT 1 Viewer・AE15・ESの診断成果・Knowledge/係数DBを上書きしない。作業コピーを新規版として管理。
4. 演算を行う場合は、**事前にコード・入力manifest・設定・環境を保存**し、実行後にRun log、出力、SHA、数値ゲート、失敗・残課題を回収。ES16の独立分類とAE15の名前・IDを機械的に等置しない。
5. 各工程で技術報告Markdown＋図版入りHTML＋図版原本、台帳登録、回読・リンク/画像・起動受入を完了条件にする。
6. 研究責任者による科学的採否・係数正式承認・GH閾値決定・公開権利判断は別ゲート。

## 6. 優先着手の詳細（R00）
最初の実作業は新Viewerコードを書くことではなく、次のread-only回収：
- Phase2正式Release（630ファイル）の画面/機能一覧、07f2/07f3統合UI・地域カルテ・任意領域/地域APIの現在の実コード・動作状態を点検。
- 07f1 MapLibre generatorと最終Releaseの差分を確認し、正式Release側を優先。
- ES A02 GH50/GH75分類入力・ES16分類辞書/GeoTIFF/NoData/Z03の所在と版を確認。
- A05完成HTML・評価payload/SQLiteと、公開manifestに記録されたSHAの現在の一致を確認。
- GEEレポートF54とPDF保留F55のLIT 1移行ギャップを確定。
この結果に応じR01～R10の工数と依存を修正する。ここで実体がなければ既存登録先を先に探索し、ユーザーへ無条件で再アップロードを求めない。

## 7. 未決事項（勝手に確定しない）
ES16のGH50/GH75正式採用、初期画面で選ぶ候補表示の優先、正式原単位の採用/地方移転、シナリオの計算境界、PDF機能の製品受入、一般公開/他地域の運用は別途承認。初回Viewerは両GH候補を**診断シナリオとして明示して比較可能**にし、科学的承認済みと見せない。

## 8. 成果の状態
この文書は**工程計画案**であり、新しいViewer・ES16分類を実行/科学認証したわけではない。資料保存/台帳登録が終わっても各R工程は`NOT_STARTED`。工程表の相対優先順位は提案であり、人間による変更を前提とする。


## 2026-12-23 追補：共通シェル・LIT-AE命名を正式採用
研究責任者決定：LIT 1のユーザー表示名を**LIT-AE（旧LIT 1）**へ変更。プラットフォームLITは共通の入口・ナビゲーションを持ち、LIT-AEとLIT-ESは独立Viewerとして切り替える。初期実装は同一ブラウザ内の通常URL遷移。各Viewerの本体・状態と既存Releaseは独立であり、無条件の同期はしない。別アプリ間の座標/Z03引継ぎは後続ゲートとする。
工程台帳に**R02N：共通シェルと二Viewer切替**を追加（R02に依存しR03と並行可能）。工程総数は13。R10は戻る・進む、各直URL、無効入力、既存LIT-AE不変性と第三Viewer追加性を受入対象に含める。既存工程番号・研究資料・GitHubパス・資産IDは変更しない。
設計記録：`specifications/LIT_Phase3_P6-04_Shared_Shell_and_Naming_v1.0.md/.html/.svg`。本書v1.0の旧名称は履歴として保存し、本追補で読み替える。


## 2026-12-23 追補：表示名称辞書・GH感度・ES 6モジュールの計画配置
- **表示名称辞書**：Master Catalogの`DISPLAY_NAME_REGISTER_v0.1.csv`（12指標＋27変種の39提案名）を基に、今〜R06でAE5/10/15・ES16・旧暫定表示の意味を棚卸し。R07に辞書読取PoC、R08にAE/ESの画面・PDF等への採用済み名称の一括適用、R10に内部ID・指標数値・CSV互換・警告表現の回帰。検収前の名称候補は自動適用しない。[表示名称Issue #3](https://github.com/wyan60/LIT/issues/3)。
- **GH50/GH75**：両案の分類・Runは保全し、通常画面ではGH50を代表表示候補、GH75は詳細設定・感度分析へ移すUIをR07で試験。GH50=2121セル/21.21ha、GH75=1502セル/15.02ha、差619セル=全体167245セルの約0.37%、GH50施設農業の約29.2%。**正式閾値や16区分の科学的採用は未承認**。
- **LIT-ESモジュール設計案**：地図を主画面として維持し、右側に`ES概要／ES構成／ES地域特性／ES地域比較／レポート／AIに聞く`を配置。R03/R05の既存評価を概要へ、R07で構成・特性・比較を作成、R08でレポート、R09で根拠付きAI、R10で総合検収。未実装AIを動作するような装飾ボタンにしない。構成は存在量・寄与、地域特性は意味・特徴・来歴を中心に区別。[ES UI Issue #4](https://github.com/wyan60/LIT/issues/4)。
- これらは**予定・情報設計**であり、`STAGE_REGISTER.csv`の現在の実装・検収ステータスを変更するものではない。既存LIT-AE/ES成功ZIPとPhase2 Releaseは不変更。[設計MD](../../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.1/DESIGN_NOTE.md)・[図版HTML](../../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.1/DESIGN_NOTE.html)。


### 2026-12-23 Z03選択の追加決定（R07冒頭）
LIT-ESのメイン画面にZ03地域の選択欄を設け、**LIT-AE既存の固定地域選択・Z00全域復帰・地図fit・地域カルテ更新方式を継承**する。新方式の重複実装を避ける。既存AEの実イベントを回収・照合したうえで、ESではZ03評価単位（同質ポリゴンとは別）へ接続する。R07最初の実装・Mac検収として、ES概要/構成/特性/比較への選択状態の受渡を先に固定する。設計[MD](../../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.2/DESIGN_NOTE.md)・[HTML](../../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.2/DESIGN_NOTE.html)。現在は設計登録のみ。


### 2026-12-23 Knowledge Core・相関分析の反映（仕様v0.3）
研究責任者が知識基盤のES分析への実装を採用。LIT-ESの6モジュールは`ES概要／ES構成／ES地域特性／ES相関・比較／レポート／AIに聞く`を提案名称として構成（従来のES地域比較は相関・比較へ拡張し地域対照機能は残す）。同一Knowledge Coreが**R07 ES地域特性の根拠付き定型知見**と**R07 ES相関・比較（EV03/EV03Aの診断関連）**、**R09 AIに聞くの質問探索**を支える。相関と因果、構造的ゼロとNULL、未承認の係数、型間と型内、GH50/75系列を区別する。R07冒頭のZ03選択移植と併せて部分Knowledge Coreのread-only ID/evidence接続を実装・検収。R10で3モジュールの根拠整合検査。既存A05/EV結果は無変更。[仕様v0.3](../../specifications/LIT_Phase3_P6-ES_Module_Information_Architecture_v0.3/DESIGN_NOTE.html)。


### 2026-12-24 共通「地図レイヤ」管理（R07-L0/L1/L2）
研究責任者がLIT-AE/ESのZ03境界単独チェックを、**折畳み「地図レイヤ」＋単一主題選択プルダウン＋複数重ね合わせチェックリスト＋主題不透明度**に置き換えるUI設計を採用。根拠はGEE Explorer β v13の12主題・Z03/景観修正/Z01-Z03差の3重ね合わせ・不透明度Slider。
- **R07-L0**：GEEレイヤ台帳とLIT-AE v0.7／ES R05-A2 v0.1・Mac/Drive既存GISの実資産・利用条件・版・原座標を監査し`REUSE/UPDATE/NEW/HOLD`確定。
- **R07-L1**：共通のレイヤ操作契約を独立派生UIでAE/ES双方に接続。現存する主題とZ03境界から実ブラウザ検収。Z03地域選択（AE既存方式）は別操作で、選択Context/評価値は不変。
- **R07-L2**：2015土地利用、標高・傾斜等の参照レイヤを元データと利用権限が確かめられたものだけ追加。残るGEEレイヤはHOLD継続。ESのGH50/75は分類シナリオなので単なるoverlayとは区別。
- R08でレポートのレイヤ表示条件と出典、R10で透過・重ね合わせ・数値不変・ブラウザ/異常系の総合検収。
設計[Markdown](../../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.md)・[図版HTML](../../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.html)。**今回の登録は設計・工程の追加であり実装済みを意味しない。**


### 2026-12-24 R07ベクトル・ラスタのネイティブ表示原則
研究責任者が**元ベクトルはベクトルレイヤのまま扱う**方針を採用。道路線価、Z03/行政境界、同質景観ポリゴン、施設形状等はGeoJSON/ベクトルタイルなどMapLibreのvectorソースとし、元geometry・ID・属性・CRS・ライセンスを保全。景観10m格子・地価代理サーフェイス・DEM/LST等はrasterのまま。路線価元ベクトルと最近傍10m地価面は異なるレイヤ・異なる科学的意味。R07-L0bで`geometry_type/source_crs/render_source_type/attribute_id/rights`を台帳へ追加、R07-L2でベクトル属性照会・重ね合わせ・不変数値・権限の実機検収。独立派生表示物の登録であり原本上書きなし。[地図レイヤ仕様](../../specifications/LIT_Phase3_P6_Common_Map_Layer_Control_v0.1/SPECIFICATION.md)。


### 2026-12-24 R07-L2実画面合格・R07-L3自動発見仕様
研究責任者がv0.9のGEE式「主題ES16、ベクトルZ03/道路複数チェック、解析ラスタ15候補Select」のMac表示を確認しOK。**R07-L2 v0.9の表示構成MAC_VISUAL_PASS**。地価等レイヤのクリック属性照会は従前どおり延期。今後、新規に作られるベクトルとラスタをMaster Catalogに登録すると該当グループから選べることを正式な将来要件とする。現v0.9は静的メニューなので、**R07-L3を内部工程として追加**し、Layer Registryから利用条件・元SHA・表示データ・CRS・科学的状態を検証済みのdeployable manifestを作り、ベクトルchecklist/ラスタSelectを動的に構成する。カタログ行だけでは自動公開しない。R10で自動追加/未許可HOLD/分類・評価数値不変の実ブラウザ回帰。[仕様MD](../../specifications/LIT_Phase3_P6_Layer_Auto_Discovery_v0.1.md)・[HTML](../../specifications/LIT_Phase3_P6_Layer_Auto_Discovery_v0.1.html)。
