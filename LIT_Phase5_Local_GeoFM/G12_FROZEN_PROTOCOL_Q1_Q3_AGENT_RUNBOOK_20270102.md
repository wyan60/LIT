# LIT Phase5 G12｜Q1–Q3固定プロトコル地域間再現性検証・Agent実行指示書
**2027-01-02／Phase5 G10包括研究実験許可適用／新しいMac Agent実行は未開始**

## 0. 研究目的と前工程からの継承
G11-NEXT `next_geo_v01_20270102_112641_afb7ae96` にてQ0（345 train、86 heldout、seed42）で64D、2層、4heads、3アーム×60更新=**180 real MPS optimizer updates PASS**。地形・H27建物・農地筆を保持し、近傍S2を隠すGEO条件で二群同時・二群段階は訓練平均より raw/field-scaled MSEとも改善。しかしこの mask mix（可視8、地理6、クエリ2）はQ0分析後に設計されており、**Q0は探索的な結果**。今回はその仕様を変更せず、別地域のQ1–Q3での再現性と、64Dの豊かな空間表現を検証する。

**最重要：G11の `train_g11_next.py` の `read_inputs` は元G10 Q0専用 `431×13×36`、heldout86、train345に固定されている。G11のランナーをQ1–Q3にそのまま使い回すとQ0を再学習してしまう。** G12で別版の fold-specific 入力準備コードとfold IDの厳格な照合が必要。G10/G11の旧Run、モデル・台帳・検証済み原本は更新禁止。

## 1. Agent起動後の対象
- Master Catalog `README.md` と `MANAGEMENT_POLICY.md` を一度だけ確認し、必要な該当レコードのみ。再ハッシュ・バイナリ原本の全件探索なし。
- 原本はG7の承認済み**閉域**prepared natural raster/vector objects、G10 `prepare_g10.py`、G10 model/metric policy、G11 `model_g11.py`、`evaluate_g11.py`、`train_g11_next.py`、`G11_NEXT_EXPERIMENT_PROTOCOL.json`、Mac native G11 NEXT実行マニフェスト及び既存C11/C12品質評価を参照。
- 旧モデルを再学習・上書きしない。G12は**新しいfoldのラン単位**で新規計算が必要だが、旧G4/G5/G7検査とC11/C12前処理は再実行しない。
- 本工程の研究実験は研究責任者が一括許可済み。形式的な「はい」「次へ」は求めない。私的原データ・チェックポイントを公開配布しない。

## 2. G12-A｜確認的実験の事前固定とデータ設計
実際にQ1,Q2,Q3の入力を作る**前**に `G12_PREREGISTRATION.json` を新規作成し、そのSHA/commitを先に保存・固定：
- 対象 fold Q1–Q3、64D Transformer (2layers,4 heads)、1 seed 42、各アーム60更新、batch16、同じAdamW lr0.001。マスク割付は[VISIBLE8, GEO6, QUERY2]、複合段階切換 step30、各fold内3アームの同一初期値・同一sample draw/mask schedule。
- 入力はPhysical13とS2 10観測（PC1–3禁止）、H27を建物基準、Fude2021筆形状のみ。PLATEAU/LSTは感度候補だが**今回のQ1–Q3主比較に追加しない**。テキストは実Q0でeligible heldoutが0だったので、三群を架空データで埋めず別工程。
- **研究の主評価**：TARGET_HIDDEN_GEO_CONTEXTでの10 S2バンド raw MSE・train-scaled MSE（各bandの改善/悪化を含む）とtrain-only mean baseline/同一地理情報での参照手法。VISIBLEとNO_CONTEXTは副評価。定性的な地域パターンの意味は別分析。1 seed×3foldは不確実性の推定に限界があるため統計有意や一般化を言い過ぎない。
- 事前に成功条件を計算に先立ち記録する。少なくとも **rawとscaled両MSEの3fold中何foldで改善するか、各fold最悪の値、自然のみと二群とのpaired差、10 bandごとの改善内訳、GEO条件のeligible nとcoverage**。数値閾値を後出ししない。僅差は意味ある優位とは呼ばない。
- fold Q1–Q3は**事前のQ0設計/研究過程で手法検討に用いた可能性**があるため、完全未見データによる厳格な外部確認とは呼ばず、`FROZEN_PROTOCOL_CROSS_FOLD_REPLICATION`と記載。Q1-3を見てモデル調整した場合は同じfoldで確認的と呼ばない。

