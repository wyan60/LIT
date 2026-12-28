# LIT C5 — Knowledge Explorer／右フレーム高さ統一（2026-12-28）

状態：**DERIVED_IMPLEMENTED / STATIC_TEST_PASS / MAC_GUI_HOLD / KNOWLEDGE_DB_NOT_CONNECTED**

## 研究責任者判断と実装
左側「感度分析」に原単位管理とKnowledge Explorerの2ボタンを並列設置。原単位管理の既存M02根拠表示誘導は維持。独立Knowledge Explorerの読取専用HTMLを同梱し、選択中のM01〜M06・Z03・評価群・結果区分を許可値のみに制限したURLクエリで引き継ぐ。**Knowledge Core本体のSQL/Formula/Runを検索する実装ではない**。図は既存モジュール機能と知識連結設計の概念グラフ（9ノード・14線）で、確認済み機能の参照と実装候補の線種を区別し、未証明のPhase2→Phase3計算依存を認定しない。

地図のviewport高さをResizeObserverから右側`context-column`のCSS変数へ同期。右側が長い場合はその内部のみスクロール。C4派生親版のM04本体・元GIS・評価・係数・科学判断・rc7正本を変更していない。

## 技術検収
- 変更既存ファイル：`index.html`, `shell.css`, `shell.js`。追加：`knowledge_explorer/index.html`。他はparentとバイト一致（manifest除く）。
- JS syntax `node --check` PASS。Chromium `set_content`でKnowledge Explorerの9ノード・14エッジ描画、pageerror=0。
- CSS/DOM単独試験：desktop 704.06px対704.06px、高さ差0px；tablet 508.22px対508.22px、高さ差0px。右側内部スクロールを使用。**統合Viewer内でのMapLibre GIS E2E試験ではない**。
- ZIP 10,695,709 bytes、SHA256 `7c6d7225cedc79f26ab0fafe2ebf049e21e885991413a758871b78604a7b693c`。ZIP CRC PASS、Manifest全メンバーサイズ/SHA一致。
- Google Drive 最終版ZIPを再取得しバイトSHA一致。
- 最初のファイル名`v0.1`は修正前スナップショット（SHA `9d44718a…`）。混同防止のため**最終版はv0.1r1のみ採用**。旧版は保全（削除せず）。

## 完成済みと未接続の区別
M01〜M06の各機能は現行C4をそのまま再利用し、Knowledge Explorerへの選択値引継ぎを実装した。実体Knowledge Coreを参照し、個別地域・評価結果の動的な根拠グラフを構築する機能は今後のRead Adapter工程。科学的未承認、Value/Rule/Run不明、M04既往42候補の状態を維持する。

## 保存
- [最終Viewer ZIP（Private）](https://drive.google.com/file/d/1epfs2NjJaE3i2x5FNAQ92PQkbxd8PYyk/view)
- [図版内包HTML](https://drive.google.com/file/d/1ZninNyWleOaA-MR61iUQ5KkDi6IwoSWM/view)
- [技術報告PDF](https://drive.google.com/file/d/16s5hnS6wePRMLWhYQIbzhiakEp82a4_Z/view)

次はMacでC5を既存HTTP起動方式で開き、右欄と地図の高さ、2ボタン、ExplorerへのContext渡しを実機GUI検収する。正式rc7マージ、科学的採用は別の研究責任者判断。
