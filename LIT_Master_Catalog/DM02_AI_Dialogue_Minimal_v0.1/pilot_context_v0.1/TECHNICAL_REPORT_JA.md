# DM02-5 Pilot A｜既存Viewer選択状態からAI対話Contextへの最小接続 v0.1
2026-12-22 — 非破壊の開発試作

## 実コード調査
Phase2のGitHub実装 `LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh` 内：
- `src/grid.js` の `cellAt(meta,view,lng,lat)` はEPSG:4326→UTMの変換後、row/colを決定し、14属性を`hit.attrs`として返す。クリック処理はmain.jsの`map.on("click",... select(hit))`。
- `src/main.js` の選択状態は`selected`（Local UI状態）。詳細欄には景観3段階とZ01/Z03を表示する。
- `ENV-07c5_Data_Knowledge_Integration_v1.0.sh` は`metric_validation`・`query_rule`をSQLiteに持ち、`PROFILE_MEAN_V01` のみ許可された指標とZ00/Z03、分類に制限。任意の生成SQLを許可しない。
- `ENV-07c1_Knowledge_Registry_Migration_v1.0.sh` は30分類・85指標・1275未検証候補をSQLiteに管理。研究知識Claimの承認・永続化APIは現行機能として確認できない。

## 今回の追加コード
- [dialogue_context.mjs](dialogue_context.mjs)：セルの選択情報を、版・空間単位・参考時点・分類コードを伴う小さなJSONに変換。無効セルを明示して停止し、不要な属性をAIへ丸ごと渡さない。
- [test_dialogue_context.mjs](test_dialogue_context.mjs)：有効/無効選択、分類値・座標範囲、未承認の知識下書きの検査。
- **保存は常に未承認draft**：`prepareResearchNote`は`persist:false`で返すだけでDBには書かない。

## 将来の組込位置（実装未実施）
Phase2既存Viewerのクリックハンドラで`contextFromCell(hit, options)`を呼び、ユーザーが質問する際にこのContextを薄いAdapterへ渡す。ただし、承認済みViewerのコードを直接改変するのではなく別版で統合する。KnowledgeとMethodの検索API・AIサービス・本番認証・科学的説明生成は未接続。

## 制限・追加受入
- 現在の検証は独立関数レベル。既存Macリリース/実ブラウザへの実装、実データ照合、AIモデル実接続、DB書込み、GEE実体確認は行わない。
- 施設農業などの用途や生産機能は分類コードから自動的に推定しない。解釈には既存知識、土地利用/施設候補と証拠が必要。
- `row/col`はサイト/格子版と必ず組で扱う。Z03地域境界ベクターと格子所属の違いを維持。
- 次は既存の安全な指標検索機能を単独adapterとして使用可能か検証し、地図→根拠検索→結果→人間の保存を1事例で確認する。

## 参照元
- [Phase2 Viewer generator](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07f1_MapLibre_Full_Grid_Viewer_v1.1.sh)
- [Phase2 Knowledge Integration](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts/LIT_ENV-07c5_Data_Knowledge_Integration_v1.0.sh)
- [DM02-5 設計仕様](../TECHNICAL_REPORT_JA.md)
