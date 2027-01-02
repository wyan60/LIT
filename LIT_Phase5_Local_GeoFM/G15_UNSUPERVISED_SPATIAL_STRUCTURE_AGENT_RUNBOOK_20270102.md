# LIT Phase5 G15｜独立Local GeoFMの内部空間構造・異質性検証 — Codex Agent正式指示書
**2027-01-02 / G14後継 / 研究責任者によるPhase5内部研究包括承認を継承 / この指示書だけではAgentは未起動**

## 0. 研究目的と決定
G14の科学的結論 `INDEPENDENT_REFERENCE_UNAVAILABLE` は正式な負の検収結果。1954/2000土地利用や旧谷戸8ポリゴンは存在するが、G12時点での**独立した境界の位置・時点・観測意味**を保証できない。G14を掘り直すのでなく、G15では**独立の境界正解ラベルなし**に、保存されたLocal GeoFMの潜在空間そのものの連続性・多様性・分節・複合系による変化を調べる。ラベルを使わずに地理的構造の存在を診断することと、実際の意味ある景観区分の独立検証は別である。

G12の元学習9モデル・540更新、G13の264点×各モデル×3条件=27件の64D配列、元の予測/アブレーションを**再利用**。原則、新しいoptimizer stepもcheckpoint再推論も0。先行C11/C12、G4–G14の技術検証を繰り返さない。

## 1. 最初の参照・来歴
1. Master Catalog `README.md` と `MANAGEMENT_POLICY.md` は最初の一度のみ。必要なDATASET/REFERENCE/ASSET/LOCATION該当行とG13/G14に限定して参照。
2. G12 `G12_20270102_113825_748f0c01`：Q1 90 / Q2 84 / Q3 90の保留点、Fold-specific 64D重み・元のQ1–Q3 source support、seed42、各arm60更新。Mac restricted Q1–Q3 native_v1 *restricted_predictions.npz と各 *_LATENT_AND_ABLATIONS.json。
3. G13 `G13_20270102_121353_65eabc20`：G13_LATENT_RANK_CROSS_FOLD、G13_DISTANCE_BINS、G13_GEO_SPATIAL_DIAGNOSTICS、G13_SOURCE_ABLATION_METRICS、既存PCA・位相、private疎点PC1図。G13成果を再集計しない。必要な追加指標のみ。
4. G14 `G14_20270102_123742_a69254b4`: 11独立参照候補うち適格0、境界ペアNOT_RUN、G14の独立性に関する留保を変えない。G14のMaster Catalogは独立追補のみ、共通台帳統合HOLDとして扱う。
5. 参考データを元のモデル学習ラベルへ逆流させない。AE、Global GeoFM、H27土地利用の分類、KC/ontologyは学習・教師・clustering初期値・評価真値にしない。

## 2. G15-A｜事前固定・情報量と被覆の検査
- 既存64D arraysの実体をread-onlyで所在確認。G13が保存したSHA/manifestを使用。Q1–Q3は別々のモデルが学習したため、同じ64次元の軸やPCAのPC1をモデル間で同一視しない。Fold間の潜在ベクトルを直結して一つのクラスタにしない。
- 潜在64Dの情報量：eigen spectrum、effective rank（Shannon exp）、PC1/3/10分散比、near/far cosineとEuclidean、pair sharing、空間距離依存をG13で既検証済みとして参照。G15ではモデルごとの**新しい仮説**を元指標に追加する（例：位置距離を制御した隣接/非隣接のlatent差、均一化度、最近傍安定性、地形/建物・筆地差条件付きの潜在距離）。
- 現在のheldout anchorは10m格子上**100m間隔の疎な点**（G10/G12 stride10）。1foldで84〜90点。地図上の隣接は原則100mであり、10m空間境界や10m patch continuityを直接観測したと呼ばない。現在の有効ランクGEO二群1.83–2.84は重要な制約。高次元64の名目と実変動の次元を区別。
- 実行前に新しい`G15_ANALYSIS_PROTOCOL.json`を固定する。閾値/尺度/対象選択は保存潜在の可視化を見た後に都合よく調整しない。Q1–Q3の探索的・1seed、共有訓練領域という限界を記録。

