# R07-L3 Layer Auto-Discovery v0.1 — 技術検証・工程限定成果
2026-12-24 JST | Issue #7 | **PARTIAL_IMPLEMENTATION_PASS / DIRECTOR_GATE / NO_NEXT_STAGE**

## 目的と実施
LIT-ES v0.9の固定された15ラスタ＋道路ベクトル1種類のメニューを、レイヤ登録情報・表示実体・SHA・権限を照合するローカル研究用deployable manifest経由の動的生成へ変更した。正式なMapLibre/景観/ES評価/地価GIS成果は変更しない。Viewer派生版の実コード、generator、入力manifest、テストコードとログは**非公開Libraryの単一ZIP**に収録。

- 入力ZIP `LIT-P6-MAP-LAYERS-001_v0.9_20261224_PRIVATE.zip`: SHA256 `bc35b41bb8a1b4add19fb065f0df49c049587ce0ae5ad61dac20f4fc02cf934e`、ZIP CRC PASS。
- Layer Registry GitHub `LAYER_REGISTER_v0.3.csv`：Git blob `1c0fc399ea451089ed5ef0f206c90118a19c431b`、45行、14列をコネクタで読取確認。ただし**CSV原バイトは試験環境へ未回収**。今回の実装実行は原ファイルの４列×45行の照合済み投影を入力に用い、完全入力試験はHOLDとした。
- 出力ZIP `LIT-P6-MAP-AUTO-001_v0.1_20261224_PRIVATE.zip`: SHA256 `aed01aa25beb7aae5e305af763d5e7a709b7c2565949e06bb8bcbf074733c7ea`、6,709,869 bytes、135 ZIP members、内部SHA/CRC PASS、Private Library再読byte一致PASS。
- 非公開保管先: `/LIT_R07_Private/Prototypes/LIT-P6-MAP-AUTO-001_v0.1_20261224_PRIVATE.zip`。
- 元v0.9に存在したAE/ES GIS/評価**データ76ファイルは全数SHA不変**。変更したのは新規コード・UI・report/manifestのみ。

## 動的生成と権限
Python `generate_manifest.py` はソース台帳・既存表示記述・データ実体を組み合わせ、実ファイルSHA・パス・形式・rights状態で候補を拒否/受理する。Nodeモジュール `layer_menu_core.mjs` とES `extra_layers.mjs` はラスタ排他的選択、ベクトル複数ON/OFFを担う。
- PRIVATE LOCAL_RESEARCH: ES既存15ラスタ＋道路ベクトル1種を警告付きで表示対象。
- PUBLIC: 現時点で権利承認の裏付けがなく**16/16拒否**。
- AE: 元の大5/中10/細15のメニューだけ表示資産SHAを伴うmanifestから設定。AEの新規vector/raster汎用overlayは凍結bundle側の公開レイヤAPIが確認できずHOLD。LIT-AEが全面対応済みとの判定をしない。

## 試験結果
- Python generator隔離テスト7件PASS（45行投影、16現行、公開拒否、追加fixture/欠測、HOLD、SHA不一致、不正URI）。
- Node pure-menuチェック7 assertions PASS。
- 既存LIT-ES Node回帰4本PASS（格子1716、108セル、GH50/75、A05 27変種/81全域、原単位来歴）。
- 派生JS構文PASS、図版付きHTMLリンク検査PASS、ZIP CRC・ファイルSHA検査PASS、Library再取得 byte一致PASS。
- **実Mac Chromeの動的メニュー操作・地理描画は未検証/HOLD**。科学的承認・利用許諾・公開配信はしていない。

## 残ゲート
1. 本体45行×14列CSVを原バイトで回収し、フル入力Generator実行と回帰を実施。
2. AEの新規overlay用MapLibreアクセス契約を別途検証。未確認ならREVISE/HOLD。
3. Mac ChromeでAE/ESレイヤ表示・追加／削除・既存選択・GH評価・AEレポートを研究責任者が受入。
4. 成果の科学的受入・公開許諾は別判断。

**工程状態：R07-L3_PARTIAL_READY_FOR_DIRECTOR_REVIEW。研究責任者の明示的ACCEPTまで次工程に進まない。**

![R07-L3 Architecture](ARCHITECTURE.svg)
