# R04-A1：GEE v13 Z03レポートの既存資産対応・実査（2026-12-23）

**結果：DATA_REUSE_AUDIT_PASS／R04-A2未着手／研究責任者検収待ち。**

## 参照した実体
- GEE Explorer β v13の`buildReportWorkspace()`と`LIT_Z03_Report_v04`、6種CSV（GitHub wyan60/note、blob SHA `a6b72e3fc3ac39edf94fa6b30252b3a254a08811`）。
- LIT-AE UI成功版（Mac実働47ファイルをPrivate Libraryへ保存済み）ZIP SHA256 `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`、内部`data/regions/Z03_1.json`〜`Z03_32.json`、`indicator_catalog.json`、`metadata.json`。
- Phase2正式Release（先行R00で630ファイル、629SHA確認）には**本工程で書込みなし**。今回そのMac正式原本の直接再ハッシュはしていない。

## 32地区の全件実測
| 元GEE CSV | 既存LIT-AE JSON table | 1地区あたりの実行数 | 32地区の行・列の照合 |
|---|---|---:|---|
| z03（85指標） | local_profiles85 | 2635 | PASS |
| cards | local_card_index | 31 | PASS |
| composition | local_composition | 30 | PASS |
| structure | local_structure_cards | 3 | PASS |
| pairs | local_adjacency_pairs | 190 | PASS |
| classpatch | local_patch_class | 30 | PASS |

85指標84,320行の`N_valid + N_missing = N_class`は**84,320/84,320 PASS**。元GEE CSVの期待列が各既存テーブルの行属性にすべて存在し、32地区すべての期待行数に一致。分類版`LIT_fujisawa_2017_v01`、地域幾何版`Census2015_ROI_v01`が地区JSONで一致。**Z03=3は有効格子0だが、固定テーブル行は保持されている**ため、NULLを0に変更しない。

## 最小の次工程
**R04-A2**では、既存`data/regions/index.json`と`Z03_<id>.json`を読む薄いAdapterのみ実装し、GEE元のZ03/AE 5・10・15レポートの構成、85指標、6CSVを画面に復元する。新規GIS演算は不要。CSV列順・ファイル保存、HTML/図版、実ブラウザ表示、旧正式Release不変を別検証する。PDF F55はHOLD。

## 未確認
現段階で実CSVをブラウザからダウンロードしていない。原GEEの実行結果との完全な値照合、全地域の平均値再検査、表示画面の実装、PDF出力も未実施。これは**既存データと契約の資産差分調査**でありR04実装完了ではない。

## 実成果の保存と再現性
- 公開可能な独立成果：`LIT-P3-R04-A1-001_v0.1_20261223_PUBLIC.zip`、19,711 bytes、SHA256 `47e6867a34a51b7661daf5fd5e7861e6672964b42fbe974b7c9071bbe26ffdb3`。
- Private Libraryの`/LIT_R04_Private/`に保存後、原ZIPとバイト一致、ZIP CRC・11内部ファイルSHA検証PASS。
- ZIP内：既存資産差分表・6CSV契約表・32地区実測CSV・実際の監査スクリプト・JSON検証記録・最小Adapter設計・OPEN_ISSUES・技術報告MD/図版HTML/SVG・manifest。元の非公開GIS/JSON実体はZIPへ含めず、差分・結果のみ公開可能にしている。
- 今回は**チャット内での直接監査実行**であり独立Agentの外部実行は行っていない。Workモードへの正式委任指示書は別途存在。研究責任者の検収前にR04-A2へ進まない。
