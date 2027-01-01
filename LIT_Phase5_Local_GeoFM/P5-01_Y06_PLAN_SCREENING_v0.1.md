# P5-01 Y06 管理計画：観測・制度・計画の時間分離 v0.1
Run: P5-01-RUN-20270101-Y06PLAN01
Date: 2027-01-01
Status: G1/G2 EVIDENCE-SCREENED; SCIENCE HOLD

## 入力・検証
- 既存P5 runbook, selection v0.2, HIST01進捗・Issue #77を回読。先行Y06関連HTMLの既存索引（12 relation candidates）と突合。
- 神奈川県藤沢土木事務所『茅ケ崎里山公園里山保全管理計画』平成21年3月の公式PDFをWebテキストとして直接参照。PDF 51ページ、表紙に刊行年。引用箇所はPDF P3（Web抽出L33–73）。PDF画像スクリーンショットを要求したが取得不可のため、図面・境界・レイアウトの目視検証をPASSとはしない。公開PDF原本の独立SHAも未取得。
- 先行2005/2008研究書の再処理を避け、今回は2009年管理計画だけから9主張を新規抽出しC1–C7で審査。

## 内容判定
- 1993都市計画決定、2001南側エリア開設、2002柳谷遊水池整備への批判と協議会設置、2007専門家会議・調査、2008計画策定、2009年2月答申等の**歴史的事実の記録候補**を抽出。これらは2009年時点の報告を通じた記述であり各一次決定書・議事録は未照合。
- 四つの将来軸「里山文化・生物多様性・環境教育・レクリエーション」および協働管理は**規範・計画**であり、2015年にそれぞれ実現していた証拠ではない。計画原文の存在と実施実績は異なる。
- 2006年谷戸6観察は2001年開園後で、保全前ベースラインではない。2009年計画の地図やエリアは現行Z03・谷戸6境界と一致確認しておらず、空間JOINしない。
- C1 は過去の歴史的な説明・施策意図として候補B（2009年刊行は±5年外だが歴史例外）；C2 A provisional (pre-GeoFM original official record), C3 B (park geographic specificity but precise geometry unsupported), C4 A, C5 B (source URL and text read; bytes/SHA not independently hashed), C6 B (citation/use candidate, redistribution not approved), C7 U (coverage/selection bias unmeasured).
- 2015年の学習に関して政策文書そのものは2015以前に利用可能だが、実施結果の真実性、地理参照精度、地域全体を代表するかは別問題。**TRAIN正式採用0**。

## 新規成果
P5-01_Y06_PLAN_CLAIMS_v0.1.csv（9行）、本MD、自己完結図版HTML、原図SVG、実行manifest。
P5-01素材候補18件を全部走査せず差分を追加。原本非公開PDFの再公開・AE/ES/Phase4 DBの改変・新しい地理演算・モデル学習なし。

## 次工程
- 2009年計画の対象区域図の目視取得・位置精度を独立監査（スクリーンショット取れなかったためGEO-HOLD）。
- 2013–2017期に実際に行われた管理作業の記録を選択探索し、計画と実績を照合。
- 柳谷／Y06名称対応から境界同一性を推定しない。反証・観測の欠落を登録。
- GitHubおよびDrive正式保存の検収は別判定。