## 3. G12-B｜Q1–Q3実入力を非破壊で準備
- G7の4fold SHAを継承し、Q1,Q2,Q3個々で **train/heldout/purge** を新規選択。G10のQ0を流用しない。各foldでS2 native10/20mの補間元寄与、地形最大近傍（G10 56セルの保守的窓）、ポリゴン本体と30m文脈をtrain/test間で分離。利用できるS2近傍に予測対象や重複原画素のリークがないことを必要十分な否定テストで確認。旧G10/Q0のsplitやtrain-only mean/stdを絶対流用しない。
- G10の10セル間隔は比較条件として保持。地理的sample数がfoldによって不足・極端な構成差になる場合、事前固定の最低 eligibility に抵触したfoldだけ `HOLD`、後付けの地点選択で有利なものを選ばない。
- Q1–Q3で各foldの正しいtrain-only norm、同じ10 band targetと三群中**二群の自然/地物token**を形成。 `G12_FOLD_BINDING.json` にfold ID/元mask hash/processed source hash/normalizer hash/anchor support proof/対象 nを残す。Private source/個人地理座標を外に出さない。
- 完全な支持が得られなければ問題を隠して数値を出さず、対象foldを `HOLD_SOURCE_SUPPORT`として記録し、他foldは進行。

## 4. G12-C｜MPS上で3アーム比較・不要な反復禁止
- Mac通常ユーザーターミナルの **`~/miniforge3/envs/lit_p5_mps/bin/python`** でMPS。Codex制限サンドボックスからtorchがXbyak Error(11)となるのは確認済み。MPSをCodex内で強引に起動しようとせず、Codexが`run_g12_native.sh`等の非対話ランナーを作る。通常Macターミナルから実行できる場合のみ真のMPS PASS; Agentが起動できなければ`WAITING_FOR_NATIVE_TERMINAL_EXECUTION`と正確に報告。大規模conda再導入はしない。
- 実行前に`--check`でfold ID/eligibility/valid mask/target leakage/合成否定QAを確認。各fold NATURAL_ONLY / TWO_GROUP_SIMULTANEOUS / TWO_GROUP_STAGED各60更新=**1fold180、3fold最大540新規更新**。G10/G11 Q0は再実行しない。別のseedや128D、PLATEAU/LST感度は最初のQ1–3が成立するまで行わない。
- 同一初期値/SHA、sample order/SHA、mask schedule/SHA、source variant/geometry support、field-target/normalizer、score eligible sampleを同一foldで一致させる。G11学習時に用いた`np.where(use,x,0)`とsrc padding maskを固定。推論結果はblind, geo-only, visibleの3条件。Source/maskの仮説を見た後に調整しない。
- テストがFAILなら該当foldのみ停止、他foldは続けられる。ただし結果が良くないことをFAILとはみなさない。改善なし・標準化で悪化・低有効ランクは負の科学的結果として保存。

## 5. G12-D｜64D地理構造分析と真の評価
- 4foldのQ0探索/Q1–Q3固定版の結果を分けて表示。Foldごとに10band raw/scale MSE/MAE、visible/geo/no-context、no-learning baselines、worst fold、paired差を表とグラフで提示。Q0後のマスク決定による選択バイアスを明記。
- 学習済み64Dの空間的な**effective rank**、潜在成分分散、近距離/遠距離ペアの類似性、入力群を外すアブレーション、地理情報の元のカテゴリに依存しない地域差、未知地形条件の誤差を診断。64Dという出力サイズと実情報次元を混同しない。既存AE・H27土地利用は学習入力/教師にしない。独立検証用に利用する場合は、学習と評価の素材共有に注意。
- **表現の地理的解釈はS2回帰誤差だけでは証明されない。** 地域区分の階層性、境界、空間的同質性・異質性を科学的に観察するための追加結果は後工程で実施可。正の予測性能だけで自動形成した景観区分が成立したと主張しない。
- Q1–Q3が支持漏洩なしで成立したら、Q0探索と異なる定性的パターンの有無を記録。まず結果を分析してから大規模/別地域/複数seedへの拡張を判断する。

## 6. 保存・検収・報告
- 新しい`G12_<timestamp>_<id>` runに事前登録設定、fold別Run manifest/eligibility/support QA、MPSランタイム、loss csv、結果json/csv、潜在rank、input/weights SHA、checkpoints restricted を保存。元のG10/G11/Phase3・4は無変更。
- 図表入り自己完結HTML（画像base64と原図のbyte SHA照合）、PDF・MD、PNG/SVG、runコード、CSV、SHA256SUMS、source-safe ZIPを生成。Mac privateに学習チェックポイント、座標、私的テキストを維持。GitHub `LIT_Phase5_Local_GeoFM/G12_<run_id>/`、Google Drive適切な権限、Master Catalog ASSET/LOCATION/AUDIT、Issue #80へ保存・回読。ブラウザ表示未検証ならPASSとしない。
- 最終報告はG12-A/B/C/D別に`PASS/NOT_RUN/HOLD`、実際のfold sample、実更新数、wall time、漏洩防止、raw/scale MSE、地域間ばらつき、embedding rank、学術的限界、次の研究課題を報告する。
- 研究責任者の内部実験包括承認を引き継ぐため形式的な許可待ちは不要。ただし元データの公開・機密漏出・既存原本の破壊・他者の利用制限が明らかな場合は当該処理のみ止める。

## 7. 現在の状態
このG12指示書はGitHubに保存されるが、**MacのCodex Agent自体は未起動**。Q1〜Q3入力作成・学習・評価はまだ行っていない。G11-NEXT Q0のみが実際に完了。
