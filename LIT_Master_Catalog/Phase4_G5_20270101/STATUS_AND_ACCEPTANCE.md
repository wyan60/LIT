# Phase4-G5 統合研究版 v1.0 候補：最終ゲートとアイキャッチ

作成日：2027-01-01

## 位置づけ
**G5 formal research candidate**。研究責任者が2026-12-31にMac GUI検収PASSとしたG4の表示仕様を継承しつつ、旧G5再構成候補から別版で組み立てた新ZIP。研究責任者の**新ZIP Mac正式受入は未実施**。本番公開・配布版Releaseではない。

## 変更
統合トップの5箇所（Landscape Intelligence、Ecosystem Services、Local Intelligence、Knowledge Dashboard、Knowledge Agent）に新規生成した装飾アイキャッチを追加。実観測・分類図・学術評価画像ではない。各画像は専用PNG、SHA検証付き。元F91/RC8、AE/ES/LI本体プログラム、Knowledge Core、原単位DB、評価データは無変更。表示文言Knowledge AgentとAE重複LIリンク非表示の既存派生配信処理を維持。

## 成果物
- `LIT-P4-G5-FORMAL_CANDIDATE_v1.0_20270101_PRIVATE.zip`
- Size: **161,841,428 bytes**
- SHA256: `e539ec86f9a795c213989bce92722e14b874594c0be20f1c708d52692ed58580`
- 1,161 members。内部manifest **1,159**件と`SHA256SUMS.txt` **1,160**件照合、ZIP CRC PASS。
- PNG 5件。配信時SHAを追加、画像以外の資産は元ZIP内バイト照合を保持。
- `RUN_G5_MAC_ACCEPTANCE.command`：Macで既定18816ポートの有無を検査、`--verify-only`、HTTP13経路、Chrome起動。
- `COMPARE_WITH_MAC_G4.py`：Macの既往検収済みG4と候補内のF91/RC8ツリーを読取専用で突合。
- `G5_TEST_AND_ACCEPTANCE_GATE.md`：最終受入手順とHOLD定義。

## 実行・検証
- GitHub/LibraryのG5再構成v0.1 ZIPを起点に非破壊生成。
- Linux隔離検証：元F91/RC8 `module.verify()` PASS、元ZIP SHA/CRC PASS、クリーン展開 `single_port.py --verify-only` PASS。
- HTTP: 統合トップ・shell・Dashboard・Graph・JSON・CSS・JS・AE・ES・LI、PNG5点合計 **15/15 HTTP 200**（画像5点PNGマジック確認）。
- 故意に画像1点を改変した場合、`G5_RUNTIME_SHA_FAILURE` により**fail-closed**、復元後に再度PASS。
- Linux Chromiumのlocalhost実GUIは管理者制限 `net::ERR_BLOCKED_BY_ADMINISTRATOR` で未検収。これをPASSと表現しない。
- Macの旧G4実ディレクトリはAIから直接アクセス不可（ACCESS_HOLD）。
- Private ZIPはDriveに38,000,000 bytes×4 + 9,841,428 bytes の5分割で保存。**5/5 Drive再取得・各SHA照合・全体SHA再結合一致PASS**。

## 正式保存先
[Google Drive: LIT_G5_20270101](https://drive.google.com/drive/folders/1pZCMWVWNflrywGKiD5wPA9EAwelbcQcl)

Private ZIP／図版を公開GitHubへ転載しない。Master Catalogは所在と状態のみ。

## 残る研究責任者ゲート
1. `python3 COMPARE_WITH_MAC_G4.py <G4 Mac検収済みディレクトリ>` により、元RC8/F91のバイト一致確認。
2. `bash RUN_G5_MAC_ACCEPTANCE.command` を実行し、トップのアイキャッチ5点、6画面・ナビゲーション・既存科学詳細をMacで確認。
3. Mac受入証跡に基づく**正式研究用保存版受入**。本番公開・科学的採否・係数変更は対象外。

開発版G4のUSER_PASSとG5新ZIPのMac未検収を区別し、管理規程の研究責任者ゲートを保持する。
