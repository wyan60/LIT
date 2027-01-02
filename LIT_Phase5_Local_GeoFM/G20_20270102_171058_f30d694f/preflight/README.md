# G20｜S2再構成 vs. 表現分散補助損失

事前検収版。G20_PRE_EXECUTION_LOCK.json に入力・評価対照・スケジュール・実マスク・モデルの照合を記録。凍結されたランナーは通常Macターミナルから実行する。既存G12への書き込みなし。学習は対応ゲート通過foldのみ。凍結結果は native_summary に自動回収する。

最終報告の生成は Mac lit の既存結果を回収した後、作図環境で `python3 safe/build_g20_report.py --native`。同一Run内の native_report に別版を生成する。推論と学習の再実行は不要。

G14 INDEPENDENT_REFERENCE_UNAVAILABLE、景観分類精度 NOT_TESTED、モデル採用 HOLD。閉域入力・重み・点別データは配布用に含めない。
