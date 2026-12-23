# R04-A3 v0.5：選択Z03中心・地域内のみカラー景観図

2026-12-23｜**STATIC_DATA_AND_CODE_PASS / LIBRARY_BYTE_EQUAL_PASS / MAC_BROWSER_PDF_HOLD**

## 採用仕様
右側レポート図は選択Z03地域を中央へ配置し、**対象ROI内の有効景観セルだけAE分類色**で表示する。周囲は薄灰＋既存Z03境界線、選択輪郭は強調。OSMやXYZタイルは導入しない。左の全域位置図、レポート85指標、6CSV、ChromeによるPDF印刷は維持する。

## 実装
- R04-A3 v0.4の別派生版、Phase2正式Releaseとv0.4原本は不変。
- Phase2既存`grid_attributes.i32`の`classification_valid`と`Z03`を、1073×1007ピクセルのEPSG:3857上で元10m UTM54格子から最近傍照合して、表示専用`z03_display_mask.png`を生成。**8,011 bytes、32地区の全階層で共用**。
- `z03-focus.mjs`にて地区の有効表示画素の範囲を取得し、4:3の印刷Canvasを中心合わせ。既存`major/small/fine.png`の色はそのまま使用し、選択区域以外を透明化、外側は薄灰。
- 既存`zones.geojson`のZ03境界を薄線で描き、選択地区だけ強調。ポリゴン境界と10m分類域の定義差は残す。
- Z03-3など有効景観0の地域ではカラー図を偽造せず欠測表示。PDF印刷の前にCanvas描画完了を待つ。
- OSM、外部タイル、追加分類再計算なし。既存CSV、85指標の元値は変更しない。

## 実施した検査
| 対象 | 実測 |
|---|---|
| 10m元属性とEPSG3857マスクの固定画素400点 | **400/400 PASS** |
| 元PNGと表示マスクの縦横 | **1073×1007一致** |
| Z03-3有効域なし、Z03-6/7/15有効域あり | **PASS** |
| 選択区域のみにカラー・外側を透明化・境界を後描画 | ソース/NodeテストPASS |
| OSM/外部タイル依存がない | コード検証PASS |
| 32 Z03地区・6 CSV・84,320指標・NULLと0 | Node回帰PASS |
| PDF印刷準備・ブラウザに渡す選択地区の引継ぎ | Node回帰PASS |
| ZIP内部63ファイル個別SHAとCRC | PASS |
| Private Libraryからの再取得・完全バイト一致 | PASS |
| **Macで実地図・選択切替・PDF印刷** | **未検収** |

## 非公開成果物
`LIT-P3-R04-A3-001_v0.5_20261223_PRIVATE.zip`、3,506,302 bytes、SHA256 `ea97597c8f5cbd6b84a846e87caccdbaed914599150aa46e17bb73638bc6789e`。
Private Library `/LIT_R04_Private/Accepted_Prototypes/` に保存し、再取得原バイトが元ZIPと完全一致。旧R04-A3 v0.4は保存。

## Macでの検収
新ZIPを別のコード付きフォルダに展開し、最上位フォルダで：
```bash
node tests/test_z03_focus.mjs
node tests/test_carte_report.mjs
node tests/test_report.mjs
node tests/test_pdf_print.mjs
python3 -m http.server 8781 --bind 127.0.0.1 --directory LIT-AE
```
Chromeアドレス欄で`http://127.0.0.1:8781/`。地図のZ03-6（菖蒲沢）・細分類15を選び、右カルテ「レポート」を押して新タブへ。右図の**選択地区が中央・内部だけカラー・周囲は薄灰とZ03線**を確認。Z03-7、15および有効域ゼロの3でも回帰。PDF印刷によるCanvasの描画・レイアウトを確認。原分類の科学的承認や自動PDFサーバー生成は今回対象外。

**R04-A3 v0.5のMac検収を待ち、R05は未着手。**