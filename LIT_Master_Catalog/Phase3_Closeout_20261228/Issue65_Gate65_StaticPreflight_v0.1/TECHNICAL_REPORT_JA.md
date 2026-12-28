# LIT Phase3 Issue #65 — G1/G2/G4/G3 一括実行 第1次技術成果
2026-12-28｜独立エージェント非起動・チャット内直接実行｜G3正式凍結HOLD

## 実行した内容
- 親RC `LIT-P3-MINIMUM-INTEGRATED_v0.1_20261228_PRIVATE.zip` を再利用し、別版の読取専用診断RCを生成。親の6モジュール・AE/ES原分類画像・Knowledge/原単位・正式SQLite原本を変更しない。
- G4：`LIT-AE/data/metadata.json` と `lit-es-viewer/data/map_contract.json` を現物比較。AE/ESの画像corners、Web Mercator範囲、1073×1007表示寸法は完全一致。さらに両画像のalpha 1,080,511画素を比較し、**画素単位のalpha mask不一致0／有色画素数1,009,114**を確認。
- UTM54座標からWebMercatorに変換して画面中心の東西格子方向が**約0.91761°**傾くことを数値確認。これはUTM軸方向の投影上の傾きであって、AEの見かけの位置ずれが誤りという証拠にはならない。
- S03経緯度矩形ROI（既報167,210セル）とS06 UTM矩形／基準AE（167,245セル）の35セル差は**別々のROI定義の差**。この画面上の0.92°の傾きとの因果対応は未検証。元の分類データを移動・回転・再計算しない。
- 新規の `viewer/diagnostics/AE_ALIGNMENT.html` にAE15/ES16画像の重畳・透過調節・UTM500m格子・Z03境界ON/OFFを実装。ブラウザから画面位置ずれを一度に目視できる診断ページ。
- G1：元C9 `c9_connect.py` に欠落した原本を指定した否定試験で**HOLDを表示してsnapshotを書かず、既存Viewerを起動可能に保つ**ことを確認。`viewer/diagnostics/G1_G2_G4_MAC_GATE.sh` に一括起動導線を追加。
- G2：既存Z03 32/32データ・コード構文、元 `verify_minimum.py` の静的非回帰をREUSE。

## 状態／ゲート
|ゲート|今回の結果|正式状態|
|---|---|---|
|G1|欠落原本でのfail-closedテストPASS。実Mac SQLiteは当環境からアクセス不能|**HOLD_PHYSICAL_MAC**|
|G2|AE–ES既存RCの静的テスト再利用。Macでの一括UI検収未実施|**HOLD_MAC_GUI**|
|G4|WebMercator bounds 4隅一致、両PNG alpha 0差、格子傾き0.92°の定量監査PASS。地物の局所ずれは未測定|**STATIC_PASS_GUI_HOLD**|
|G3|凍結用の診断パッケージ作成。G1/G2/G4受入後のみ研究責任者が判断|**HOLD_FORMAL_FREEZE**|

## ユーザーに必要な最小限の実機検収（まとめて1回）
1. Macで派生版ZIPを展開し、`viewer/`に移動し `bash diagnostics/G1_G2_G4_MAC_GATE.sh` 実行。HTTPサーバとC9 DB診断は既存方式。
2. ターミナルの `C9 SQLite:` 行および `viewer/kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json`（個人情報・原本パスに注意）でG1の物理PASS/HOLDを確認。
3. ブラウザのViewerで「LIT-AE × ES」を開き、Z03-7、Z03-3、AE5/10/15、ES16／既存M01-M06をざっと確認。
4. ブラウザURLの `/index.html` を `/diagnostics/AE_ALIGNMENT.html` に変えて、UTM格子とZ03境界の見た目・地物の位置一致を観察。**静的枠一致だけでは残る微小なずれを否定できない**。必要なら重畳画面スクリーンショットを共有。

## 科学的・構成上の禁止事項
正式AE R04、rc7、C9、データベース、旧A05 27系列原本、地価等の評価値、AE15/ES16分類語義を変更しない。Value/Rule/Run認証、係数科学採用、AE Knowledge Core実装、15×16対応行列の生成は行わない。元AE–ES原データは派生版へコピーするだけ。
