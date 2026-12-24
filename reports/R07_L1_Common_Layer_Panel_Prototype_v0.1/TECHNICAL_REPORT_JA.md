# R07-L1 共通「地図レイヤ」パネル派生試作 v0.1
2026-12-24｜**STATIC_AND_LIBRARY_PASS / REAL_MAC_BROWSER_HOLD / DIRECTOR_GATE**

## 目的
LIT-AE/ES受入済みUIに対して共通操作パネルを**別版として非破壊実装**。既存Z03チェックと主題透明度を折畳み「地図レイヤ」に統合し、主題図の選択欄を設ける。新規参照レイヤはR07-L2で別途実データと許諾を検査するため、**現段階で搭載されている既存主題とZ03以外は選択肢を追加しない**。

## 入力正本
- LIT-AE R04-A3 v0.7：`LIT-P3-R04-A3-001_v0.7_20261223_PRIVATE.zip`（Library保管済み、Read-only、元原本改変なし）。
- LIT-ES R05-A2 v0.1：`LIT-P3-R05-A2-001_v0.1_20261223_PRIVATE.zip`（Library保管済み、Read-only、元原本改変なし）。
- R07-L0bの`LIT_Master_Catalog/LAYER_REGISTER_v0.1.csv`：16 GEE由来候補＋15 Phase3生成候補=31行。ただし全件の使用許諾・表示可否は未確定。

## 実装差分
| 構成 | 修正内容 | 元コードとの互換性 |
|---|---|---|
| LIT-AE | 元の5/10/15分類ラジオをDOM上に保持したまま非表示にし、レイヤパネルの主題Selectから既存`change`イベントへ中継 | 元のコンパイル済みMapLibre JS/分類画像・セルID/地域カルテ不変更 |
| LIT-AE | 既存`zoneToggle`と`opacity`を折畳みパネルへ配置 | 既存のイベントハンドラID維持 |
| LIT-ES | 既存`z03`と`opacity`を折畳みパネルへ移動。主題図の現存選択肢は「土地利用景観16区分（候補）」のみ | 元`src/app.mjs`、A05評価モジュール、原単位パネル、GH50/75比較は不変更 |
| 共通入口 | 本試作専用の`index.html`からAEとESを独立起動可能 | 元共通シェルと正式Releaseは置換しない |

**GH50/75は同じ地図の単純overlayではなく分類・評価シナリオ**なので、今回の主題セレクトには組み入れない。Z03地域選択と地図レイヤ選択も独立した状態として扱う。

## 静的検証（実行済み）
- Private source ZIP 2件の原バイトから別ディレクトリへ復元。既存AE/ESの`data/`以下全ファイルSHA256不変。
- ESの元Nodeテスト4件（R02 data/R03 eval/R05 provenance/grid）終了コード0。
- AEの新レイヤ中継JS `node --check` PASS。
- 派生ZIPは95エントリ、ZIP CRC PASS、`PACKAGE_MANIFEST.json`に原データ以外のソース/生成物のSHA256・バイト数を登録。
- 私用ZIP `LIT-P6-MAP-LAYERS-001_v0.5_20261224_PRIVATE.zip` は**5,927,796 bytes**、SHA256 `2d0eba81560abe090c98d7b36b6f1360c58679bf9c4b0894b66f3ab4f3b84b57`。`/LIT_R07_Private/Prototypes/`に保存後、再取得の原バイト完全一致とSHA一致を確認。

**未実施**：Mac ChromeでのAE5/10/15主題切替、Z03境界ON/OFF、不透明度、折畳みレイアウト、AE地域カルテ/レポート・ES評価パネル、戻る/リロード等の実操作。試作は正式検収版ではない。

## Mac検収
試作ZIPを旧版と別フォルダに展開し、コード付き最上位フォルダ（`LIT-P6-MAP-LAYERS-001_v0.5_20261224_PRIVATE`）で：
```bash
python3 -m http.server 8786 --bind 127.0.0.1
```
Chromeで`http://127.0.0.1:8786/`を開く。LIT-AEでは主題Select 5/10/15、Z03 ON/OFF、opacity、Z03カルテ・レポートを検査。LIT-ESではZ03境界、opacity、セル選択→A05指標・原単位の数値/警告とGH50/75が前版と同じことを検査。**パネル以外が変わっていたらFAILとして原本に戻す**。

## 判定と次工程
**R07-L1初回派生作成・静的PASS／実ブラウザHOLD。** R07-L2の地価元ベクトル/地価代理ラスタ・土地利用・DEM/LST等は、入力バイト・CRS/NoData・公開条件・科学的承認・価格単位の確認後に別版追加する。現行AE v0.7、ES R05-A2、原係数DB、A05元値、Phase2正式Releaseは改変なし。
