# P5-01 素材選別・来歴監査最終Closeout 技術報告 v1.0
Run ID: P5-01-RUN-20270101-CLOSEOUT01
Date: 2027-01-01
Status: TECHNICAL_CLOSEOUT_ACCEPTANCE_READY / P5-02_SCIENTIFIC_TRAINING_SEPARATE

## Executive summary
Phase5の独立Local GeoFMに向け、地域マルチモーダル素材を正式採用し、原本・来歴・時間・地理・権利・偏りの各条件と、独立学習へ流入させない既存分類/後年知識を整理した。P5-01完了を妨げていたH01-H09は研究責任者の判断により解決、制約付きCloseout、システム検証委任、またはP5-02移管となった。**これは64D/128Dのモデル学習PASSではない。**

## 研究責任者の確定条件
- P5-01素材群はすべて研究素材として採用。内部研究利用は許可するが著作権・再配布・プライバシーには別の利用条件がある。
- 旧調査はExcel収録の1,661地点を保守的な基準とする。原TXT1,748記録と差87件を保全。1,661はユニーク回答者数ではない。
- 旧調査の研究割当代表日2006-06-30を使用。actual observation dayはUNKNOWNのまま保持。2015を基準年とし、2006頃の歴史的内容をそのまま2015観測へ遡及させない。
- 2015年の地域活動はイベント日を優先。Web公開日は不明でもよいが、2015年当時の同時代文章だったと断定しない。
- あいまいな地理的支持・日時・記述対象が存在することを素材の固有性と認め、LLMやembeddingの性能評価対象にする。無理に確定した位置や期間を生成しない。
- 歴史的土地利用図は対象範囲・年次不一致につきT0/T1/T2学習から原則除外。将来の比較が必要なときは藤沢市側・研究対象全域を別範囲として管理する。
- DEM5A/Physical13は現状維持。DEM5Aの2025-06-20は元ファイル日付であり、地表観測実日付は不明。DEM5Bへの切り替え、全体再計算は不要。
- Phase3/4凍結資産は非変更。独立Local GeoFMに既存AEやGlobal GeoFMの教師・重み・埋め込み、後年Knowledge CoreやH27土地利用ラベルを投入しない。

## 成果の監査と定量的到達
- 谷戸01–08活動コアの原GIS、旧調査Excel 1661レコードと原TXT1748レコードのET-ID包含、旧語彙.xls原本16頻度系列、旧地域文書資料・2015公式活動報告、2005/2008 EcoGIS研究報告を監査。
- 現物Physical13 GeoTIFFはEPSG:32654、10m、431×402、13物理バンド。原本実測SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`、第13バンドの比率式を166728セルで数値照合、13band共通マスクの一致検査を記録。
- 8谷戸の地理支持、29既存statement参照、歴史HC01–HC09の原文再照合、HC10を8原子statementへ分離。文書数/調査人数/地点数/statement数を混同しない。
- 10素材群＋Physical13の11分類についてT0/T1/T2/T3/EVALの55用途ゲートを作り、構造テスト8/8 PASS。29 statement来歴ゲートも10項目PASS。これらは**レジストリ整合性試験**でありモデル学習の科学的検収ではない。
- 元資料の所在とSHAを `P5-01_SOURCE_INTEGRITY_AND_LOCATION_CLOSEOUT_v1.0.csv` に集約。以前実測の原バイトSHA、今回原文回読だが元バイト未実測の提供元SHA、入手できない二ZIPを異なる状態として記録。元資料の未検証状態を無理にPASSにしない。

## 研究素材の最終入力区分
`P5-01_FINAL_MATERIAL_ADOPTION_REGISTER_v1.0.csv` で11素材群の研究採用を確定。T0は地形Physical13等の候補、T1は時点と地理的支持を明示した構造化情報の候補、T2は原文の権利・時点と出典付き候補、T3は**学習後の**知識解釈、EVALはH27土地利用・既存2017AE・2020人口等のholdout評価資料。H27カテゴリや既存GeoFM表現を独立学習教師に流用しない。2009計画は2015実施実績として扱わない。

## H01-H09 Closeout
`P5-01_HOLD_DISPOSITION_AND_HANDOFF_v1.0.csv` が正本。H01内部研究使用承認、H02保守的1661地点、H03 2006-06-30代表日（原日UNKNOWN）、H04イベント優先・公開日UNKNOWN、H05地理的曖昧性を研究課題へ、H06機械SHA・原本管理をシステムへ委任、H07歴史テキストの時点非整合を認容、H08DEM5A元ファイル日2025-06-20、H09モデル開発/学習はP5-02へ移管。
これらは全source C1-C7=Aを意味しない。研究終了のために不明事項を捏造しない。

## 保全・検収の境界
公開GitHubには源情報を再配布せず、索引・集計・図版を記録。Private Library/Driveにある調査個票・座標・原文章はそのまま非公開。全資料の私的保存先の権限・継続保全を本Closeoutのみで保証するものではない。独立のMac GUI・新規Drive正式保存は本工程では実施していない。
P5-01技術Closeoutの判断は研究素材の調達・選別・記録・条件確定に関するもの。**P5-02へ進む際には新しい学習単位・目的関数・空間ブロック分割・モデルの科学的正式採否が必要**。P5-01素材選別Agentは必要な証拠の差分監査に留め、無限に探索しない。

## 引継ぎ契約：P5-02
- Input: `P5-01_FINAL_MATERIAL_ADOPTION_REGISTER_v1.0.csv`; `P5-01_SOURCE_INTEGRITY_AND_LOCATION_CLOSEOUT_v1.0.csv`; `P5-01_HOLD_DISPOSITION_AND_HANDOFF_v1.0.csv`; T0〜EVALの55用途ゲート。
- Required controls: SOURCE_ASSET_ID、派生元・SHA区分、observation_timeとassigned_reference_dateの分離、reference_epoch、geographic_support_precision、source_confidence、rights/access scope、missingness/uncertainty、train-versus-heldout-eval role、no AE/GeoFM label teacher leakage。
- Decision: P5-01 **TECHNICAL_CLOSEOUT_PASS**（GitHub回読・機械整合検収を条件）、P5-02科学的学習は **NOT_RUN / RESEARCH_LEAD_GATE**。
