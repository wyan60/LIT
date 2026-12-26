# LIT Knowledge Core — Design_06 v0.1
## 原本版付きIDブリッジ：独立SQLite試作・合成契約検証
2026-12-26｜研究責任者の「次へ」を受け、**既存17テーブルを温存**して最小のブリッジだけを作成。**本番実装・科学的承認はHOLD**。

### 1. 根拠
Design_04 Codex監査の正式保管記録で、Phase3原単位DBに既存の値、計算規則、出典系譜、適用規則、候補取込の更新履歴があることを確認。既存の`update_runs`は原単位更新候補の取込履歴であってA05評価Runではない。過去版と現行版のSHAは異なるため、参照には原本ハッシュが必要である。A05元ZIPの行単位`value_id/rule_id/run_id/set_id`は未検収。

### 2. 今回の最小構成
- `origin_snapshot`：参照対象DBのnamespace・厳密なSHA256・版ラベル・実体確認状態を保持する。
- `id_bridge`：`origin_id + source_table + source_key`から別namespaceのIDへ、根拠・関係・検証状態を保持する。
- `bridge_audit`：対応判断の証拠ハッシュ・監査履歴を付与する。

旧DBへテーブルを追加せず、新規の独立SQLiteにのみ作成する。既存`value_id`、`rule_id`、`source_id`や既存式の複製はしない。

### 3. Fail-closed解決契約
解決可能なのは、対象DB実体をBYTES_VERIFIEDとしたうえで、ID対応が一件だけ存在し、さらに対応自体がLIVE_VERIFIEDのときだけである。出典版不明・ID対応未確認・候補なし・重複候補はHOLD。原本のSHA確認はオペレーター報告やコードの期待値では代用しない。実運用では対象DBを実際に読み、その表にキーがあること、権限・用途・対象年と整合することを別途検証する。

### 4. 合成試験
試作スクリプト `id_bridge.py` と `test_id_bridge.py` を標準Python sqlite3のみで実行。新規DBの上書き拒否、3表生成、原本・対応の未検証拒否、重複・欠番HOLD、外部キー違反拒否、同じ原本ハッシュ重複拒否、SQLite integrity、SHA形式拒否、読取後のSHA不変など **12/12 PASS**。使用したIDは合成サンプルであり、実係数のLIVE_VERIFIEDを意味しない。

### 5. 既存Design_02/03への影響
| 要素 | 方針 |
|---|---|
| 既存Phase3 17テーブル | そのまま使用。移行・上書きなし |
| Design_03 `kc_external_key_bridge` | 今回の独立3表へ整理・検証してから採否判定。二重実装しない |
| Design_02 7表案 | 今回は実装しない。外部Watch/Triggerは次の個別検収 |
| `calculation_rules`と`applicability_rules` | 原本で利用。関数型原単位の新モデルだけ別拡張を検討 |
| `update_runs` | 候補取込Runとして温存。A05評価Run IDに流用しない |
| Master Catalog | 物理所在と資産版を管理。ブリッジが意味的参照を管理 |

### 6. 未検証・次ゲート
1. 現行Phase3原本SHA `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85` を基準版として正式指定するか：研究責任者判断HOLD。
2. 実SQLiteキー、既存45係数値、既存18計算規則、出典の行単位連結を**この試作ブリッジ**から実際に照会して検証：HOLD。
3. A05元ZIPの直接取得と評価行の`value_id/rule_id/run_id/set_id`証明：HOLD。
4. 実データを利用したモデル計算、外部監視、正式採用、Viewerへの接続：未着手。

**検収境界：独立した試作と合成契約PASS。本番接続は停止。**