# LIT Knowledge Core Design_02 v0.1
## External Source Watch × Dependency Graph × Incremental Run：スキーマ・契約設計

2026-12-26｜研究責任者検収前の設計案｜既存原本・Viewer・原単位DB無変更

### 0. 結論
既存の連結関係を継承し、外部出典改訂の「発見→候補化→適用審査→影響範囲の判定→診断計算→研究責任者採否→正式反映」を、版と権限により分離する。**外部情報更新では公式成果を自動再計算・置換しない。** OWNER/EXTERNAL/SYSTEMという発生源と、DATA_VERSION_CHANGED等の変更種別を別列に置く。

### 1. 根拠と再利用
- Design_01 v0.1：9種類の変更イベント・最小再計算／再集計／REUSE／HOLD。
- Design_01 v0.2：OWNER、EXTERNAL、SYSTEMの発生源と承認ゲート。
- ES原単位カタログ：指標12、DB登録値45、K18u候補249、地域移転プロファイル12。
- 既存正式DBの関係：evaluation_items→coefficient_definitions→coefficient_values/calculation_rules→coefficient_lineage→source_observations→source_artifacts→data_sources、およびapplicability_rules。
- R06合成増分契約は再利用可能。ただしMac原SQLite現物とA05行ごとのvalue_id/rule_id/run_id及び実GIS差分・本番Viewer接続は未検証。

### 2. 新規レジストリの最小案（既存DBにはまだ作らない）
| テーブル | 役割 | 主キー／連結 |
|---|---|---|
| external_source_watch | 公式出典の監視設定。登録と有効化を分離 | watch_id / source_id |
| source_revision_candidate | 版、発行日、取得時刻、ハッシュ、変更分類、証拠 | revision_id / watch_id |
| kc_trigger_event | 発生源・変更種別・空間範囲・イベント履歴 | event_id / revision_id |
| kc_dependency_edge | 入力・式・値・セル評価・集計の有向依存 | edge_id / parent/child |
| kc_impact_plan | 差分波及、再利用範囲、診断計算可否、HOLD | plan_id / event_id |
| kc_decision | 採用・不採用・診断承認の判断 | decision_id / plan_id |
| kc_run_request | 診断／正式Runを分け、承認IDを必要とする | run_request_id / plan_id/decision_id |

SQL全体は `PROPOSED_SCHEMA.sql`。**ソース資料は `data_sources.source_id`、指標は `evaluation_items.item_id` に対する論理的リンクとし、元Mac DBとの外部キー整合は現物検査後に確定する。** SQLiteを既存マスターに直接ALTERしない。

### 3. 外部更新例：NID改訂
1. `external_source_watch`で出典を登録するが、`watch_enabled=0`を既定とする（自動巡回未開始）。
2. 公表日・旧新版・ハッシュを照合し、`METADATA_ONLY/NUMERIC/METHOD/SCOPE/UNKNOWN`に分類する。
3. 原単位の適用範囲・年次・権利を審査し、実際に依存する係数・指標だけImpact Planに含める。
4. `METADATA_ONLY`は再計算不要。`NUMERIC/METHOD`でも未承認なら候補登録・HOLD。
5. 研究責任者が診断Runを承認した場合だけ、影響領域に対して候補計算する。正式採用・Viewer反映は別判断とする。

### 4. トリガー別実行境界
| トリガー | 自動実行可能 | 明示承認が必要 |
|---|---|---|
| OWNER | 権限確認・影響分析・検証済みRun再利用 | 原本変更、正式評価採用 |
| EXTERNAL | 監視対象が明示的に有効化された場合の取得と更新差分照合 | 式の切替・診断Run起動・正式採用 |
| SYSTEM | 異常検知・通知・安全な隔離・影響分析 | 原本の修復・公開置換 |

### 5. 増分実行・依存関係の規則
- 空間差分を表す `footprint_ref`、CRS、格子ID、対象景観、式/パラメータ版、入力SHA、Run/環境を計算フィンガープリントに含める。
- `kc_dependency_edge`の有向グラフを探索して影響ノードを抽出し、計算グラフの閉路を拒否する（**この閉路検査はSQLだけで保証しない。実行計画エンジン側の検証事項**）。
- Z03境界のみ改訂：セル原単位・セル評価の再計算を避け、地域集計に限定。ただしマスク・分母変更なら再判定。
- EC01：路線価由来の既存相対価格面をREUSEし、地価回帰は行わない。
- EN01：G2-04のNDVI説明回帰を炭素原単位に転用しない。
- 監視イベントの重複は、source_id + source_version + sha256で除去。ただし外部に版がない場合は、欠測NULLの扱いを別途設計する。

### 6. 合成契約テストと限界
実マスターとは別の**メモリ内SQLiteだけ**で、7テーブルの作成、外部トリガーのrevision参照必須、重複版の拒否、正式Runのdecision参照必須、メタデータ更新で再計算なし、PRAGMA integrity_checkの6点を検査した。すべてPASS。
**ただし、承認IDの存在は正式採用を意味しない。** 決定状態がADOPTか、権限者が誰か、モデル適用・既存系譜の完全性、閉路検査、実地理差分、端点間のRun再現性は未実装・未検証。

### 7. 次の検収ゲート
設計レビューを研究責任者が行う。実マスターSQLiteの読取専用スキーマ・SHA照合後に、既存キーへ追加できるかを判定する。External Source Watchの自動巡回設定、正式係数の採用、本番計算・Viewer統合は別工程であり、**現段階では起動しない**。

### 8. 関連資料
- [Design_01 v0.1](../Design_01/TECHNICAL_DESIGN.md)
- [Design_01 v0.2](../Design_01/TRIGGER_GOVERNANCE_ADDENDUM_v0.2.md)
- [原単位DB系譜](../../LIT_Phase3_ES/evidence_catalog/README.md)
- [G2-04閉鎖記録](../../LIT-VALID/G2-04/G2-04_CLOSEOUT_DECISION_v1.0_20261226.md)
