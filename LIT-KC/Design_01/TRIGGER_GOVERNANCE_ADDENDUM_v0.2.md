# LIT-KC Design_01 補遺 v0.2：Owner / External / System Trigger と権限・実行分離

2026-12-26｜研究責任者が二系統のトリガー区別と正式設計補遺を承認｜設計案・実装HOLD

## 1. 研究判断
変更トリガーを、オーナーによる意図的な更新と、外界における出典・統計・観測・制度等の変化の検知に分ける。さらに内部実行結果・検証エラーをSYSTEMに分ける。**イベントを検知したことは、原単位の採用や正式再計算を承認したことではない。**

この補遺は既存 [Design_01 v0.1](TECHNICAL_DESIGN.md) の変更イベントと増分再計算規則を廃棄せず、イベントの発生主体・信頼性検証・権限・採用ゲートを追加する。

## 2. トリガーの発生源
| source | 具体例 | 初動 | 許可する自動化 | 停止条件 |
|---|---|---|---|---|
| OWNER | 原単位式・パラメータ改訂、適用景観の指定、研究目的とシナリオ変更 | 指示範囲と権限確認 | 影響分析・承認された契約内の診断Run | 正式値反映、非可逆変更は別ゲート |
| EXTERNAL | NID原典改訂、国勢調査・農業統計公表、衛星観測更新、制度改正 | 取得元・版・公表日・変更内容の検証 | 発見・差分解析・候補登録・影響の予測 | 未検証情報の自動採用・正式結果置換 |
| SYSTEM | 依存先SHA差異、入力形式不整合、計算失敗、品質検査の不合格 | 失敗や不整合を隔離し原因特定 | 警告・変更影響解析・安全な再試行案 | 自動で既存結果を書き換えない |

## 3. 検知後の共通アクションと権限
1. `DETECT`：新イベントを記録。外界トリガーは原典・観測の取得方法、公開日、版・チェックサムを記録。
2. `REVIEW`：旧版との差、出典の信頼性、適用条件（地域・時点・単位・分母）、指標と式の依存関係を分析。
3. `PLAN`：影響モデル・対象空間・再計算必要部分、REUSE、HOLD、計算コスト、再現可能性を計画。
4. `RECOMPUTE_DIAGNOSTIC`：条件を満たした場合にのみ別Runで診断的差分計算。外界検知だけでは強制起動しない。
5. `ADOPT`：研究責任者の明示承認で正式モデル・係数・結果に採用。旧版を保存。
6. `PUBLISH`：権利・科学的承認・Viewer回帰検証を経て公開版へ反映。

`TRIGGER_SOURCE` は「誰／何が変化を発生させたか」、`ACTION_PERMISSION` は「何を実行してよいか」を表す独立軸とする。監視Agent・出典更新は判断主体に昇格しない。

## 4. 外部監視レジストリ案
`source_watch_id, source_id, official_url, data_family, relevant_indicator_ids, expected_frequency, checked_at, published_at, source_version, evidence_sha256, terms_status, change_type, candidate_status, reviewer_decision_id`

監視対象の登録と定期巡回の起動は別に管理する。出典更新が値・式に影響せず、単に書誌情報が変わる場合は**メタデータのみ更新**する。対象データ自体が変わっても、有効期間や地域が現行用途に一致しない場合は数値再計算をHOLDにできる。

## 5. 既存v0.1トリガーとの対応
| Design_01 v0.1 の例 | source | 通常の動作 |
|---|---|---|
| 式・パラメータ改訂 | OWNER | 影響解析 → 承認済み条件で限定診断 |
| Viewerシナリオ操作 | OWNER | 一時Runのみ；正式値不変 |
| NID・外部統計の新版 | EXTERNAL | 更新候補登録 → 適用審査 → 採否判断 |
| NDVI観測データの新規公表 | EXTERNAL または OWNER | 取得・整合確認 → 影響部分のみ再計算計画 |
| SHA不一致・計算失敗 | SYSTEM | HOLD・警告・原因記録 |
| 科学的な採用・棄却 | OWNER | Decision Record更新、必要時に限定再計算 |
| 境界やZ03の改訂 | OWNER または EXTERNAL | 変更した空間単位だけ再集計を検討 |

**sourceとevent kindは別列**とする。例えば新しいNDVIをOwnerが登録するケースと、外部公開をAgentが検知するケースは、データ内容が同じでも承認経路が異なる。

## 6. イベントから正式結果までの系譜
`SourceWatch / OwnerRequest / SystemAlert → TriggerEvent → EvidenceReview → ImpactPlan → DiagnosticRun (optional) → DirectorDecision → ApprovedRun → ViewerPublication`

各矢印は`source_event_id`, `evidence_id`, `plan_id`, `run_id`, `decision_id` で追跡。改訂の「研究循環」は履歴として保存し、一回の数値計算の依存グラフは原則非循環とする。

## 7. 次の実装契約・検証例
- 同じ外部ソースの重複通知をidempotentに処理し、差がない場合は再計算しない。
- 元の出典とのチェックサム・版・利用許諾を確認できなければHOLD。
- 新しいNID出典を検知しても現行EN01の値を変更しない。
- Ownerのシナリオ操作では、対象領域と指標だけ一時Runを生成し、元の値・式・データを維持する。
- SYSTEMの異常は自動的な正式採用や公開を引き起こさない。
- すべてのトリガーについて、影響対象外セルと既存検証済み計算をREUSEする。

## 8. 範囲・検収状態
設計方針の承認：**Owner / External / System の分類と実行権限分離の原則を採用**。具体スキーマ・定期巡検の設置・外部API接続・実データ再計算・科学的係数採用は**未実装／HOLD**。既存Knowledge CoreのSQLite、EN01、地価代理面、Viewerはいずれも変更しない。

参照：LIT Master Catalog、Design_01 v0.1、R06合成増分再計算契約、G2-04閉鎖記録。
