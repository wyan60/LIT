# LIT レイヤ登録とViewer自動発見・掲載契約 v0.1
2026-12-24｜**研究責任者方針採用／自動メニュー生成は未実装／v0.9検収済**

## 目的
LIT-AE／LIT-ESで新規に生成・登録されるGISレイヤを、個々のViewerのJSを毎回編集せずに適切なレイヤグループから選べるようにする。現行v0.9は固定メニューであり、**現時点で台帳への登録だけによる自動追加は未実装**。

## 結合しない2つの工程
1. **研究・資産登録**：元GIS、派生成果、Run、Method、CRS、値・NoData、SHA、権利と科学的状態を既存DATASET/ASSET/LOCATIONおよびLayer Registryへ登録。登録自体は「閲覧可能」を意味しない。
2. **表示公開ゲート**：権限と実データを確認し、使用Viewer、データソースURI、表示形式、スタイル・凡例・ズーム範囲・幾何と属性キーを登録した**deployable layer manifest**を生成。自動メニューはこのmanifestから描画可能なものだけを構築する。

## 最小レイヤ契約
`layer_id`（不変・一意）、`viewer_scope`（AE/ES/shared）、`source_asset_id`、`source_version`、`geometry_type`、`render_source_type`（vector/raster）、`source_crs`、`display_uri`、`display_sha256`、`style_version`、`display_name_id`、`legend_id`、`license_status`、`scientific_status`、`display_status`、`priority/order`、`default_visibility`、`warnings[]`、`run_ref`、`method_ref`。未設定項目は推測補完しない。表示に必要な実ファイルと登録SHAを読み直して可用性を検証する。

## 自動分類・選択ルール
- **基底主題図**：Viewer固有AE5/10/15／ES16。分類の単位・背景・候補状態は維持。
- **解析ラスタ**：登録済みかつ導入ゲートPASSのラスタを排他的Selectで1枚選択。地価代理面、炭素・CO₂、面積等。未承認値も明示的な診断警告を表示する場合に限りローカル研究UIに掲載できるが、一般公開の権限とは別。
- **ベクトル重ね合わせ**：GeoJSON/ベクトルタイルとして元形状と属性IDを保ち、checkboxで複数表示。Z03・道路・行政界・同質景観ポリゴン等。地図クリックのアクティブレイヤ照会は現時点で未実装・延期のまま。
- ES側のGH50/GH75は単なる表示レイヤでなく分類・評価シナリオなので、登録されたからといって無条件に自動切替させない。
- 同じlayer_idに複数版がある場合、優先版・run・SHAを明示し、過去の結果を自動上書きしない。display_uriの欠損/リンク切れ/権限未確認ではメニューに公開表示しない。

## 必須試験と研究上の保護
- 既存LIT-AE/ESを変更せず、登録レイヤを1つ追加してmanifest再生成 → 新規レイヤだけが該当グループに表示されること。
- 登録行のみで画像・tilesが存在しない場合、表示可能として扱わずHOLDにすること。
- 旧レイヤの地図位置、分類、A05元数値・NULL、クリックInspector、レポートとSHAが変化しないこと。
- Vectorは元geometry/属性ID、Rasterは元値/NoData/解像度に対する検証ができ、警告と公開範囲が表示されること。
- ローカル研究用と公開配信で別の権限ゲートを設ける。私用GIS・価格個票の生バイトを公開リポジトリへ出さない。

## 工程
- **R07-L3（新規・R07の内部サブ工程）**：Layer Registry v0.3 → deployable manifest生成、Viewer動的な選択欄生成、追加・削除・HOLD時のイベント試験を実装する。
- R07-L2：引き続き必要な元GIS変換・表示検収。v0.9のGEE風画面は研究責任者が実表示を確認済み。既存ジオデータと正式Releaseは改変しない。
- R08：表示名辞書との接続とレポート出典記録。
- R10：AE/ES両Viewerで実ブラウザ・データSHA・権利・新規レイヤ発見を総合検収。

## 現状判定
R07-L2 v0.9のZ03境界と道路vectorを同時ON＋ラスタ切替がユーザーMacスクリーンショットで確認された。**GEE風グループ表示のMAC_VISUAL_PASS**。新規レイヤの「登録後の自動メニュー追加」は**FUTURE_IMPLEMENTATION / NOT_STARTED**。道路・地価レイヤのクリック値照会も以前のユーザー決定どおりHOLD。
