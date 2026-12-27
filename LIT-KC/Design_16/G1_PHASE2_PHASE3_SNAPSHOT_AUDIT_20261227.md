# LIT Provenance G1 — Phase2/Phase3原本と係数DB版差の実体監査
2026-12-27｜**Phase3旧/現行DBの直接照合PASS、Phase2正本SQLiteの実体読取HOLD**

## Phase3の重要な発見
既存Private Libraryの正式リリースZIP `LIT-ES_v1.0-rc1.zip` を直接取得し、同じZIPに含まれる以下2つのSQLiteを、読取専用 `mode=ro&immutable=1` で直接比較した。

| 判定 | 旧版 | 現行 |
|---|---|---|
| ZIP内ファイル | `knowledge/snapshots/ES-K14_before_v02.sqlite` | `knowledge/lit_coefficient_registry_v02.sqlite` |
| サイズ | 462,848 bytes | 528,384 bytes |
| SHA256 | `a0dc51193d8f7eef765ca186dd25304c9d323a7882ed0f2120e56bfcea291db5` | `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85` |
| SQLite `quick_check`・FK | ok／0 | ok／0 |
| テーブル | 17 | 17 |
| 同名表DDL | 17/17一致 | 17/17一致 |
| テーブル総行数 | 993 | 1,229 |
| 登録係数値 | 40 | 45 |
| 計算規則 | 15 | 18 |
| 適用条件 | 20 | 56 |
| 係数セット | 6 | 12 |
| 出典資料 | 16原典ファイル→詳細CSV参照 | 23原典ファイル |

**12月20日記録のSHAは同リリースZIPに保存された旧K14_before_v02の実体と一致し、12月26日記録のSHAは現行v02の実体と一致した。** これまで残っていた異なるSHAの原因は、少なくとも旧・新の保全されたデータベース版の違いとして特定できた。全更新イベント/判断の中間来歴まで完全検証したことにはならない。

17表のうち`coefficient_definitions`、`evaluation_items`、`registry_metadata`は同内容。その他14表は内容に差分。全テーブルの列構造・件数とレコードSHAのマルチセット照合を`PHASE3_SNAPSHOT_TABLE_DIFF.csv`に収録。増分を独立の科学的採用と混同しない。原本への書込みなし。

## Phase2の探索
Master Catalog記載のMac正本：`~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`。既往のMac監査記録では6テーブル、SHA `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`、SQLite検査PASS。ただし今回の検索で取得した`LIT_Phase2_ENV-07c1_Review_and_Evidence_v1.0.zip`は辞書CSVと監査ログ等のみで、**SQLite正本のバイト列を含まない**。直接検証はHOLD。未アクセスと不存在を混同しない。

## 検収結果
- G1 Phase3：**旧版・現行版実体のSHA、SQLite整合・17表構造・全表レコード差分の監査PASS**。
- G1 Phase2：**既往ログの存在確認のみ／原本実体の直接照合HOLD**。
- 影響：shadow modeの外部Provenance Registry案は継続提案。本番のKnowledge Core移行、Mac実機バックアップ・復元、G2実行主体認証、G3科学的採否、G4 Viewerは未承認。
- G2-04 `NDVI=f(PC2,PC5,PC10)`はNDVI中間候補モデル。EN02の炭素フローの正式直接式と誤認しない。
- **既存Phase2/3 DB、A05、GIS、Viewerは無変更**。研究責任者検収で停止。

完全版PDF/HTML/CSV・JSON/再現コード・Manifest・SHAはGoogle Drive `GeoAI Platform/C_series/LIT開発/LIT_KC_Provenance_G1_20261227` に保存。ZIP 6/6 CRC PASS、ZIP/PDF/HTMLを再取得SHA256一致。