# P5-01 Statementの時間・出典・利用条件の個別ゲート監査 v0.1

Run ID: P5-01-RUN-20270101-STATEMENTGATE01
Date: 2027-01-01
Result: 29-STATEMENT_CROSSWALK_AND_TEN_MACHINE_TESTS_PASS / DIRECT_T1_T2_TRAIN_HOLD

## 実作業・継続起点
前回のP5-01-RUN-20270101-BRANCHGATE01に続き、LIT_Master_Catalog README/MANAGEMENT_POLICY、P5_AGENT_RUNBOOK、P5-01_SELECTION_CRITERIA v0.2、P5-01_TEXT_DOCUMENT_INDEX、P5-01_STATEMENT_CANDIDATES、P5-01_MATERIAL_CATALOG_SCREENING、P5-01_HISTORICAL_CLAIMS_SCREENED、P5-01_Y06_2015_ATOMIC_STATEMENTS、Agent進捗、Issue #77を直接読み戻した。

既存の7件の初期statement、歴史的資料の10件の候補、2015年柳谷イベントの12件、計29件に対して、新しいstatement-level CSVを作成。各行に引用元参照ID・doc参照・原資料に紐づく引用位置、資料発行/更新年月、観測・出来事の日付、主張有効時点、事実/観測/歴史解釈/提案/方法論の区別、地理支持、研究素材の正式採用、T1/T2の条件付き用途、T3の後付け解釈、C1–C7および保留理由を登録した。

## 実際に新しく判明した設計上の差分
- HC10の古い地図に関する記述と2008年の提案は**混在主張であり同じ観測事実ではない**。HISTORY_AND_PROPOSAL_MIXEDに分離し、次の原文検査で文章をさらに原子的に分割する必要がある。
- 2015年のイベント12件は出来事の日付を維持する一方、後年更新されたWebページの公開年月日はUNKNOWNに保持。2027年に読める2015年の記述を、2015年時点で存在したテキストとして入力可能だとは自動判断しない。
- 「mentioned_organism」2件は自然観察イベントの記述であり、体系的生物調査の定量真値ではない。種組成や生物多様性の学習教師を作らない。
- 2005/2008年研究資料の歴史的記述は研究素材として採用済みだが、2015年観測と混合しない。元GIS活動コアと記述の地理的照合は別工程。
- 原索引RO-Cの7件は学術的独立一次観測7件ではない。資料原本の参照として保持する。

## 実データ照合と検収
- 出力 `P5-01_STATEMENT_PROVENANCE_TEMPORAL_GATE_v0.1.csv` をGitHubへ作成し、そのGit blob SHAを含む原文を再取得。既存29件のclaim-IDを照合した。
- JS構造・漏洩防止試験**10/10 PASS**：29行、重複IDなし、7/10/12の内訳一致、歴史主張を2015活動へ誤変換しない、2015活動の有効日とWeb掲載更新日を区別、T1/T2のAPPROVEDなし、C6が未承認のU/Bだけ、HC10の混在表記、出典位置の参照あり、個人情報の公開拡張なし。
- C6のBは「権利の条件が限定的/未確認」であり学習許可済みを意味しない。原典原文の本実行での再取得・実バイトSHAは**行っていない**。以前の確認経緯と今回の新規CSV監査を混同しない。
- 29はstatement **参照件数**であり、独立原典数、人数、イベント数、証拠の独立標本数とは異なる。

## C1–C7、科学的な境界
C1=B/U：過去の観測日、ページの公開改定日および主張の有効期間を別フィールドで保存し、個別日が判明しないものはUNKNOWN。
C2=B：T1/T2用途はゲートHOLD、既存LIT-AE/Global GeoFMからの教師・重み・埋め込みは使わない。
C3=B：歴史文書の対象地理範囲、地域イベントの活動位置と8谷戸活動コアの重合は未証明。
C4=A：素材自体は研究責任者承認済み。
C5=B：引用参照を記録、一次原文の本runバイト再照合はなし。
C6=B/U：権利・個人情報・著作物等は直接モデル投入・再公開許可として扱わない。
C7=U：調査分母、選別偏り、谷戸間の文書充足率差は対象に応じて管理。

**学習・64D/128D埋め込みは未実行。** Phase3/4凍結資産不変更。現行DEM5A/Physical13を維持。DEM5Bへ変更・再計算なし。

## 継続作業
混在する歴史観測・2008年提案を原文に基づいて分け、2015年イベントの発行/更新日時を原典・アーカイブで確認する。入手不能なら SOURCE_BYTES_UNAVAILABLE または WEB_PUBLICATION_TIME_UNKNOWN とし、別の文書・statementを処理する。その他の非破壊的文書正規化は正式GOなしに進める。図版付き自己完結HTML・独立SVG・CSV・Manifest・Master Catalog・Issue #77を一貫登録。
