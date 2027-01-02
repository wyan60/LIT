# Phase5 G16D — C11派生10m製品による小規模タイル推論・入力同一性検証
2027-01-02｜実行状態: 準備完了・Mac実データ未実行

## 継承
G16AのMac MPS再現はPARITY_PASS（Q1 TWO_GROUP_SIMULTANEOUS、90点×3条件の64D、17,280成分FP32ビット一致）。G16Bは6,360適格10m中心と306候補ペア。G16Cは96中心のH27建物/Fude農地筆のコンテキスト一致と、32重複中心の地物スロット完全一致を確認。G16C旧SUPPORT_HOLDはその時点の判定履歴として維持する。

研究責任者による2027-01-02の訂正：既存のC11検証済みGEE派生10m分光製品を使う限定的な技術推論は、元20mバンドの個別原画素寄与/重みを再構成できないことだけを理由に停止しない。詳細来歴は`NATIVE_CONTRIBUTOR_NOT_RECONSTRUCTED`と記すが非停止。分光ネイティブ20mを10m独立観測と見なさない。他の検収済みデータにも同じfitness-for-purpose原則を適用する。

## 指示（既存資産再利用・非破壊）
1. Mac上の既存`G16_20270102_134812_1a1cc9d6/restricted/native_parity/NATIVE_PARITY_RESULT.json`、`g16b_support_preflight/RESULT.json`、`G16C_20270102_143329_cd6c9900/restricted/TILE_SELECTION.json`、`BOUNDED_QA.json`、`G10_OBJECT_SLOT_QA.json`を回読。原本・共通SHA再監査を反復せず、必要fingerprintだけ照合。
2. 選定済み2枚の8×8タイルと結合96セル（重複32）を使用。新規のタイル探索・差し替えは行わない。
3. G7の地形13バンドとC11の派生10m分光10バンドを既存格子で参照し、G12 Q1の訓練時正規化、G10のOFFSETS/地物`features`、G12のslot_mask/トークン順を変更せず13×36入力を各窓独立に構築。3つの窓の32共通中心で入力全成分とmask完全一致、finite/有効支持、train/heldout/purge・halo整合を検査。モデル入力QA不合格なら推論しない。
4. PASS時だけ既存Q1 TWO_GROUP_SIMULTANEOUSチェックポイント1本を通常Mac MPSで読み込み、`inference_mode`と`eval`でA/B/結合各窓を処理。既存3コンテキスト（visible/geo/blind）の64D埋め込みを比較：成分`atol=3e-5, rtol=2e-5`、cosine distance `<=1e-6`、各32セル。これはG16事前固定値。差分・不一致・除外を記録。追加学習0、全域167245セル推論禁止。
5. 元座標、私的原本、checkpoint、64D配列はMac restrictedのみ。新しいRun IDの別版に技術報告（図版自己完結HTML/PDF/MD、図版原本、CSV、SHA、コード）を作り、GitHub・所有者限定Drive保存、Master Catalog ASSET/LOCATION/AUDIT追補と実体回読、Issue #80に実測結果を追記。旧G16C報告に上書きしない。正式な景観分類精度はG14独立境界が得られないためNOT_TESTEDのまま。
6. PyTorch importがCodex環境でXbyak Error 11になる場合のみ、通常MacターミナルでネイティブMPSコードを実行し、その結果を引き継ぐ。工程を毎回HOLDせず、実質的な入力不整合の場合だけ停止。

## 実行証拠の水準
この文書は実装・実行の指示であり、G16D推論PASSを示すものではない。Mac上の実証前に実測値を作らない。実行中の依存エラーは理由を明記し、凍結環境を無断変更しない。

## 参照
- `LIT_Phase5_Local_GeoFM/PHASE5_DATA_REUSE_AND_HOLD_DECISION_POLICY_20270102.md`
- `LIT_Phase5_Local_GeoFM/G16C_C11_DERIVED_PRODUCT_GATE_CORRECTION_20270102.md`
- `LIT_Phase5_Local_GeoFM/G16C_20270102_143329_cd6c9900/`
