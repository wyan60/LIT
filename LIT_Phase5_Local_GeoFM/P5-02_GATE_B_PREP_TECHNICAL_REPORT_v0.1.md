# P5-02 Gate B実装準備・非破壊Dry-run仕様 v0.1

Date: 2027-01-01
Run: P5-02-RUN-20270101-GATEBPREP01
Status: GATE_B_PREPARATION_MATERIALS_PREPARED / GATE_B_APPROVAL_HOLD
Parent scientific decision: P5-02_DIRECTOR_GATE_A_ARCHITECTURE_A_APPROVAL_v1.0.md
GitHub Issue: #78

## 1. 今回実際に作成したもの
1. `architecture_a_shape_skeleton_v0_1.py`: PyTorch A案の**shape-only機能骨格**。10mのPhysical13用地理Encoder、Windowed/shifted attention、poolingによる粗い広域context、0初期化の独立Text Encoderを含む。セル埋め込み64D/128Dの出力形を定義した。原本ファイルに接続しない。Optimizer、学習ループ、保存Checkpoint・実際の地理検索は実装しない。**実素材の学習なし**。
2. `P5-02_GATE_B_INPUT_AND_SPLIT_CONTRACT_v0.1.json`: 入力配列shape、座標/欠測mask/正規化、文書token/出典/時点/geo-support、空間ブロック学習検証分割、ラベル漏洩禁止、8谷戸独立評価、資源制約の機械可読な仕様。
3. `P5-02_GATE_B_INPUT_SPLIT_AND_LEAKAGE_MATRIX_v0.1.csv`: 学習許可前に必要な15の条件と現状を、準備済み/検証必要/HOLDに分類。

## 2. 空間Transformerの設計と実装の境界
先行するGate Aは**A案の方式**を採用した。初期実装骨格は16×16以下も試験できるwindowed Transformerを装備し、shifted windowを**非循環のpadding**で行う。これにより研究領域の反対端を隣接として誤接続しない。欠測セルはattention keyから除き、全欠測windowには無効のsentinel tokenを挿入してNaNを避ける。無効出力はマスクでゼロとする。

ただし現骨格はSwin等の全階層の完全実装ではない。現在の広域文脈は平均pooling＋up-sampleの**簡易近似**であり、学習可能なcoarse-scale Transformer層、相対位置バイアス、文書-セルmulti-positive alignment、ソースを保持したdata loaderは別途必要。P5-02の正式実装が完成したとは主張しない。

## 3. 合成データの試験
GitHubに保存した元ファイルをこの実行環境で完全にダウンロードして実行したわけではないので、**ソース一体のfull smoke PASSは未宣言**。実行環境のPyTorch 2.10.0+cpuにて、9×11×64トークン、4×4 window、shift=0/2、missing maskと非循環パディングの**独立primitive実行**を行い、両shiftとも出力 shape一致・finite・欠測ゼロを確認した。これは一部演算部品の実行テストであり、実コード全体の検証ではない。

GitHubからreadbackしたPython skeletonに対して、学習/optimizer I/Oの禁止、Transformer/shift/pad/valid mask、Tensor dims、Text Encoder、source checkpoint不使用などの文字列・構造検査を別途行う。ソースの構文解析・実機Mac MPS検証・full model inferenceは別工程。

## 4. 計算量
Physical13現物431×402セル→173,262位置。全域Dense attentionでは、一headで約30,019,720,644 score、float32で約111.83GiB**注意スコア単体**。16×16の固定windowなら、全域をタイル化してもpadding後702 windows、約46,006,272 score/head、float32約0.1714GiB相当。ただし実際のpeak memoryはbatch/window実装方式、QKV・活性化・逆伝播・optimizer等に大きく依存し、32GB MacBookPro14のMPS training可否を保証しない。まず小さい合成Tensorから推定する。

## 5. Gate B解除前に必要な科学的承認
- P5-01で採用された研究内部利用と、個々の文字原本/元DEMに対する**直接学習権限・プライバシー条件**の区別。
- Spatial block splitの幅・空間bufferは**Attentionの実効受容野**によって定義する。タイルの隣接によるcontext漏洩、同一文書の段落をtrain/testへ分ける語彙リークを防止。
- 学習inputと正解label/hyperparameter選定の完全分離：既存LIT-AE、Global GeoFM、H27、8活動コア、2026/27 Knowledge Coreを学習教師にしない。
- Text Encoderをローカル文字資料のみから独立に学習する際の量的限界、地名記憶の検出、soft matchingの根拠、サンプリングbias。
- 学習目的関数の相対重み、token/windowサイズ、seed、64/128DとT0/T1/T2、対照B/Dと評価指標の承認。

## 6. 結論
**Gate Aの方式採用は維持。今回はGate Bの準備資料・最低限のコード骨格まで。** 実原データを用いた学習、checkpointや埋め込みファイル生成、PCA/谷戸実検索は未実施。元データとPhase3/4凍結成果は不変更。前工程の実測SHAとprovider SHAを混同しない。Mac GUI/MPS実機とDrive追加正式保存は未実施。
