# LIT-ES G3 統合Viewer v1.0-rc1 実装・技術報告
2026-12-25｜v0.9非破壊継承。**静的検証PASS／ブラウザGUI・Mac検収未完**。

## 実装内容
- 上段：左「対象地域→評価指標→結果区分」「景観主題図→Z03地域境界ON/OFF→重ねるレイヤ（路線価道路図は折畳内）→感度分析（原単位管理の根拠参照）→凡例」、中央に常時表示MapLibre地図、右上に3列×2行の短縮モジュールメニュー、その下に可変長セル情報。
- 右側モジュール表示名：概要・ES評価・地域比較・GeoAI分析・ESバランス・AIに聞く。内部M01〜M06のIDは変えない。
- M03選択時のみ、中央地図の直下にA/B選択バー。GH75参考ポリゴン選択は地図でA橙・B青。下段全幅に比較結果。
- M01〜M06すべて地図下の全幅に操作・図表・結果を表示。従来の独立module iframeによる評価・出力を保持。
- 旧「↓ Z03 プロフィール」「↓ A05 評価」アンカー非表示。凡例の景観型・色を残して面積・％だけ除去。M01/M05面積値は不変。
- 「原単位管理」はM02の原単位・根拠読取専用への導線に限定。承認/編集/保存/再計算を実装したとは主張しない。

## 技術変更範囲
元ファイル差分：index.html、shell.css、shell.js、base/lit-es-viewer/index.html、base/lit-es-viewer/src/map_legend_stats.mjs。地図・モジュールは分離した同一オリジンiframeを使用し、既存G3のZ03・GH75ブリッジ、DOM同期、数値表右寄せアダプタを再利用。元M01〜M06 HTML、GIS、評価データ、係数、元演算資産をv0.9とSHA一致で保全。

## 検証と所在
- private ZIP: LIT-ES-G3-INTEGRATION-001_v1.0-rc1_20261225_PRIVATE.zip、10,675,004 bytes、SHA256 `9df3541109bb2c66c97fa9bae9edc58264d37ce77637f7f081ac8c3a1c0d166e`
- Private Library: `/LIT_R07_Private/Integrated_Viewer_G3/`、保存→再取得SHA一致PASS。
- ZIP CRC、内部Manifest247項目SHA、コード構文、Z03名称32件、v0.5同期契約、元modules/GIS/データの不変確認PASS。
- Chromiumによるlocalhost画面接続は`ERR_BLOCKED_BY_ADMINISTRATOR`でGUI自動実行不可。**M03の地図クリック、動的リサイズ、各モジュールの出力機能は実機未検収**。G4総合GUI・G5正式昇格・G2科学的受入は保留。

![上段3列・下段全幅レイアウト](UI_V10_LAYOUT.svg)
