# LIT Phase3-6 棚卸し・Master Catalog整合監査 v0.1
2026-12-23｜**GitHub現物回読済／カタログ最新版・検収状態を修正／DM02所在未整備をHOLD**

## 1. 実査対象
Master Catalog `README.md`、`MANAGEMENT_POLICY.md`（開始時各1回）、`ASSET_REGISTER.csv`、`LOCATION_REGISTER.csv`、`OPEN_ISSUES.csv`、工程`STAGE_REGISTER.csv`と`ROADMAP_v1.0.md`、ES専門`evidence_catalog`のA02・A05・EV02/EV03/EV03A報告、`DISPLAY_NAME_REGISTER_v0.1.csv`、ES情報設計v0.1/v0.2/v0.3の実GitHubファイルを**必要箇所だけ直接取得**した。GitHub publicファイルのblob SHA・本文を再読。Macの全フォルダ・Google Drive/Private Libraryの全実バイトを今回再走査したものではない（過去の検証記録を再利用）。

### 台帳の現状（本監査修正後）
- `ASSET_REGISTER.csv`：**64版別資産行／54固有資産ID**。同一asset IDの複数バージョンは履歴として維持。
- `LOCATION_REGISTER.csv`：**141所在行**（複数所在地・版別を含む）。
- `OPEN_ISSUES.csv`：**56課題行**（過去からの研究課題も含む）。
- `STAGE_REGISTER.csv`：**13工程（R00〜R11とR02N）**。登録漏れなし。
- 表示名称辞書：**39件（12指標＋27変種）、全件proposal**。Viewer一括適用未実施。
- ES UI情報設計：**v0.1、v0.2、v0.3**、各MD/図版HTML/原本SVGの存在を確認。v0.3は**Knowledge CoreをES地域特性・ES相関/比較・AIに聞くで共有する設計採用**、実Viewer未実装。

## 2. 今回修正した登録不整合（GitHubへコミット）
| 項目 | 旧カタログの問題 | 今回の修正 |
|---|---|---|
| LIT-AE UI 47ファイル v0.3 | Mac成功版のLocationにLibrary複製未実施の古い記載。別asset alias `LIT-P3-UI-001-AE03`の所在行なし | Private Library読戻PASSを反映し別asset aliasの参照先を元`LIT-P3-UI-001`へ明記（ZIP二重登録なし） |
| R04-A3 v0.7 | AssetレコードがMacブラウザ未検収のまま | 研究責任者のカラー/周辺グレー・境界のPASSを反映。CSV/PDF全操作回帰はR10へHOLD |
| R05-A2 v0.1 | 全ブラウザ未確認としか読めない | ユーザー提出Mac PDFでPR05原単位・注意の画面表示を確認済みと登録。GH75/全状態/リンク操作は未検証 |
| R02N | `HISTORY_AND_AE_BRANDING_PENDING` が残存 | AE派生版のブランド反映・両ViewerルートPASSを反映、ブラウザ履歴回帰のみR10で保留 |
| R10の依存 | R02N、R04が明示されていなかった | `depends_on`へR02N/R04を追加（旧工程IDと既存Statusは保持） |
| ES情報設計 | ASSET/LOCATIONはv0.1のみ | v0.2（AE型Z03選択）とv0.3（共通Knowledge Core・相関比較）の**別版レコード**を追加。v0.1不変 |
| ES表示設計Issue | 「地域比較」までの古い記述 | 第4モジュール「ES相関・比較」に拡張し、地域比較を含むことを明記。科学的未承認は維持 |
| DM02資産の所在 | 資産台帳に11件があるが同じIDのLOCATION行なし | `P6-CATALOG-I01`を起票。GitHub当該パスは後続個別照合し、資産の不存在と扱わない |

## 3. 機能・科学的状態の棚卸し
| 領域 | 技術進捗 | HOLD/判断が残るもの |
|---|---|---|
| R00〜R01 | 既存資産回収とES16両案格子契約 | GH50/75科学的閾値は未承認 |
| R02/R02N | MapLibre・共通シェル・両Viewer主要起動・AE名称 | 一部操作/履歴回帰 |
| R03 | 既存A05 12指標・27変種の地図連動 | GH75等の全画面操作 |
| R04 | LIT-AE v0.7 Z03レポート・カラー/周辺グレー・約0.9204°投影整合を人間が受入 | PDF/CSV全件回帰、正式版の原本上書きなし |
| R05 | 原単位登録45/K18u249、A05の上流27経路、PR05の来歴パネル実画面 | A05結果行の実使用`value_id`、GH75・全状態操作 |
| R06 | 未着手 | シナリオoverride/係数・適用ルールの計算実装 |
| R07 | 設計完了・実装未着手 | Z03選択AE方式移植、ES概要/構成/特性/相関・比較、部分Knowledge Core |
| R08 | 設計計画のみ | 表示名称辞書の承認後一括適用、ESレポート／正式PDF検証 |
| R09 | 設計計画のみ | AIに聞く：根拠付き対話とKG接続 |
| R10 | 未着手 | 全ブラウザ/数値/再起動/図版/履歴と人間検収 |
| R11 | HOLD | 他地域・他ホスト・長期公開 |

### 既存ES分析の継承
- A02のGH50 2,121セル対GH75 1,502セル：全167,245セルの差619（約0.37%）、ただしGH50の施設農業セルに対しては約29.2%。GH50は**UI代表表示の候補**、GH75は詳細感度の研究候補として両方保全。正式閾値の承認なし。
- EV02/EV03/EV03A（同型内機能差・三軸の相関/トレードオフ・農業と地価代理）をR07のES地域特性・ES相関/比較に再利用。**相関を因果・相乗の独立証明としない**。R09「AIに聞く」も同じ根拠ID、status、未承認条件を使う。
- R07冒頭でZ03固定地域・全域Z00選択を**既存LIT-AE方式で移植**。ESのA05 Z03評価単位とGHポリゴンは独立。
- 内部変数名/IDは変更せず、表示辞書39名称proposalを今〜R06で拡張、R07 PoC→R08一括適用→R10受入。AE15とES16をID一致で統合しない。

## 4. 継続棚卸しの注意
- DM02の11資産は`ASSET_REGISTER.csv`にはあり、`LOCATION_REGISTER.csv`の直接行がない。GitHub実ファイル所在の個別追跡が必要。**GitHubに成果が無いと判断していない。**
- Mac・Drive・Private Libraryの全実体の今回の再ハッシュは未実施。過去のMac/Library読戻PASSを再利用する。科学的承認は別。
- Master Catalogの台帳に残る古い字句を一斉検索置換しない。今回のように**特定バージョン・検証結果の証拠があるレコードのみ**修正する。
- 既存Stage R07/R08/R09はNOT_STARTED、R11はHOLD。今回のカタログ整合監査をViewerの実装完了としない。

## 5. 判定と次の検収ゲート
**CATALOG_REGISTRY_READBACK_PASS_WITH_LOCATION_HOLD**。現時点の最新仕様・登録済み実体・主要な検収状態はGitHubへ反映。研究責任者の承認が必要な次段階はR05-A2のMac全操作検収、続くR06/R07工程の実装判断。DM02所在11件は`P6-CATALOG-I01`で別監査。現行Viewer・原データ・研究係数・Phase2正式Releaseは不変。
