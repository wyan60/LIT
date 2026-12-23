# P6-04 Viewerクリック→共通Context Adapter v0.1 技術報告
2026-12-23｜Node.js隔離実行15/15 PASS｜実Viewer組込み・実ブラウザ未実施

## 1. 既存資産調査
GitHub noteリポジトリの `LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh` （blob SHA `0c12f3e418afb5d6c6d1ecc9ef042ae0ed289d69`）を選択参照。
既存実装：MapLibre `map.on("click")`→`cellAt(meta,view,lng,lat)`→`select(hit)`、選択輪郭は `cellPolygon`、AE Major5/Small10/Fine15/Z03をInspector表示。 `cellAt` は投影したクリック座標・行列・属性を返すが、セル中心とクリック位置は明示的に別管理されていない。
Viewerの既存コードを上書きしない。

## 2. 新規の小さな部品
`selection_context.mjs`：`selectionContext({hit,clickedLngLat,meta,siteId,toLL})`を追加。DOM・MapLibre・外部DBに依存しないpure adapter。既存Viewerの`cellAt`の戻り値を直接入力とし、必要なら既存の`toLL`を注入する。
- Pilot Aとの互換が必要な `schema`/ `grid`/ `selection.attributes`/ `classification_version`/ `site_id` を保持する。
- クリック点はWGS84、セル中心はUTM54の格子原点＋row/col＋半セルから計算し、WGS84変換後も明示する。
- LIT 1のAE景観15区分だけを分類参照に入れ、ES用土地利用景観16区分は`not_loaded`、Crosswalkは`not_established`として返す。提案論理ID`LIT1_AE_LANDSCAPE_15`は既存の正式台帳IDへの置換ではない。
- 無効セル・矩形外・不正分類・不正Z03・不正座標・誤った地域を拒否／未選択状態とする。
- 外部副作用・DB書込・AI呼出しなし。既存P6-03 K1の実行承認を代行しない。

## 3. 隔離試験
`node --test test_selection_context.mjs`で**15/15 PASS、失敗0**。実行Node.js v22.16.0。合成meta・hit・座標変換のunit testである。
確認項目：選択Context、クリック位置とセル中心の相違、Z03保持、ES16の未推定、入力不変、矩形外、無効セル、分類欠測、Z03誤値、座標変換誤値、メタデータ欠落、範囲外行列、クリック座標範囲、地域不整合、格子版欠落。
実行コードとGitHub保存コードのGit blob SHAは一致：
`selection_context.mjs` `5f84d5e27eea7aafff64e2d42e0b695439d5a8b5`、
`test_selection_context.mjs` `d47e7cd3a8310346e2a7f3adc0d5c126cc9274f6`。

## 4. 組込接続点（提案・未実装）
既存 `map.on("click",e=>{const h=cellAt(...);select(h);...})` の選択ハンドラの後で `selectionContext({hit:h,clickedLngLat:e.lngLat,meta,toLL})` を呼び、Result Composer / Dialogue Adapterへ選択Contextを渡す。現行の地図・レイヤー・Inspectorはそのまま維持する。
`selectionContext`は演算関数であり、Viewer側のクリックイベントや非同期APIを自動発火させない。Contextの有効性や元データの正しさは別受入試験。

## 5. 未実施
- MapLibre本体へのコード組込、実クリック、実grid binary読出し
- 実地物の座標・Z03・分類体系IDの正式レジストリ照合
- LIT-ESの別分類16との空間Crosswalk／実表示
- Pilot B/CやEN-03との実選択Context接続、5連動表現、AI推論・正式科学受入
元Phase2 Viewer、Knowledge Core、ES係数、GIS成果を変更しない。

## 6. 次工程
実Mac Viewerの作業コピー所在を既存記録から確認し、まず副作用のない選択Contextの出力をデバッグ表示またはJSONへ保存する。次にDM02 Pilot A/B/C、K1 v0.5の契約検証へつなぐ。変更したJSだけ別版として保存し、受入まで既存Viewerを上書きしない。
