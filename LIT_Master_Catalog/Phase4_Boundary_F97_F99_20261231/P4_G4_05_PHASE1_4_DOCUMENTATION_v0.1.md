# G4-05 — Phase1–4総合技術報告・ユーザーズガイド・主要資産索引

2026-12-31 / DOCUMENTATION_DRAFT_v0.1 / NON-DESTRUCTIVE / DRIVE_BYTE_READBACK_PASS / SCIENCE_AND_FORMAL_RELEASE_HOLD

## 成果
研究責任者指示「G4-05を先に実施：資産登録、総合技術報告（Phase1–4まで）、ユーザーズガイド」に基づくG4-05文書成果。次の3点をまとめて作成した。

1. **Phase1–4総合技術報告**：11頁PDFと全図版内包HTML。Phase1 GEE Beta、Phase2 Mac研究版、Phase3 LIT-AE/LIT-ES RC8凍結、Phase4 Regional/Local/Global Intelligence・G1/G2/G3/G4の系譜を整理。工程別の技術的PASSと科学的HOLDを明確に区別。
2. **Spatial Intelligence Workbenchユーザーズガイド**：9頁PDF＋自己完結型HTML。対象は現行研究用派生版G4 v0.4.5、ポート18816の起動手順、6画面の操作、ヘッダー・戻り経路、Graph検索、READ ONLY/HOLD/NULLの解釈、トラブル時対応を掲載。
3. **横断資産索引・残ゲート台帳**：`CROSS_PHASE_ASSET_INDEX.csv`（Phase1–4の**選択した代表資産16件**）、`REMAINING_GATES.csv`（8件）、出典リンク一覧。これらは既存ASSET/LOCATION/DATASET/REFERENCE登録簿の置換・全数監査を意図しない。

## 図版と検証
研究責任者から提供されたMac画面（Workbench Top、LIT-AE、LIT-ES、LIT-LI、Dashboard、Knowledge Graph）6点を収録。HTMLではPNG6点をdata URIで直接埋め込み、編集・監査用のPNG原図とarchitecture.svgを別添。埋め込んだPNGのSHA256は原図と一致。
PDFは11頁＋9頁、WeasyPrintで生成しPyMuPDFでレンダリング検査済み。技術報告の画面画像中心の3頁はPDFテキスト量が少ないが、画像ページであり欠頁ではない。その他の本文は検索可能。両HTMLは単体で表示可能な図版内包構造。
ZIPメンバー19件、内部各ファイルSHA256とZIP CRC PASS。

## 保存
`LIT-P4-G4-05_Documentation_v0.1_20261231_PRIVATE.zip`, **19,096,681 bytes**, SHA256 **fb6b3b6da5d87f7f15335502b413d38cf62769e7662e13394686efbc6c6117c2**。
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/` file id `1yMx42_KDhHqi7cHZjk_ZhTS28CmoUrwq`。Driveアップロード→ファイル実体再取得→実バイト同一・SHA256一致PASS。
全画面のPRIVATEスクリーンショット、GIS原数値を含むZIPは非公開Driveに保持し、GitHubへは公開可能なサマリーのみ登録する。

## 正確性の境界
- Phase1・Phase2の全ZIP・全ファイルの新規バイトSHA検査はこの工程で行っていない。正式所在と承認状態はMaster Catalog先行記録から参照。
- Phase3は2026-12-29開発凍結・Macユーザー受入だが、未承認係数、AE–ES科学的意味、正式Web公開と同一視しない。
- P4-G2は35技術試験PASSでも、実外部Web取得の自律連続運用と独立精度評価は未完。
- P4-G3のPR04額は屋根投影代理面積×候補原単位の診断値であり、実生産額ではない。施設単位の生産実績評価は**対象外**。
- P4-G4 v0.4.5の18 HTTP/表示契約試験と、研究責任者の6画面Mac表示記録は区別。最終正式技術凍結・公開は研究責任者判断ゲート。
- **216科学的HOLD維持、RC8・正式Knowledge Core・原単位DB無変更。**

## 次の受入
G4-05の文書はDRAFT v0.1。ユーザーズガイドの実Mac手順と正式表示名称を研究責任者が読み、文書として受入後に文書版を固定する。G4-01〜04の残GUIの正式検収やG4-06の技術的終了判断は、本書の作成をもって自動PASSにしない。

Sources: [Master Catalog](https://github.com/wyan60/LIT/tree/main/LIT_Master_Catalog), [Phase3 Freeze](https://github.com/wyan60/LIT/blob/main/LIT_Master_Catalog/Phase3_Closeout_20261228/Development_Freeze_20261229/FREEZE_STATUS_AND_DECISIONS.md), [G2 Closeout](P4_G2_FINAL_TECHNICAL_CLOSEOUT_v1.0.md), [G3 Closeout](P4_G3_FINAL_TECHNICAL_CLOSEOUT_v1.0.md), [G4 v0.4.5](P4_G4_FINAL_UI_BATCH_FIX_v0.4.5.md).
