# P5-01 2006年頻度Excel原本の独立読取・照合 v0.1
Date: 2027-01-01
Run ID: P5-01-RUN-20270101-XLSBYTE05
Status: ORIGINAL_XLS_BYTES_SHA_PASS / 9_WORKSHEETS_PARSE_PASS / 16_SERIES_MATCH / SCIENCE_TRAIN_HOLD

## 承認済み条件と前回差分
Master Catalog README・MANAGEMENT_POLICY、Agent Runbook、Selection C1–C7 v0.2、原資料候補表、Source Registry、最新XLSLOC04実行記録、Issue #77を回読。前回はGoogle Drive提供元SHAと派生manifest記録の一致までであり、.xlsそのもののバイナリSHAと内容展開はHOLDだった。このHOLDのみを今回解消する。

## 実体取得
接続済みGoogle Drive file ID 1nETV1VQAlwK0V-HglfGY-zfMG9JEH0bE の「谷戸ごとの頻度語.xls」を元バイナリとして取得（189,440 bytes）。モデル実行環境で全バイト SHA256 を独立計算し、b7f962e6c225a6c409306b8fb79839382742cd72fadfa50fafa3a5e80822cf25、Drive provider SHAおよび前回検証した RO-E01_E03 ZIP lexical/manifest.json 内 source_sha256 に一致した。

## 解析方法と原資料
Excel 97–2003複合OLE2/BIFF形式。BIFF8 WORKBOOK streamからBOUNDSHEET 9件、SST Unicode716ユニーク文字列、LABELSSTとRK数値を読み込んだ。原本を再保存・上書きせず、原シートセルを読み取り検査した。シートは全体まとめ1件＋谷戸1–8別各1件。「まとめの表」は個別シートの再配置であり独立調査源として二重計上しない。各谷戸シートで特徴欄/コメント欄の語彙行と数値頻度を対にして集計した。

## 原本からの再計算結果
16系列の掲載頻度（元表そのまま）合計11,088、同一(語・頻度)重複候補を一件に集約した合計10,965、差123。重複候補行55件はY02特徴20行・Y02コメント13行・Y03コメント22行、その他0件。先行EIGHTLEX03派生ZIPの16系列値に全件一致（原本と派生処理の整合証拠）。
16系列は谷戸8×特徴/コメント2欄である。元表の語彙記録の総行数2,095（特徴1,026、コメント1,069）、重複候補55行。数値頻度と行数を混同しない。

## 重要な制約
- workbookにあるのは頻度表とまとめ表で、原文書・原回答者・原テキスト語数の独立分母は存在せず、**UNAVAILABLE_FROM_WORKBOOK**。別の元調査票があるかは未確認。
- 重複55件は形式的に同一語・同一頻度の行候補であり、原表作成過程の単純誤記だと科学的に確定しない。調整/未調整双方を保全。
- 2015年の土地利用や景観の真値はこの表にはない。歴史的文章要約を教師ラベルへ転換しない。
- 独立原本SHAと内容照合がPASSしたのはこの.xlsに限る。歴史的観測年月と参加者スコープは別ゲート。
- 再配布条件未確認の原表の語彙内容・個人情報・位置は公開GitHubへ転載せず、集計量のみ登録する。

## C1–C7
C1 U: 観測・入力の実際の日付は表のみでは確定できない（ファイル作成・最終保存は2006年）。C2 B: 原研究とLocal GeoFMモデル教師の独立性は系譜上候補だが構成・適用審査が必要。C3 B: 谷戸01–08の活動コア単位、回答者の個別地理範囲未確認。C4 A: 地域の認識・感想を比較する価値がある。C5 A（本原本のバイト実体・構造）、全原調査までAではない。C6 U: 配布/学習権限未確定。C7 U: 文章長・回答者数不明、8谷戸の収録量偏在の補正必要。
正式TRAIN採用0。既存Phase3/4は凍結維持。

## 新規成果
P5-01_XLS_ORIGINAL_SERIES_RECOUNT_v0.1.csv、P5-01_XLS_ORIGINAL_TECHNICAL_REPORT_v0.1.md / .html、figures/P5-01_XLS_ORIGINAL_RECOUNT_v0.1.svg、Agent run manifest、Master Catalog登録とIssue #77記録。GitHub保存後の再取得・blob SHA確認を行う。Google Driveへの新規報告正式保存、実ブラウザGUI検収は今回HOLD。

## 次の非破壊工程
今回の Excel には原コメント文・回答者数が収録されていないことを明記し、既存D02-02B/D04の調査票原本や歴史文字資料の原ファイルIDに戻って「回答者×谷戸×調査回」の分母と同一回答・重複を選択照合。ファイルが未アクセスなら不存在と区別し、取得できない場合は欠測のまま新しい地理学習へ不当な正規化を持ち込まない。
