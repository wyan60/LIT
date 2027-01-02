# G20｜学習目的のみを変更する統制実験：S2再構成 vs. 表現分散維持補助損失
2027-01-02 / VERSION 0.1 / PROTOCOL_DESIGN_READY / EXPERIMENT_NOT_STARTED

## 科学的問い
G19（`G19_20270102_165400_82fe9361`）でQ1可視ランク2.62/GEO1.33、Q3 GEO窓内1.31–2.03、256中心pooled2.36、窓平均を除くと2.98、窓平均差が総変動の61.3%、PC1除去後も近傍・農地筆情報が残ることを確認した。低ランク化をS2再構成目的に因果的に帰属できない。G20は**同一入力・アーキテクチャ・マスク・初期値・optimizer・学習抽出順を固定し、損失関数だけを変更する**小規模な識別実験とする。

## 比較条件（事前固定）
- **CONTROL**：G12 `TWO_GROUP_SIMULTANEOUS` と同じS2再構成MSE。原則はG12凍結済みチェックポイントと学習/評価記録を利用し、再学習しない。G20実装がG12と一致することは前処理・初期weights・最初のforward/loss・mask SHAで非破壊確認する。ベースラインの新しい学習実行が必要かはpreflightで理由と共に記録し、モデルを上書きしない。
- **VARIANCE_AUX**：同じS2再構成MSEに**target-freeの表現分散維持補助損失**を加える。各minibatchでencoder出力`z\in R^{B×64}`の次元別標本標準偏差`s_j=sqrt(var(z_j,unbiased=False)+1e-4)`を取り、`L_var=(1/64)∑_j max(0,1-s_j)^2`、`L=MSE+0.01 L_var`。単位・係数は結果閲覧前に凍結。これは知識教師ではなく表現の崩壊回避を意図した**損失目的の変更**。実際のlatent出力をそのまま使い、後付けz-scoreや予測器構造変更は禁止。
- **入力は既存のG12 Q1/Q2/Q3 fold、G7派生13×36の13slots、G12学習専用正規化、種42、64D/2layer/4head、AdamW lr .001、batch16、60 updates/fold、同一8 visible+6 GEO+2 blindのmask**。Q0は使用禁止。NATURAL_ONLY、STAGED、128D、新しいmaskや追加モダリティは比較要因に入れない。
- `VARIANCE_AUX`には新しいモデル学習が必要。Mac標準MPSに限り、パラメータを変更しない事前登録・負例テスト・環境QAを先に実行。既存G12/checkpointは不変。**Mac Agentの制限環境でtorchのXbyak Error11が出た場合は推論・学習を実行したと偽らず、Mac通常Terminal用凍結run scriptを出力**。
- 単一seed、学習領域の重複、既往Q1/Q2/Q3の探索利用あり。探索的統制実験であり、統計的独立性や未知地域一般化は主張しない。

## G20-0: 先行実行・固定検収
1. `LIT_Master_Catalog/README.md`と`MANAGEMENT_POLICY.md`をAgentセッション開始時に一度参照。G12 prereg/コード/モデル/manifest、G19 report/数表を必要箇所だけSHA照合。既存C11/C12/Phase1–4データを再取得・全件再監査しない。
2. G12 `train_g12.py`のloss実装をチェック：`loss=(yhat-targets[ids.tolist()]).square().mean()`。同一Maskの二群同時モデル。補助損失を導入するために新コードを**別Runディレクトリ**に作る。モデルのencoder実装のfreeze SHAを記録し、forwardが返す64D latentと対応を確認する。
3. **最重要事前試験**：G12のsamples/categorical masks/train-only normalization SHA、input fold partition、模型初期化SHA、batch0のS2 MSEが一致することを確認。G20 CONTROLの既存G12実行を学習0回で再利用する際はoptimizerステップの一致に十分な既存記録とコードがあるか確認する。不一致の場合`HOLD_UNPAIRED_CONTROL`として原因を報告。既存baseの別seed/異なるmaskと比較しない。
4. 帰無・否定テスト：補助損失はラベル、heldout、KC、AEから値を読まない。訓練中のみに適用し、推論時には同じモデルAPI。全遮断/定数latentsで`L_var`が正か、gradient finiteか、B=16でゼロ分散時のNaNがないか、GEO maskのターゲット遮断を検査。
5. **数値を見る前**に事前登録、コード、baseline pin、loss coefficient、解析指標・成功基準をSHAで固定。研究上の変更は新バージョン・理由付き。後付けのlambda調整は禁止。

