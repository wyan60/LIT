# LIT Phase1〜4 図表入りHTML技術報告・所在棚卸し v0.1
2027-01-01 / 非破壊・初回横断索引

## 成果
- [検索可能な統合トップ](index.html)：**330レコード**
- [原本所在・図版状態の台帳](REPORT_REGISTER.csv)
- [ChatGPT内閲覧ページ](https://chatgpt.com/space/page_969ca80b38808191876d75c4d668543f)
- GitHub `wyan60/note`、`wyan60/LIT` のmainブランチの実Git treeを確認し、`.html` ファイルのみを実在パスで索引化。
- Google Driveは既存 `GeoAI Platform` 配下のPhase1図版入り保存庫、Phase4 Knowledge Boundary配下の工程ZIP、G5成果保管庫を実フォルダ一覧から索引化。
- **330件は報告書だけでなく、工程関連HTML、設計・仕様、検収・判断、ZIP/PDFを含む登録件数。HTML報告書330本と解釈しないこと。**
- Phase別レコード：Phase1 4 / Phase2 13 / Phase3 160 / Phase4 41 / Knowledge Core 62 / 横断設計等50。Phase4には一部G5のPDF/ZIP重複・歴史的版が含まれる。

## 実体・図版の個別確認
| 対象 | 検査結果 | 留保 |
|---|---|---|
| Phase1 Drive `LIT-P1-07_Phase1_Illustrated_Record_v01.html` | 実体取得、`<img>`12件すべてdata URI内包 | 外部ブラウザ描画は別ゲート |
| Phase1 GitHub `LIT-P1-07_Phase1_Technical_Report_v01.html` | 実HTML確認、`<img>` 0 / `<svg>` 0 | 図表なしとは断定しない（テキスト表・CSSなど別） |
| Phase2 `Technical_Report_III_v1.1/index.html` | HTML内画像4件が相対参照 | HTMLだけの移動では図版欠落リスクあり |
| Phase3 `ES-M02-EV_DM01...` | 画像1件をdata URI内包 | 全他報告への一般化不可 |
| Knowledge Core `Design_14/TECHNICAL_REPORT.html` | インラインSVG1件 | 他設計報告の図版状態は未検査 |
| Phase4 G1証拠ZIP | ZIP CRC PASS、内部HTMLにSVG1点 | Drive ZIP内HTMLを直接Web表示するとは限らない |
| Phase4 G2最終報告ZIP | ZIP CRC PASS、内部HTMLにSVG1点 | 同上 |
| Phase4 G3最終報告ZIP | ZIP CRC PASS、内部HTMLにSVG2点 | 同上 |
| Phase4 G4-05 文書ZIP | ZIP CRC PASS、技術報告HTMLの画像6件がdata URI、ガイドHTML画像5件がdata URI | 当時のv0.4.5対象でありG5再構成候補と別 |
| G5詳細技術報告v0.2 | 既往工程で11ページPDF、自己完結HTML内10図とDrive保存回読記録 | 科学的採用・Mac最終同一性とは別 |

## 未了事項
1. GitHub・Driveの**索引対象全HTMLの図版埋め込み／参照の全数照合は未実施**。台帳の「未検査」は存在しないことを意味しない。
2. 相対参照があるHTMLの画像ファイルパス、リンク切れ、画像バイトSHAとの照合は報告別に必要。
3. Drive ZIPの多くはフォルダ所在のみ確認。ZIP内部のHTML有無と画像内包を一括検査したものではない。
4. Macだけにある非連携原本、GitHub/Driveに未登録の報告が残る可能性あり。横断索引はこれらの不存在を主張しない。
5. GitHub公開索引では個別PrivateファイルIDを掲載せず、アクセス可能な保管フォルダへリンク。Private原本は公開しない。

## 運用
報告原本は移動・改名・上書きしない。後続で各工程の「統合技術報告」や図版欠落の完全性検査を行う場合は、同一レコードIDで検査結果・SHA・位置を追記し、合格したものだけを**図版自己完結PASS**に更新する。
