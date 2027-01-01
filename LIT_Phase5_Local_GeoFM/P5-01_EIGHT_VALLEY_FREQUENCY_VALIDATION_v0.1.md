# P5-01 原頻度ZIP・八谷戸別分母の実体監査 v0.1

Run ID: P5-01-RUN-20270101-EIGHTLEX03
Date: 2027-01-01
Status: ORIGINAL_ARCHIVED_DERIVATIVE_BYTES_PASS / TRAINING_SOURCE_HOLD
Parent: EIGHTLEX02; Issue #77

## 目的
2015年基準の独立Local GeoFM素材選別で、谷戸別「文字資料が多い／少ない」という比較が何を数えているか、前回HOLDであった実CSVを取得して確認する。研究責任者の活動コア境界定義は維持、旧AE重み・区分は教師に使わない。

## 実施・現物
1. Master Catalog README/MANAGEMENT_POLICY、P5 runbook、C1-v0.2、元の18候補/10文書/7 statement・Issue #77、EIGHTLEX02 のrun manifest を回読。
2. Master Catalog LOCATION_REGISTER に登録された制限付き RO-E01_E03 Evidence ZIP を ChatGPT Library から取得した（原本名 LIT-KC-RO-001-E01_E03_REFINEMENT_v0.1_20261230.zip; size 1,052,834 bytes）。
3. 現物ZIPの SHA256 **cfc43f65dde70fb8e3f20c1200e82f312ac52f09db83b259ea637c7bcea41c1a** が既登録値に一致。ZIP CRC 全80件PASS。ZIP内の d02-e01/SHA256SUMS.txt 記載79件を各member実バイトで SHA256 再計算し、79/79一致、欠落0。
4. 限定公開の原データを転載せず、lexical/listed_denominators.csv（16行）、selected_term_observations.csv（784行）、theme_profiles.csv（128行）、lexical/manifest.json を選択して読み、谷戸01–08×特徴/感想の分母を実測した。

## 主結果
- 掲載語（重複行候補をまとめた）の16分母合計 10,965、同じ元表のraw行の集計 11,088。差123回で、Y02特徴40、Y02感想39、Y03感想44の3欄のみ発生。
- 重複候補55行は Y02特徴20、Y02感想13、Y03感想22 に集中。他の13欄0。
- 784件は選定49語×8谷戸×2欄の展開行。784は原文784件でも、784回の独立観測でもない。未掲載語は NOT_LISTED_UNKNOWN として保持。
- 谷戸別の **listed_distinct_terms** と **listed_count_sum** は実表に存在するが、全コーパスの語数・原文書数・回答者数に相当しない。8谷戸の生文書数・文字数・参加/回答者重複は引き続き未測定。
- Source workbook frequency.xls の SHA は既存の lexical/manifest.json に記録されているが、今回取得したZIPに workbook原本は含まれない。原本XLSを今回新規ハッシュ検証したとはいわない。
- Y08の2015土地利用×2017AE共通支持40.94%は既往集計。2017 AEは比較候補のみでモデル学習に流入しない。

## 研究上の解釈・実験への影響
既存の掲載語頻度比を「地域の文章量」や「人の関心の強さの真値」と取り違えない。テーマ分類は人手選択した候補であり、既存Knowledge Coreの意味的ラベルを自律Local GeoFMの教師にしない。Y06で公園・教育活動の外部記録が多いことを環境価値・森林量の高評価に直接結びつけない。研究利用には、(a) 存在する記述だけの入力、(b) 文字情報欠測指標、(c) 原文書数/語数の確認、(d) 語彙重複の処理あり・なし、(e) 外部独立テキストを除いた対照を設計することが必要。

## 判定 C1–C7
C1=歴史的原情報の観測年・2015への妥当性 HOLD; C2=旧頻度資料が既存AE/GeoFMを学習教師とすることはないが、派生テーマを教師にしない; C3=操作的谷戸コア単位、個別記述の座標未整備; C4=地域の暮らし・景観・管理活動を表す文字情報として有望; C5=取得した **派生アーカイブ自体** については現物CRC/SHA PASS、上流workbook/調査票は未検証; C6=private source: public CSV only aggregates; C7=谷戸間の実文書分母がないためHOLD。
TRAIN正式採用0。科学的妥当性、原資料利用権、Phase3/4既存DB/Viewerへの変更は別ゲート。

## 新規成果
P5-01_EIGHT_VALLEY_LISTED_FREQUENCIES_v0.1.csv、P5-01_EIGHT_VALLEY_LEXICAL_BYTE_AUDIT_v0.1.csv、本文MD、自己完結インラインSVG HTML、編集用SVG、run manifest。GitHubへの保存後に選択的に再取得しblob SHAを検収。

## 次回
登録先にある上流 frequency.xls の実体を特定・検収し、「16表の掲載頻度」以外に各谷戸の元文章・調査単位の分母が得られるか確認する。原本に存在しなければ UNAVAILABLE としてHOLDを確定し、モデル比較では欠測指標を導入する。欠測をゼロで置換しない。Driveへの新規成果の正式保存・実ブラウザ画像表示は未完了。