## 3. G15-B｜教師なしの地域内部構造と二群の違い
- 使う潜在配列は原則`TARGET_HIDDEN_GEO_CONTEXT`、対照にVISIBLE/NO_CONTEXT（no-contextは変動なし）。各fold×armで空間距離階級に条件づけた潜在距離分布、局所空間自己相関/100mグラフ、局所異質性スコア、条件づけたterrain差・built/parcelsの文脈差、近傍接続性を分析。
- クラスタリングを行う場合は**各foldごと**にk値を狭い事前範囲で扱う仮説テスト／安定性評価とし、予めkを地理的正解カテゴリ数に合わせない。KMeans・HDBSCAN等をblindly採用せず、低rank・少標本に合わせて、クラスタ数の敏感さ・空間断片化・未分類率を報告。教師なしクラスタは「探索的潜在構造」であり**2015/2017の実景観区分確定図ではない**。
- 同じfoldの自然のみ vs 自然＋建物・筆地について、潜在点ペア距離順位の変化、within local-vs-far、形状属性で条件づけた差、k8回帰ベースラインとの関係を比較。潜在情報が建物・筆地に同調するのは入力から予期可能なので、独立の地理的発見と混同しない。
- 入力群効果の判定は、**G12に存在する学習時の二群アーム比較**と、**同じ重みでのG13推論時drop-h27/drop-fudeアブレーション**を区別。学習での因果効果を実測しないなら断言しない。
- 代表点や厳しい境界仮説を後付けで選ばない。局所正規化と地形差/距離のマッチ条件を事前固定、疎点の影響や折重複を提示する。地理的類型名は不確実なままにし、Local GeoFMが形成したまとまりを`latent group candidate`として扱う。

## 4. G15-C｜次に必要な「全域表現」設計判断
- 64Dが地理的同質性・異質性を本当に表すか判断するため、現在の264疎点で見える範囲と**約16.7万の10mセルへの推論はまだ未着手**を区別。
- G15既存チェックポイントを利用して新たな10mアンカーへ展開する可否の**実装設計**（必要な元トークン供給、モデル receptive field、時点/native support、境界マスク、欠損、計算コスト）を提案。今回ただちに全域predictionやクラス地図を作らない。G12モデルの学習目的が中心S2回帰であるため、64Dの意味的豊かさの不足を目的関数の問題と切り分ける。
- 局所構造で十分な結果が見られなくても負の結果として記録。必要なら次工程の研究仮説（例：地域同質性/対照学習、空間距離に対する関係学習、テキストの区域支持、教師なしobject-conditioned objectives）を1–2案に絞り、以前のP5-03自然系のみモデルに戻る反復を避ける。
- G14独立境界未入手は別Open Issueとして保持。新しい境界推測・C12地形閾値の真値化は禁止。

## 5. G15-D｜成果と保存
- 新規Run `G15_<timestamp>_<id>` の`G15_ANALYSIS_PROTOCOL.json`、`G15_LATENT_PAIR_CONDITIONAL.csv`、`G15_SPATIAL_HETEROGENEITY.csv`、`G15_CLUSTER_STABILITY.csv`（クラスタしない場合NOT_RUNを記載）、`G15_CROSS_ARM_COMPARISON.csv`、`G15_FULL_GRID_FEASIBILITY.json`、`G15_METHOD_LIMITATIONS.md`、RunManifest、SHAとQA、SVG/PNG原図、図版埋込自己完結HTML＋PDF＋MD報告。
- Mac owner-only restricted に元座標、per-anchor 64D、チェックポイント、個人・研究原資料を維持。公開GitHub/Driveはsource-safe aggregateと匿名図のみに限定。点地図が厳密な位置を露出する場合は非公開とし、公開は距離帯分布・集計などに代える。
- GitHub `wyan60/LIT/LIT_Phase5_Local_GeoFM/G15_<run_id>/`、Drive適切な権限フォルダ、Master Catalog ASSET/LOCATION/AUDIT、Issue #80へ完了記録。G14でのGitHub blob権限拒否に遭遇した場合、同じcallの無限反復は禁止。許可済みローカルgit/connectorを試し、登録できない台帳は別追補と未統合状態を明記。保存済み原研究成果は上書きしない。自己完結HTMLの画像byte SHA、PDF図版検収、Drive/GitHub回読、ブラウザ表示の検収状態を別々に記録。
- Codexからtorch importがサンドボックスXbyak EPERMとなる場合は`numpy`による既存NPZ解析で進行。学習更新・新しいweightベースの推論を行っていないなら0と記載。
- 研究責任者の包括研究実験GOのもと、非破壊作業の途中GOは不要。科学的に不十分な点は明記する。資料不存在と不適格と接続不能を別の状態にする。
- 最終報告には **「何が本当に新しく分かったか」**（既存G13の言い換えではなく新しい統計・可視化と否定結果）、fold×モデルの具体的数値、地域の意味に結び付く根拠の強さ、次に必要な検証だけを示す。

## 6. 現時点の状態
G15 Agent実行指示書準備。**G15の分析／新規クラスタ／全域推論／新学習はまだ実行していない。** G12/G13の成果は固定・保存済み。G14適格独立境界0件の判断を継承。
