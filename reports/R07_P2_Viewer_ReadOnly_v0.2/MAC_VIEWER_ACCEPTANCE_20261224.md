# R07-P2 v0.2 Mac実機一括検収記録
2026-12-24 JST | 資産ID: `LIT-P3-R07-P2-001`

## 判定
**研究責任者による独立Private Viewer v0.2 の操作・表示の限定技術ACCEPT（5/5 PASS）**。

## 検収証拠と範囲
研究責任者が「R07-P2 v0.2のViewer一括検収5項目をすべて確認しました」とチャットで明示。先に提示した5項目のチェックリストへの一括回答。操作スクリーンショット・Consoleログ・個別日時は今回未提出。これは**研究責任者申告による実機受入**であり、AIによる独立ブラウザ再実行PASSではない。

| 項目 | 研究責任者判定 |
|---|---|
| 地図クリックによるZ03プロフィール表示 | PASS |
| GH50/GH75切替と景観構成への反映 | PASS |
| Z03-3直接選択の空領域表示 | PASS |
| A05のNULL・NOT_APPROVEDの正しい表示 | PASS |
| 既存レイヤ管理・地図操作・A05パネルの正常動作 | PASS |

## 技術的な前提と保存
対象はPrivate Library `/LIT_R07_Private/Prototypes/LIT-P3-R07-P2-001_v0.2_20261224_PRIVATE.zip`、6,724,655 bytes、SHA-256 `a9422bdcd06f40a2d6cad0aabbd521ef95f224bd537d6506e0f58d7e73d83fd8`（作成時現物照合済み）。既往の静的14/14、Node試験4/4、構文2/2、ZIP Manifest134/134、Library再取得一致の証跡を保持。32 Z03、ES16 1,024構成、A05 864行、NULL301、全行NOT_APPROVED。不変のPrivate payloadを再計算・再公開しない。

## 境界・残課題
- **ACCEPT**: 独立試作 v0.2 のMacブラウザ実操作・表示の5チェック。
- **HOLD**: 正式LIT Viewerへの統合・本番公開、評価係数とA05の科学的妥当性、最終値の `value_id/rule_id/run_id` 直接系譜、任意ポリゴン集計、新規評価計算。
- 研究責任者が後続工程を別途指示するまで、旧正式Viewer・P1/A05・係数DBは不変。
- 記録媒体：本検収申告（チャット）、[工程Issue #22](https://github.com/wyan60/LIT/issues/22)、既存[技術報告](TECHNICAL_REPORT_JA.html)。この受入記録は既往の実装証跡を代替しない。

![R07-P2 一括検収の判定範囲](P2_ACCEPTANCE_SCOPE.svg)
