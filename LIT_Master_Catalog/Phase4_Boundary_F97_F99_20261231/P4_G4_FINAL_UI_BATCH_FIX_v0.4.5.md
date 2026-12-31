# P4-G4 v0.4.5 — 最終一括UI修正：CSS・重複ヘッダー

2026-12-31 / NON-DESTRUCTIVE TECHNICAL PASS / DRIVE BINARY READBACK PASS / MAC GUI HOLD / SCIENCE HOLD

## ユーザー検収・修正動機
研究責任者が統合トップ→LIT-AE→LIT-ES→LIT-LI→Dashboard→Graphの6画面をMac実機で確認し、基本起動とリンクは動作したものの、AE/ESの共通ヘッダーだけCSS非適用、Dashboard/Graphは外側＋内側の重複ヘッダーと指摘した。微修正を繰り返さず、**v0.4.4を親に一括修正・Macで1回だけ最終検収する**ことを決定。

## 根本原因と実施修正
1. 元のv0.4.4 `single_port.py` の `g4-all-header-style` はPython文字列の段階でCSSセレクターに二重波括弧 `{{...}}` を持っていた（formatに渡していない）。ブラウザはセレクター・宣言を正しく解釈できない。生成するAE/ES HTTP応答のCSS波括弧を正規化。元Viewer HTMLは変更しない。元Viewerの版/状態情報を折畳みとして保全。
2. `UI_OVERLAY/shell.html` の既存iframeロードハンドラに、**同一オリジンかつ現在画面がdashboard/graphの場合だけ**内部文書へのCSS追加を実装。内部先頭ヘッダー、Graphの重複統合リンクを表示上隠す。内部Dashboard/Graphデータと元JS・表示の科学的詳細は不変。単独アクセスでは従来の内部ヘッダーが残る。
3. `shell.html` のSHAピンを再算出し、元親ZIP F91-F95・RC8・G4のv0.3基底ZIPは全て不変。LIT-LI CSP `frame-ancestors 'none'` も保持。新名称、正式コピー、6つの共通ナビゲーションを維持。

## 機械検収（実行済）
- 元F91/RC8起動時 `single_port.py --verify-only` PASS。
- 実HTTP 200 7経路と表示契約試験18件PASS：トップ正式コピー、AE/ES共通CSS挿入と有効な波括弧・旧情報の保全、Dashboard/Graphの同一オリジン限定重複非表示、LIT-LI元CSPなど。
- Python構文、ZIP CRC、SHA256 manifest全メンバー PASS。
- 日本語PDFのラスタ化・目視確認PASS。単独HTMLのSVG図版埋め込み・原図SVG保存PASS。
- Headless Chromiumによる実ブラウザ自動スクリーンショットはタイムアウト。Macでの**見た目と選択操作は未検収**。18件は画面の人間検収や科学的正解率を意味しない。

## 配布・保存
`LIT-P4-G4_UI_Final_Batch_Fix_v0.4.5_20261231_PRIVATE.zip`、79,048,322 bytes、SHA256 `cafdb63d10004d53571e95943f45358f36082a8b37efd86e0441ac79433d8619`。
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, file ID `1XfIyOKdBOwXVHv5Z-5-bNhvehbOXtIZk`; upload→materialize→SHA256・bytewise cmp PASS。
成果ZIP：2つの不変親ZIP、実行サーバー、修正済みUIオーバーレイ、HTTP契約テスト、PDF/Markdown、画像内包自己完結型HTML、独立SVG、Run Manifest、SHA一覧。

## 最終Mac 1回検収
既存18816サーバーを終了し、v0.4.5 ZIPを**新しいフォルダ**に展開。SHA検査後 `bash START_G4_SINGLE_PORT.command`。統合トップ `http://127.0.0.1:18816/phase4/launch.html` → LIT-AE → LIT-ES → LIT-LI → Dashboard → Graphを一巡して以下を確認：
- AE/ESヘッダーがLIと同系のダークグリーンの共通スタイル、元Viewerの状態情報は折畳み。
- AE/ES地図・選択操作は引き続き正常。
- Dashboard/Graphは共通シェル内で二重ヘッダーが見えず、検索→関係表示と戻るが正常。
- LIT-LIの既存CSP、評価系列・科学的詳細が正常。
この検収を以て機能統合の技術的終了判断に進める。科学的採用・正式凍結・リリースは別研究責任者ゲート。

Phase3 RC8、正式Knowledge Core・原単位DB、216科学的HOLDは不変。独立常駐Agentの実行ではなく、現行セッションで行った非破壊一括改修である。
