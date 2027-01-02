# LIT Phase5 G11 | 保存済み180更新の再評価・真の地理的外挿プロトコル
**2027-01-02 / P5-G10-DIRECTOR-RESEARCH-GO-20270102 包括実験許可適用 / Agent委任指示**

## 目的
G10 `G10_20270102_095657_2c1bd9eb` Q0 の実学習3モデル（合計180実データoptimizer更新）を**追加学習せずに**科学的に再評価する。目的は自然→複合の情報寄与、段階投入と同時投入の小差、未知地域への地理的外挿能力を、適切な入力可用性の下で判定できるようにすること。既存G10の全入力ゼロ blind 評価は**NO_CONTEXT_BLIND_CONTROL**と改名する。新しい論文的成果や科学的性能を事前に宣言しない。

## 1. 出発点と厳格な再利用
- 最初に `wyan60/LIT/LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を1回参照し、関係台帳の該当レコードのみ読む。G4/G5/C11/C12/G7/G8/G9の繰返し探索・SHA再検査・再作成は行わない。
- 正本：[G10 run directory](https://github.com/wyan60/LIT/tree/7ede72b146e17b0959120f7027bbef7df4289aa1/LIT_Phase5_Local_GeoFM/G10_20270102_095657_2c1bd9eb)、[最初の科学的解釈](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G10_NATIVE_MPS_Q0_SCIENCE_INTERPRETATION_20270102.md)。本研究責任者のMac上 `$HOME/LIT/LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/` の `restricted/pilot_ready.npz`、`restricted/prepared_binding.json`、`restricted/native_20270102_110202_c43c686d/{MANIFEST.json,*_metrics.json,*_loss.csv,*.pt}` を読み取り専用で使う。パスが異なる場合は登録所在を探す。ソースの原始データ探索/再取得はしない。
- 最新Mac実行：`G10_1_NATURAL` 60, `G10_2_SIMULTANEOUS_TWO_GROUPS` 60, `G10_4_STAGED_TWO_GROUPS` 60、合計180 real updates。可視MSE natural 0.0004969376、simultaneous 0.0004678285、staged 0.0004664120、no-learning 0.0006106762。no-context blind MSE natural 0.0006873384、simultaneous 0.0006579818、staged 0.0006601768、train-mean baseline 0.0006297774。**一fold・seed42・86heldoutで結論は暫定**。
- 学習重みは秘匿のまま `torch.load(...,map_location="cpu",weights_only=True)` 等による安全な state dict reader を利用。pickleで任意コードのロードを許す実装を避け、チェックポイント実体の記録済みSHAとヘッダー/アーキテクチャを確認してからmodel.load_state_dict; 全改変は新しいG11コード/ログに保存し元チェックポイントは上書きしない。
- コード: G10 `train_g10.py`に同等の64D/2layers/4heads Encoderがあり、13 tokens内の位置 0=中心Physical13、1–4=近傍S2観測、5–7=H27建物（3候補）、8–10=農地筆（3候補）、11–12=文字（今回は不使用）。`active_slots`でgroupsが有効化される。G10 `blind` は `selected_mask(...,blind_rows=hide)` により**全入力トークンがFalse**になり、learned queryしか残らない。

## 2. G11-A: 機械的な既存成果回読・評価
1. 私的G10 `MANIFEST.json`、3×60学習曲線、3×per-arm metrics、3チェックポイントSHAとenv・fold/source指紋の**既存の値**を一度だけ読み、実行の整合を確認。必要な再検証はチェックポイント読込と推論に限る。
2. 10 S2バンド毎に raw MSE/MAE、`fold_scaled_mse` の寄与、baselineとの差、改善・悪化のバンド数を並記。段階と同時で raw MSEの順位が微差逆転する理由を**バンド別スケール/標準化重みの具体的な値**から説明する。予測出力を勝手に書き換えず、集計誤差・標本の違い・異常値も検査。
3. 64D潜在表現のQ0 heldout near/farコサイン・S2距離との対応を既存メトリクスから回読。**形状・地域区分の独立ラベル評価はまだ行っていない**と記す。図版は実測値を使い、分布が取得できない場合は数値表だけにする。

## 3. G11-B: 学習済み3モデルの評価専用プロトコル（**optimizer 0**）
G10 `pilot_ready.npz`とチェックポイントで、同じ86件Q0保留中心・同じS2 10ターゲットを3条件で**追加学習なし**で推論する：
- VISIBLE_NEIGHBOR: G10既存と同じ、使用可能な近傍S2（slots 1–4）及び自然・複合トークン。学習時の入出力可用性を維持した局所補間タスク。
- **TARGET_HIDDEN_GEO_CONTEXT**（新規、本来の地理的支持の初期検証）：slots 1–4のS2観測近傍を**必ず全False**にし、slot 0の中心地形と、groups=2のモデルだけslots 5–10のH27建物・農地筆の独立した地物形態（有効・許容支持に限る）を残す。groups=1自然モデルは地形のみ。文字slots11–12は全False。**S2 target由来の直接/間接データを残さない**。学習元のtrain-only標準化、元のpartitionのsupport isolationを維持。独立地理情報が未知地域でも観測可能な前提と実際の利用時点差を明示。これは真にS2未知地域へ一般化できるかの候補評価であり、トークン情報分布が学習時と異なる（このmask条件でG10モデルはほぼ学習していない）ことも重要な限界。
- NO_CONTEXT_BLIND_CONTROL: 既存のall-masked、learned queryのみ、もとのG10 `blind`と一致することをテストする。
- 比較基準：train-only S2 band mean（元のno-context baseline）に加え、同条件で利用可能な**地形・地物の線形/ridgeなどの非学習またはtrain-only fitの簡潔な独立対照**を用意できるか検討。Ridgeを学習する場合はG11では明確に`BASELINE_MODEL_FIT`と区別し、元Transformer optimizer count 0を保持。比較では入力可用性・学習と評価の空間分割・標準化を揃える。
- 数値チェック：target hiddenのS2 slotsが0 valid、独立地形/複合は許可範囲でmask通り、全missing→NO_CONTEXTと必ず一致、ソース・holdout targetを置換しても地理的入力に影響しない否定試験、同一サンプル同一ターゲット、同一バンド重み、checkpoint fingerprint match。
- **注意：モデルに与えた位置表現**はG10のx slot 1–4にS2近傍相対offsetの2列を持つが、それらはslotsを隠すと情報も無くなる。地形slotに固定緯度経度は存在しない。未知地域への地理構造の意味解釈は別の可視化と外部の独立データ検証を要する。
- **重要：posthocのmasked-input試験で負の結果が出ても「転移不能」の確証にはならない。** 同じmask分布で学習させていないモデルに新しい入力条件を適用したため。次段階のG11-Cで学習時のgroup-aware modality-dropoutにより比較可能にする。

## 4. G11-C: 必要な差分モデルと次の実験設計
G11-Bを受け、もし独立geo-contextを使うモデルに性能を評価する科学的意義があれば、**新規別版**で S2近傍遮断と地形/複合維持を含む学習マスクスケジュールを設計。既存G10の3チェックポイント・コード・metricsは固定保全。まず単一foldで自然のみと二群（staged+simultaneous）同じseed/update budget/target/slot order/eligible group/mask scheduleで比較し、真正な空間blind評価とlocal interpolationを分離。必要ならGroupDropout割合を少数で事前固定。**無学習基準を繰り返し軽々超えることを目標化しない**。地域の同質性・異質性、ソース間関係・潜在64D地理パターンを検証する目的を損なわない。
Cの新規実学習は、自律許可のあるMac通常ターミナルでRunnerを確実に起動できる場合に限り、最小限の安全pilotを実行してよい。Codex制限付き実行環境の`hw.optional.floatingpoint` EPERM/Xbyak失敗をMPS故障とみなさず、許可済みMac環境のランナーを準備し、直接実行できなければ`WAITING_FOR_NATIVE_TERMINAL_EXECUTION`で止める。MPSに対するユーザーの再承認は要求しない。

## 5. G11-D 成果保存・独立検収
- 新しい `G11_<timestamp>_<id>` run下に `G11_POSTHOC_EVALUATION_PROTOCOL.json`、`G11_RAW_AND_SCALED_PER_BAND.csv`、`G11_THREE_CONTEXT_METRICS.csv`、`G11_CONTEXT_MASK_QA.json`、`G11_LATENT_DIAGNOSTICS.json`、`G11_RUNTIME_AND_ENV.json`、`G11_NEXT_EXPERIMENT_PROTOCOL.json`を保存。未実施をPASSとしない。
- Mac restricted にprivate checkpoint/予測行・元座標/ポリゴン/文章を保持。GitHub/Driveにはsource-safe集計、説明、脚注、図版・HTML/PDF・計算コード・SHAと再現コマンドだけを公開。C11/C12/G4〜G10の既存資産は上書き禁止。Drive権限と必要な出典表記を維持。Master Catalog ASSET/LOCATION/AUDITへ追記、GitHub/Drive回読とmanifest照合を実施。
- 実行計測時間・新旧最適化更新を区別。最小限の検査を除いて過去のQAを再実行せず、未確認事項はHOLDのまま列挙。
- 研究責任者向けに、既存Q0で何が改善したか、地理コンテキストを保持したとき何が起きたか、元入力の盲検評価が科学的に妥当か、新しい学習課題が必要か、拡大研究の優先順位を日本語で説明。
- **Agent指示書を作成しただけでは実行ではない**。MacのCodex起動後に実行ログを残す。停止が必要なのはソース外部公開・個人情報開示・元データ破壊などであり、通常研究分析の形式的承認は不要。

## エビデンス状態（この指示書作成時）
G10 Mac 3モデル180更新PASS、Q0可視近傍は無学習基準より18.6〜23.6%のMSE改善。既存の全入力blindは不十分な空間転移課題。**G11の評価コード・実推論・追加学習はまだ実行していない**。