## G20-A: 比較学習と評価
- 3 foldsのVARIANCE_AUX新モデルを各60 optimizer updates、合計180 updates（CONTROL再利用）。MPS実行のRun ID、時刻、実環境、checkpoint/input/mask SHA、損失別推移、train/heldout分離、GPUのfiniteを記録。
- 固定heldoutで`TARGET_HIDDEN_GEO_CONTEXT`（主）、`VISIBLE_NEIGHBOR`（副）、`NO_CONTEXT_BLIND_CONTROL`（collapse対照）の予測とlatentを取得。G12と同じ10 S2バンドのraw MSE/MAE、train-scaled MSE/MAE、train-mean・visible-neighbor・k8対照を同一fold条件で比較。
- rank指標はG19の`effective rank=exp entropy`、PC1、PC3、scaled sensitivity、numeric rank。対象集合と中心化の単位を一致させる。rank上昇は**目的達成の一要素のみ**であり、出力をランクだけで採用しない。
- 既存Q3 4窓・G17 Q1 96中心の追加推論は、**heldout/学習抽出との関係と固定モデルの外部アプリケーション可否を先に登録した上で**独立の診断とする。本初段ではG12の固定heldout標本だけで主要比較を完了できるため、アーカイブ96/256中心に合わせ込む評価を必須にしない。
- 予測精度とのtradeoff：既存BASEに比べGEO raw + scaled MSEの悪化が各foldで5%を超えれば警告。補助損失のrank改善が2/3 foldsで確認でき、かつどのfoldでもGEO両MSEの悪化が5%を超えない場合は`DESCRIPTIVE_RANK_GAIN_WITH_BOUNDED_PREDICTION_COST`候補。raw/scaled MAE、PC1、地理的近傍/地形関係が悪化したケースも全件報告。正式なモデル採用は別ゲート。
- no-context maskの全点同一表現は入力依存がないため、新補助損失でもランクを持たない可能性が高い。collapseを失敗として処理せず対照として記録。
- G17/G18/G19での既存順位相関を新モデルの正解・教師・選定基準には使用しない。地理的構造はあくまで追加診断。Q1/Q3 latent axesは別foldで直接比較しない。

## G20-B: 結果固定・学術判断・保存
- 損失別、fold別、mode別10バンド精度、rank/PC1、実トレーニングアップデート、再現性、陰性結果を図版入り報告（PNG/SVG原図＋Base64埋込HTML＋PDF＋MD）、CSV/JSON、コード、ZIP、SHA256SUMSに収録する。
- 結果固定後のみKnowledge Coreで事後解釈。新モデルをLIT-AE、Knowledge Core、凍結Workbench/Viewerへ移行しない。
- G19の`H4_OBJECTIVE_COMPRESSION=NOT_IDENTIFIED`を遡及変更しない。G20成果は独立の研究比較。L_varが「64Dの多様な地理的知識」や独立景観分類精度を改善したとは**rankだけで主張しない**。G14の`INDEPENDENT_REFERENCE_UNAVAILABLE`、分類精度`NOT_TESTED`を維持。
- 非公開のcheckpoint、詳細入力、元座標、点別latentはMac/所有者限定保存。公開可能な集計・コード・指紋のみGitHubに新規版で格納。既存Drive GeoAI Platformに正式保存しMaster CatalogのASSET/LOCATION/AUDIT追補。GitHub・Driveで再取得しSHA/ZIP CRCとHTML内包図版を照合。保存検収`ARCHIVE_PASS`と科学採用`HOLD`は別扱い。
- Agentにはpreflightから実行可能な診断・非破壊の準備・報告・保存を委任。通常Mac Terminalが必要なときは**1個の固定ランナーと、その成功後にAgentが自動回収する工程**を用意。前段を終える前にMacユーザーへ不要な手作業を求めない。Agentの起動/実学習はログが存在するまで`NOT_STARTED`。

## 最終記録
- status: `PROTOCOL_DESIGN_READY`, `AGENT_NOT_STARTED`
- Original reference: `LIT_Phase5_Local_GeoFM/G19_20270102_165400_82fe9361/G19_REPORT_JA.md`
- G12 source: `LIT_Phase5_Local_GeoFM/G12_20270102_113825_748f0c01/{train_g12.py,G12_PREREGISTRATION.json}`
- Future G20 science: compare bounded change in objective; no claim of full model causality / external validation.
