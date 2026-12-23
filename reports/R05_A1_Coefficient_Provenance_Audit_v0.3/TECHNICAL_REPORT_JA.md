# R05-A1 v0.3｜A05 27変種の上流計算経路を実コードから検証

2026-12-23｜**SOURCE_CHAIN_27_OF_27_PASS / A05_RESULT_ROW_APPLIED_VALUE_ID_HOLD / DIRECTOR_REVIEW**

## 目的と実査した正本
既存のPrivate A05元統合アーカイブ（SHA256 `79c3ff76d4809dd1c600a8cd7d8d28e67744f756653e6effaec2453b2390199f`）内の`workflow/integrate.py`と`workflow/config.json`を読み取り専用で照合した。公開GitHubのA03シナリオconfig（blob `6c93a2b41dcf7459e8c4d2c6aaa5fb260fadefe0`）、PR03訂正版config（blob `22c87ed951e5945d4eae7e8ead210d1214a6ddbb`）、A04環境config（blob `ca049d561bcf968a560d2ed71c8edec6fd2f7385`）、A05統合config（blob `0995941a8887906d73544ae9bd362958f0dca5f6`）を対照した。

## 27変種の分類・出所
| A05評価の上流 | 変種 | 確認した契約 |
|---|---:|---|
| A02地価・地代代理 | 5 | A02集計を読込。EC02は明示的に3%/5%/7%仮説掛算 |
| A03生産性 | 8 | A03のscenario行をA05が読込。元A03 configに14の明示value_id |
| PR03訂正版 | 1 | **旧A03 PR03を除外**し、v0.1.1訂正CSVで置換。修正configのIDは`VAL-LEGACY-PR-FIELD` |
| A04環境性 | 3 | EN01・EN02_NID・EN02_legacyのA04結果列 |
| K14アーカイブ | 3 | EN01_K14/EN02_K14/EN03、Z03歴史資料を再利用 |
| A04 K18u研究候補 | 7 | EN04一次エネルギー/電力Q1・中央値・Q3、非住宅全燃料CO2は欠測 |
| **合計** | **27** | **上流計算経路を全件特定** |

## 3つの来歴水準を区別
1. **登録DB内の来歴**：ES-K19既存Mac監査で45/45値と規則、312/312係数lineage、23/23資料SHA、41件算術一致・1不一致・3保留。これは前のK19結果を再利用したもので、本監査でDBを再実行していない。科学的承認ではない。
2. **上流configの指定値**：A03の9シナリオで15件の明示value_id。v0.2で登録45件への存在確認15/15 PASS。うちPR03はA05が新しい訂正版を採用し、旧出力を混ぜていないことをコードで確認。
3. **A05結果行に実際に使った値の完全系譜**：A05統合出力は`indicator`、`metric_key`、`source`、`status`等は保持するが、個別`value_id`・`rule_id`・観測行・`run_id`を保持しない。従って**結果行ごとの確定使用値IDは0/27（記録として未検証）**。上流stageの同定と行単位の係数実使用証明を混同しない。

## 安全性・残課題
PR03の旧藤沢原単位の算入条件、GH3値の配分再現、EN03 K19算術不一致、EN04候補の用途/延床分母の妥当性はHOLD。景観16区分GH50/GH75・原単位の正式採用、係数DB書換、R06再計算はいずれも対象外。**R05-A2はread-onlyで上流stageと不確実なlinkを区別する設計なら可能だが、研究責任者検収前に実装しない**。

## 成果・保全
`LIT-P3-R05-A1-001_v0.3_20261223_PUBLIC.zip`（19,011 bytes、SHA256 `e001eea57b6c855a41514ed4cf3464f50f48db328ab18cc1feb91a703e4aa771`）は、27変種の証拠段階別CSV、実コード監査サマリーJSON、テスト記録、監査コード、MD/図版HTML/SVGとmanifestからなる公開可能なメタデータ監査パッケージ。Private A05の実評価値・個票・生GISは含めない。非公開Library `/LIT_R05_Private/` に保存・raw再取得と完全バイト一致、ZIP CRC・manifestチェックPASS。

**研究責任者の次判断は、R05-A1の「上流ソース来歴特定」を区切り検収し、残る実使用値ID未保存をHOLD表示でR05-A2へ進めるかどうか。**
