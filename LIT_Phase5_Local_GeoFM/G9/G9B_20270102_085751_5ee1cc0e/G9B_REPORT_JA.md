# LIT Phase5 G9-B 学習採用の判断資料

`G9B_20270102_085751_5ee1cc0e`

通常Mac MPS検収を継承 / 判断資料と技術設計 PASS / GATE_D_HOLD

## 実行根拠と採用境界

通常MacターミナルのG9-A実績は、arm64・Python 3.11.11・PyTorch 2.16.0の64D Transformer。2層、4ヘッド、バッチ8、12トークン、合成3更新を0.815606秒で完了。結果JSONのSHA-256と、ダウンロード済みスクリプトのGitHub一致を確認した。

先行G8のXbyak異常終了は制限付き実行環境での記録として保持。G9-BはPyTorchやMPSを起動せず、環境を変更していない。C11/C12、G4〜G9の既存検証を資料として再利用した。

G8の9群を権利・科学・エンコーダ・空間支持・保存先・公開範囲に分離。用途別権利の確認済みは0、UNKNOWN 4、HOLD 5。科学採用0。上流の利用条件や素材採用記録は、保管派生物の学習承認とは別に記録した。

研究責任者に必要なのは、選ぶ版・項目・用途と証拠の記録。後年文脈を許す複合時点の研究か、2015年時点を再現する計画かを確定する。後者なら後年の入力を外し、計画を分ける。

![G9A_MPS_RESULT](G9A_MPS_RESULT.png)

## 9ソース群の個別判断

Physical13はENV版の13項目順と元窓、DEM測量時点・派生物の利用条件を確定。S2は2017 TOAの元10/20m支持、季節偏りと帰属を承認。LSTは100m相対2項目の別感度分析に限定する提案。

建物群はH27形状または藤沢PLATEAU形状の片方を選ぶ。暫定重複13,313組から実体同定を推定しない。2025は製品年度。農地筆は2020調製・2021公表の6,138件、形状のみを候補とする。

旧TXT 1,748件とXLS 1,661件の差87件を保持。付与日を観測日とせず、許可された列と閉域処理を選ぶ。語彙49語・16系列は分母と支持を確認。Y06は2イベント・12主張、経路/地域と公開時点の証拠を確認する。

文字を使う場合は原文権利と対象列に加え、エンコーダ・固定版・処理場所を明示承認する。制限付きチェックポイントの保存先、アクセスと保存期間、研究公開範囲は別決裁。判断用CSVと記入用JSONを添付した。

![G9B_ADMISSION_STATUS](G9B_ADMISSION_STATUS.png)

## 承認後の比較と評価

T0は既存17モデルの参照のみ。主比較は自然23項目、建物1群、筆形状、支持付き文字で、段階投入対同時投入。同じfold・seed・初期値・更新予算・入力順・評価マスクを使用する案。LSTは別感度枠。

G7由来の4fold、32セル除外帯の指紋を継承。元画素、補間元、地物・文章支持、モデル参照範囲の全体で分割し、越境は除外。訓練のみで正規化。範囲が足りないときは分割と除外帯を承認前に再設計する。

保留地域内の可視窓は近傍平均、空間盲検地域は訓練fold平均を基準とする。利用可能な情報・評価母集団・目標マスクを揃え、ネイティブ支持単位でMSE・MAEと被覆を報告。既報G7の無学習基準に対する負の結果は保持。

G9-Bでは合成契約33件がPASS。実原資料の追加読込0、モデル実行0、最適化更新0。実用上意味のある差、必要な有効支持数、公開判断は未決。承認と支持境界を確定するまで実学習はHOLD。

![G9B_QA_STATUS](G9B_QA_STATUS.png)

## 研究責任者の記入項目

| ID | 利用権 | 判断 |
|---|---|---|
| N-01 | UNKNOWN | 現行13項目と実データでの役割を採用するか。年代不明を許容するか。 |
| N-02 | UNKNOWN | 2017 TOAと季節偏りを研究目的に許容するか。10/20m支持を区別した評価を採用するか。 |
| N-03 | UNKNOWN | 100m相対LSTを別の感度分析として追加するか。2016–17年の時間・観測日支持を承認するか。 |
| O-01 | HOLD | H27形状かPLATEAU形状の片方を選ぶか。属性を許可する場合は項目と対象範囲を指定する。 |
| O-02 | UNKNOWN | 2020調製・2021公表の形状を後年文脈として使うか。 |
| T-01 | HOLD | 1,748件から使う列・除外値・時間上の意味を選び、閉域での処理を認めるか。 |
| T-02 | HOLD | XLSを別候補とするか、監査参照だけにするか。対応の根拠と保留件を指定する。 |
| T-03 | HOLD | 分母・系列・収録範囲を説明できるか。語彙が教師情報の代理にならないか。 |
| T-04 | HOLD | 当時観測・計画・後年解釈を区分した上で、どの主張をどの支持で使うか。 |

## 参照資料

- [G9正式指示](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G9/G9_MPS_AND_SOURCE_ADMISSION_HANDOFF_20270102.md)
- [G8権利判断表](https://github.com/wyan60/LIT/blob/28b8ee84eb2774c3fb42701c76557573587bb27b/LIT_Phase5_Local_GeoFM/G8_20270102_080401_1dc1725e/SOURCE_ADMISSION_MATRIX.csv)
- [C11/C12既存検証再利用](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md)
- [国土地理院 基盤地図情報](https://service.gsi.go.jp/kiban/app/help/)
- [Copernicus Sentinel 利用条件](https://cds.climate.copernicus.eu/licences/ec-sentinel)
- [Cloud Score+ 利用条件](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED)
- [USGS Landsat 利用条件](https://www.usgs.gov/faqs/are-there-any-restrictions-use-or-redistribution-landsat-data)
- [PLATEAU FAQ](https://www.mlit.go.jp/plateau/faq/)
- [筆ポリゴンの利用規約](https://www.maff.go.jp/j/tokei/porigon/attach/pdf/hudeporidl-1.pdf)
