# LIT C9 — 正式SQLite読取専用・原単位/知識の実データ接続技術報告
2026-12-28 / C8.1 v0.1r2からの非破壊派生版 / G2科学認証と独立

## 研究目的・位置づけ
C8.1で検収された原単位45値・12指標、36評価系列、Phase2景観候補76組の固定公開カタログと動的Knowledge Graphを保持し、Macの正式Phase3 SQLiteから指標→定義→値・式・適用条件→来歴・観測・出典を実キーで辿る。表示は両Explorer共通。旧A05の歴史的Run値と科学的採用は別ゲート。

## 実体・入力・整合条件
- 親：C8.1最終ZIP。GIS、MapLibre、M01〜M06、M04、Viewerの元コードはバイト同一。
- Phase3物理DB: `~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite`、登録SHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。
- Phase2参照DB: `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`、登録SHA256 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。
- 原本をZIPに含めずコピー・更新しない。Python URI `mode=ro&immutable=1`、query_only、quick_check、外部キー確認、前後SHA一致、WAL/SHM不在が必要。原本版が変わればfail-closed。

## 実装
1. `START_LIT_VIEWER.sh` は、HTTPサーバー起動前に `kc_adapter/c9_connect.py` を自動実行。Macの既知の原本所在を直接検証。Phase3一致時のみC7既存 `readonly_bridge.py` から `verified_snapshot.json` を生成する。Phase2が一致した場合は物理的読取状態だけ記録し、意味的ID関係は0件のまま。
2. 起動前に古い派生snapshotをWeb配信領域外の `~/.local/share/LIT/C9_snapshots_HOLD/` へ隔離し、前回の成功を今回の成功と誤認しない。接続失敗でも公開台帳Viewerは起動する。C9接続レシートはViewer派生出力内、科学的なPASSの宣言には使用しない。
3. `c9_deep_view.js` を原単位管理とKnowledge Explorerへ組込み、C8の選択指標／系列→既存Phase3 item_id を通じて、**原本DB内部の既存ID**を表示。`coefficient_values`、`calculation_rules`、`applicability_rules`、`coefficient_lineage`、`source_observations`、`source_artifacts`、`data_sources` のレコードをクリックして原本列と参照先を閲覧できる。
4. 36系列の個別実Runへの直接結合は未立証。指標に属する登録値の列挙は「当該評価系列に歴史的に適用されたValue」を意味しない。Z03 Contextは表示・選択だけで、地域別係数の自動適用は行わない。

## 検証結果と限界
- 合成SQLite9表のFKに基づく実リンク経路を確認。異版SHAを拒否、WAL時拒否、合成DBのSHA事前事後一致。合成データ `TEST_ONLY` はViewer正式版として受入しない。
- Chromiumで両Explorerのtest-only snapshot拒否、認証済み形式を模した合成fixtureで系列・指標選択→Value/Rule/観測/出典ノード参照、JSエラー0を確認。**模擬表示PASSであってMac原本JOIN PASSではない**。
- 親C8.1と比較し、既存差分3ファイル（起動script＋Explorer HTML2件）、追加2点の接続コードと変更記録のみ。GIS/M01〜M06/M04/既存C8.1 dynamic graph/APIは無改変。
- Mac原本2件は当実行環境に無いため、正式DBの**直接実行はACCESS_HOLD**。Macで起動スクリプトを走らせると自動照合する。成功時の接続レシートで実体・行数・SHAを検収する。

## 科学的留保と検収
原単位研究候補38件/歴史参照7件の科学的正式採用は0。Phase2↔Phase3意味的関連76組は参考候補であって確定DB間結合0件。NDVI ~ PC2+PC5+PC10は中間解釈でありEN01炭素最終モデルではない。旧A05行単位Value/Rule/RunはHOLD。原本変更、正式Viewerへのマージ・正式公開は研究責任者判断待ち。

## 再現方法
C9 ZIPを展開したトップで `bash START_LIT_VIEWER.sh`。起動ログ `C9 SQLite: PASS_PHYSICAL_READONLY`、Viewer内 `C9正式SQLiteからの読取専用来歴` の登録レコードを確認。接続失敗でもC8.1公開カタログを操作可能、Mac原本への書込なし。
