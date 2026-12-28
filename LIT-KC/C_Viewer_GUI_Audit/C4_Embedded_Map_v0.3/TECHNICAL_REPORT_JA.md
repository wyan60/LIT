# LIT C4 地図iframe埋込表示修正 v0.3（2026-12-28）

状態：STATIC STRUCTURE PASS／MAC GUI HOLD／正式rc7不変。

研究責任者のMac画面で、中央地図枠に子Viewerの「地図設定」「感度分析」「地図レイヤ」が二重表示される現象を確認。親shell.jsがiframeのcontentDocumentを取得できなければ早期returnし、地図専用CSSが注入されない構造を確認した。file://制限との整合は高いが実機Console未取得で原因確定は保留。

C4 v0.3は子base/lit-es-viewer/index.htmlのみ変更し、g3_embedded=1を子自身が検出・内部CSSを適用する。START_VIEWER.commandでローカルHTTP（127.0.0.1のランダムport）起動も可能。旧rc7、M04 v0.2、係数、GIS元データは無変更。

成果ZIP SHA256 38c5787959656271b9128599a9f8deefd0fe52b66857c797105ed9ef6aa6efda、10,597,272 bytes、Manifest262/262・CRC PASS。Chromium DOM/CSS検査で埋込前#control表示、埋込時control/header/inspect/evaluate非表示、mapWrapがviewport高さ700px一致を確認。MapLibre実描画・Z03/他モジュール連動・Mac GUIは未検収。通常localhost起動はこの環境でERR_BLOCKED_BY_ADMINISTRATOR。

次ゲート：MacでSTART_VIEWER.commandから開き、中央地図・Z03/M04同期を確認。正式releaseは研究責任者承認までNO-GO。
