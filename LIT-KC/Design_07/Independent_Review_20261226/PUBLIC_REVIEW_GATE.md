# LIT-KC Design_07：実原本ID照合 独立検収記録 v1.0
2026-12-26｜資産 ID: LIT-KC-DESIGN-07-REVIEW-001

## 総合判定
**梱包・独立SQLiteの技術検収 PASS（30/30）**。原本版のID存在確認としての証拠を受領・回読した。科学的なモデル連結／A05の評価行 `value_id / rule_id / run_id / set_id`／正式採用は **HOLD_RESEARCH_DIRECTOR**。

## 検証方法
ユーザーが提供した ZIP とマニフェストを独立に読み、全12構成員のファイル名・サイズ・SHA-256・CRC32、ZIP全体のSHA-256とCRCを照合。ZIP内の独立SQLiteをメモリに展開し、SQLite `integrity_check`、`foreign_key_check`、ID重複・孤児ID・意味状態、原本版と数量を検証。Macの原本SQLiteはこの独立検収では再アクセスしていない。原本SHA不変はMac側Codexの検証ログによる。

## 件数
| 発生元 | テーブル数 | 照合ID数 | SHA-256先頭8桁 |
| --- | ---: | ---: | --- |
| Phase2 | 6 | 120 | `6cb1ad47` |
| Phase3 | 17 | 427 | `a9c5c3e2` |
| 合計 | — | **547** | — |

**照合したIDを含む独立SQLite** の表は `source_snapshot`（2件）、`source_identity`（547件）、`audit_issue`（0件）。547件の `semantic_status` はすべて `IDENTITY_ONLY`。原単位の意味的関係や計算依存を検証済みとはしない。

## 検証結果
- ZIP：12/12構成員のbytes・SHA256・CRC32とZIP全体のSHA/CRCが一致。
- 独立SQLite：`integrity_check=ok`、外部キー違反0、孤児ID0、重複ID0、問題行0。
- 報告上のPhase2 120、Phase3 427が実SQLiteの名前空間別件数と一致。`IDENTITY_ONLY`を維持。
- Mac実体2原本のSHA不変、対象IDの原本集合との一致はCodex側の監査ログにより報告されており、本検収環境でMac原本の再取得はしていない。
- ZIP自体は `PRIVATE_RESEARCH_DIRECTOR_REVIEW`。独立SQLiteには原本IDが含まれるため非公開。GitHubには概要と技術ゲートだけ掲載。

## 設計判断（提案）
**現行Phase2/3のDBを改変せず、Design_07の版付きID存在参照を以後の外部モデル連結の基礎契約として採用候補にする。** `IDENTITY_ONLY`から意味的連結へ自動昇格させない。既存の`update_runs`は係数候補取込Runであり、A05評価Runへ流用しない。

## 検収ゲート
技術的ID参照契約 PASS。原本の正式基準版採用、モデル間意味論、A05行系譜・科学的承認・Viewer本番接続は HOLD。研究責任者の判断前に実装を継続しない。
