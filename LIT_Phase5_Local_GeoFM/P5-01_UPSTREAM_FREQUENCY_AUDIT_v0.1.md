# P5-01 上流頻度Workbook同定監査 v0.1
2027-01-01 / RUN P5-01-RUN-20270101-XLSLOC04
Status: UPSTREAM_WORKBOOK_IDENTITY_LINKED / SOURCE_CELLS_HOLD / SCIENCE_TRAIN_HOLD

## 差分作業
LIT Master Catalog README/MANAGEMENT_POLICY、Agent Runbook、Selection v0.2、Source Registry各既存表、最新EIGHTLEX03 manifest、Issue #77を回読。前回のZIPの実体を再利用し、上流ファイルの所在確認だけを新規実施。
Google Driveの選択的検索で「谷戸ごとの頻度語.xls」を発見。File ID 1nETV1VQAlwK0V-HglfGY-zfMG9JEH0bE、189440 bytes、提供元SHA256 b7f962e6c225a6c409306b8fb79839382742cd72fadfa50fafa3a5e80822cf25。
既存登録済みRO-E01_E03派生ZIP内の d02-e01/lexical/manifest.json の source_sha256 と完全一致することを実際に比較した。manifestの source_note は8谷戸×2欄の historical frequency workbook に由来し、原表の重複候補55行と49語の選定を明記している。
原本Drive版は旧Excelバイナリ形式で、通常テキスト取得では文字化けしセルを読めなかった。Drive metadataと先行派生manifestの一致は**ソース同定の証拠**であり、現物.xlsを本工程で独立にバイトSHA計算し、セル再集計したことではない。

## 新規判定
C5上流所在に関して「UNKNOWN」から「DriveファイルID＋提供元SHAと派生manifest一致」に進んだ。
一方、元Workbookの生文字記述/回答者/独立原文書の分母が含まれるかは未読のため不明。原表から文字数や人数を推定してはならない。旧調査の谷戸01–08が活動コアであって流域でないこと、2015基準±2年/拡張±5年、AE教師流入禁止を維持。
C1=U（Workbookの記述対象時点は全表未監査）、C2=B（派生からの上流同定、独立入力の科学的適否は未確定）、C3=B、C4=A、C5=B（Driveの提供元ハッシュのみ）、C6=U（権利と再利用範囲未確認）、C7=U（元の分母未読）。TRAIN正式採用0。

## 別ファイル/探索結果
Google Drive "frequency.xls" exact search は空、しかし日本語「頻度表 谷戸」で上流の .xls を発見。単純なファイル名検索で見つからなくても不存在とはしない。他にヒットした2005/2008研究報告や関連html等は、SHA同一の証拠がない限り原本の重複や追加の観測資料とみなさない。

## 次工程
Google Driveの上流.xlsをバイナリとして権限内で取得し、ローカルExcelリーダーで全シート名・行数・谷戸ID・特徴/感想列・原観測分母を検査。得られた原表集計を既存先行処理の 16表/784レコード/55重複候補と照合。原文書数が含まれなければ「元頻度表にも記載なし」と確定し、別の調査原票が必要かは非破壊的に判断。原表を公開GitHubへ転載しない。Drive新規報告保存・実ブラウザGUIは別ゲート。
