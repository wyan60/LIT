# P6-04 LIT-ES Viewer既存資産調査・再利用判断 v0.1
2026-12-23｜GitHub公開台帳・ソース回読に基づく｜実Mac/Private Library実体の今回再確認は未実施

## 1. 設計境界
二つの独立Viewer方針を前提とする。
- LIT 1 Viewer＝AE景観区分15区分（既存Phase2 MapLibre継承、不変更）。
- LIT-ES Viewer＝土地利用景観区分16区分（別Viewerとして追加・段階的に拡張）。
- 両者のData/Knowledge/Computation・Catalog/Runは必要部分のみ共通化。双方の画面統合、常時同期、AE15→ES16自動コード変換を必要条件としない。

## 2. 出典と再利用対象
Master Catalog `ASSET_REGISTER.csv`、`DATASET_REGISTER.csv`、`LOCATION_REGISTER.csv`を選択照合。
| 資産ID | 確認内容 | REUSE判定 |
|---|---|---|
| LIT-ES-M02-A02-001 | GH50/GH75に基づく16土地利用景観候補、同質景観候補ポリゴン、Z03×16区分集計。7255/7264候補ポリゴン、総面積・幾何保存チェック | REUSE（診断表示のみ）、閾値等はHOLD |
| LIT-ES-M02-A03-001 | 用途分母・生産性指標、PR03訂正、Z03/景観16/ポリゴン集計 | REUSE（診断）、原単位適用と科学承認は別 |
| LIT-ES-M02-A04-001 | 既存K14、環境性診断、欠測・部分評価 | REUSE（診断）、未取得値は保持 |
| LIT-ES-M02-A05-001 | 12指標・27変種・392877行、105機械チェック、独立HTML比較Viewer、81組み合わせのDOM/Canvasスタブロジック試験 | **Viewerの第一再利用候補** |
| LIT-ES-M02-A06-001 | 64プロフィール×27指標等の地域/景観プロフィール | REUSE候補（追加機能） |
| LIT-ES-M02-EV02-001 / EV03-001 | 同質景観型内比較、ES三軸関係などの知識・検証候補 | REUSE候補（詳細分析）、独立科学検証未了 |

## 3. A05 Viewer実コードの確認
`LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/viewer_template.html`
GitHub blob SHA: `28137e9876d0af7eaebdd5258a8f4cd95e75297b`
- 形式：自己完結HTML。非公開の`viewer_payload_PRIVATE.json`をgzip/base64で埋め込み、ブラウザ内`DecompressionStream('gzip')`で読出し。
- 描画：Canvas 431×402ピクセル（10m元格子に整列した表示インデックス）。**MapLibreではない**。地理的な画面投影・背景地図・GISポリゴン再構築はこのViewerに既定実装されていない。
- 切替系列：`Z03`、`GH50_polygon`、`GH75_polygon`。
- 指標/変種切替：`P.metrics`を選択、欠測や非該当、HOLD等の状態を区別して着色。
- 地図クリック：Canvas内のx,y→row,col→該当系列の評価単位IDを選択。
- 検証/情報：評価量・係数適用量・分母・適用率、地域/セル対応、12指標カード、系列全域集計、20地点候補などを表示。
- **未実装**：ES係数のUI上での編集/その場での科学的に検証された再計算・ScenarioOverride、Knowledge Graph/AIとのブラウザ統合。
- **未確認**：実ブラウザでのレンダリング、独立16土地利用景観レイヤーとしての地図表示/クリック分類照合、今後のMapLibre採用可否。

## 4. 過去受入と未承認
A05 `RUN_MANIFEST.json`：valid cells 167245、Z03登録32（有効31の診断記録）、GH50 polygon7255、GH75 polygon7264、指標12、変種27、評価392877行、技術チェック105。Node VM DOM/Canvasスタブ81組合せ成功。ただしChromium binary未導入・file URL制約により実ブラウザ描画は未検証。
A05 Private Library記録：
- `ES-M02-A05_PRIVATE_evaluation_viewer_v0.1.html` 2084330 bytes、SHA256 `e2a985dc576e49be775b72e46bcaff310acf0bac75b0379b1999da593127f6e9`（既存のprivate readback exact記録）。この調査ではPrivate Libraryの現在のbyteを再取得していない。
- `ES-M02-A05_PRIVATE_integrated_validation_v0.1.zip` 16727397 bytes、既存readback記録。
- 係数・GH閾値・価格proxy・推計値の科学的承認は未了。EN03ポリゴン値欠測、EN04全燃料CO2欠測等、元のHOLDを尊重する。

## 5. 設計判断
- **REUSE**：ES-A05のCanvas Viewer・評価データ形式・UI/診断状態モデル・series/metric/selected unit操作。追加要件の十分性を試験で判断する。
- **UPDATE**：LIT-ES専用Viewerとして土地利用景観16区分を第一級の分類として明示し、評価・分類版・原単位・結果Runへの根拠を示す。実クリックと実ブラウザ受入を追加。必要ならMapLibre地図UIへ段階的に移行するが、最初にすべて再実装しない。
- **NEW**：人間が変更可能な原単位UI＋ScenarioOverride、再計算トリガー/計算結果の来歴、共通Core境界（承認ゲート）を既存計算資産上に薄く追加。
- **HOLD**：未承認値の正式採用、AE15→ES16無根拠変換、実データ未確認での地図・数値・ポリゴンの再計算、現在のPrivate Library byte一致の再認証。

## 6. 次の実機工程
(1) Private Libraryの登録済A05 HTMLの利用可能性を確認し、Macのブラウザで読み込み・系列/指標切替・クリック・欠測状態を確認。
(2) ES用16区分レイヤー、A02 16区分候補、既存統合結果との表示接続点を確認。
(3) ES Viewerの最小完成形を合意：地図/分類16/評価12指標/候補・保留表示を先行し、係数・シナリオ編集は次工程。
(4) UIと計算の契約を固めてから追加実装。LIT 1 Viewerは変更しない。

## 出典
- `LIT_Master_Catalog/ASSET_REGISTER.csv`、`DATASET_REGISTER.csv`、`LOCATION_REGISTER.csv`
- `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json`
- `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/RUN_MANIFEST.json`
- `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/viewer_template.html`
- `LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A05_integrated_validation_v0.1/TECHNICAL_REPORT_JA.md`
