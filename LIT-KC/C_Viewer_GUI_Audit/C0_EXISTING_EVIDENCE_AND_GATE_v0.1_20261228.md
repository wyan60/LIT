# Phase3-C0 既存Viewer GUI統合検収の開始・証拠区分
2026-12-28 | **EVIDENCE_REVIEWED / GUI_RETEST_NOT_STARTED / RELEASE_NO_GO**

## 1. K3-05終了からの接続
K3-05最終解釈 `LIT-KC-K3-05-INTERPRETATION-001` の記録完了。NDVIによる炭素評価式・既存EN01値・係数・正式Knowledge Core/Viewerに変更なし。計算モデルfitや新規地形分類への移行はしない。

2026-12-27採用計画の順番：A K1/K2判断整理 → B K3研究データ/CV事前設計（K3-01〜05実施、実モデルfitなし）→ **C 既存Viewer M01〜M06 GUI統合検収**。ここからC0の読取専用監査を開始。

## 2. 見つかった既存証拠（同一のGUI検収と混同しない）
- [R07-P3 v0.1 原技術報告・Google Docs](https://docs.google.com/document/d/1ebFjHiB7my2Tnfu_ubM8XK9WWsr2xSS3/edit): R07-P2コードをbyte unchangedで統合候補に移し、旧Node4試験、独立146項目の機械監査PASS。データ原本864評価行・301 NULL維持。**P2旧版の研究責任者Mac GUI 5/5 PASSは継承できるが、P3独立候補のGUI再試験ではない。** 正式Merge・公開はHOLD。
- [G3 Viewer v1.0-rc3 のアーカイブ済み技術報告・Google Docs](https://docs.google.com/document/d/1Z1muXVRnPqNeQ4eRSVeXeLfby72MXX07/edit): 案1・3カラム（左19%、右24%、中央残余）、地図高さ345px、M01〜M06、M03 A/B、右セル情報と凡例のUI構成。rc2からの変化はshell.cssと版表示index.html、他のソース・データはSHA一致、ZIP CRC/Manifest PASS。**Mac実画面の地図幅、候補ラスタ、凡例、比較A/B、M01〜M06モジュール出力は未検収。** 「ES評価ボタンとM04結果不一致」はrc3修正の範囲外としてHOLD。
- K3-05によるNDVI・PCA・地形の景観解釈を、Viewerの炭素評価値やパラメータに流用・上書きしない。

## 3. C1 GUI検収マトリクス（これから確認）
|ID|対象|既存証拠|現行候補の状態|
|---|---|---|---|
|C1-01|3カラム・中央地図・折畳み凡例|G3 rc3 DOM/CSS静的PASS|Mac GUI HOLD|
|C1-02|GH50基本地図・GH75参考レイヤ|以前の設計方針あり|rc3 GUI HOLD|
|C1-03|Z03名・選択・全地域に戻る・境界OFFの反転抑止|v0.6〜rc3の過去所見あり|rc3 GUI HOLD|
|C1-04|M01〜M06メニュー・地域連動・出力|旧版PASS・rc3 DOM存在|rc3 GUI HOLD|
|C1-05|M03 A/B比較（地図直下）、下段の表示領域|静的構造PASS|rc3 GUI HOLD|
|C1-06|M04 3解釈候補・評価群選択と表示結果一致|旧v0.8部分PASS、評価ボタンと結果不一致の保留あり|科学・GUI HOLD|
|C1-07|M05静的HTML/CSV、M06根拠・承認状態表示|旧v0.6 PASS|rc3 GUI HOLD|
|C1-08|表の列幅・数値右寄せ、グラフ既定表示|研究責任者表示仕様|rc3 GUI HOLD|
|C1-09|未承認/NULLの維持・Value/Rule/Run由来|原データ監査PASS|科学採用・正式公開HOLD|

## 4. 実行方針
元Viewer ZIPとG3 rc3の原実体をMaster Catalog / Driveの所在から段階取得。まず原本SHA・バージョン・相対リンク・HTML/JSのソース差分を再監査し、**既存アーカイブそのものを変更しない**。Mac画面操作を実際に行う場合のみ研究責任者による目視確認を依頼。C1結果はスクリーンショット・検証コード・SHA・HTML/PDF技術報告を既存保管先に別版保存して次ゲートへ。GUI実行しない限りGUI PASSと記さない。

**禁止**：現行Viewerの正式release/merge、未承認ES評価式の修正、K3-05の景観解釈をNDVI炭素評価に反映、旧Runの遡及生成、Formal Knowledge Coreの書込。
