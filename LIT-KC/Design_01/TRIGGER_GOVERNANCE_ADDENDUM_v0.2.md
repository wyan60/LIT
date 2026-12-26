# LIT-KC Design_01 補遺 v0.2：Owner / External / System Trigger と権限・実行分離

2026-12-26｜研究責任者が二系統のトリガー区別と正式設計補遺を承認｜設計案・実装HOLD

## 研究判断
変更トリガーをオーナーの意図的更新（OWNER）、外部出典・統計・観測・制度の変化の検知（EXTERNAL）、内部検証・障害（SYSTEM）に分ける。**変更を検知したことは、原単位の採用や正式再計算の承認ではない。** v0.1の変更種別・増分計算規則を保存し、その上に発生源と実行権限を追加する。

## 三系統
| source | 例 | 初動 | 原則 |
|---|---|---|---|
| OWNER | 式改訂、係数・適用景観変更、Viewerシナリオ | 権限・適用範囲確認 | 診断と正式採用を分離 |
| EXTERNAL | NID出典、統計公表、衛星観測、制度改正 | 出典・公表日・版・差分検証 | 検知のみで正式値を変更しない |
| SYSTEM | SHA不一致、依存・計算エラー、検収失敗 | 隔離・原因分析・影響確認 | 自動修正・自動採用しない |

## イベントとアクションを別軸で管理
`DETECT → REVIEW → PLAN → RECOMPUTE_DIAGNOSTIC(optional) → ADOPT → PUBLISH`。採用・正式反映・公開には研究責任者の承認と回帰検証が必要。出典改訂が書誌情報だけなら、数値再計算を行わない。

## External Source Watch Registry
`source_watch_id, source_id, official_url, data_family, relevant_indicator_ids, expected_frequency, checked_at, published_at, source_version, evidence_sha256, terms_status, change_type, candidate_status, reviewer_decision_id`。

監視対象登録と自動巡回の起動は別。外部出典を取得できない・適用範囲が不一致ならHOLD。監視Agentに研究判断権限は与えない。

## 増分再計算
同じ出典版・SHAであれば重複通知を除外。変わった入力に依存する式・景観・セルだけ影響分析し、REUSE / DIAGNOSTIC / HOLDに振り分ける。Z03境界のみ変更なら既存セル結果の再集計を基本とする。

## 系譜
`OwnerRequest / SourceWatch / SystemAlert → TriggerEvent → EvidenceReview → ImpactPlan → DiagnosticRun → DirectorDecision → ApprovedRun → ViewerPublication`。
イベントID、EvidenceID、計画ID、RunID、判断IDを保存。研究改善の循環と単一Runの計算依存を区別する。

## 既存資産と科学的判定
旧Design_01 v0.1の原本は変更しない。R06の合成増分試験の結果を再利用するが、実データ連結・元Mac SQLite・A05行単位lineage・本番Viewer統合はHOLD。EN01やEC01価格面も不変。

## 次ゲート
発生源区分と権限分離の設計原則は承認。具体スキーマ・外部監視の実動作・実データ増分計算は未実装。研究責任者による設計検収を経て次工程へ進む。

元設計：[Design_01 v0.1](TECHNICAL_DESIGN.md)。
