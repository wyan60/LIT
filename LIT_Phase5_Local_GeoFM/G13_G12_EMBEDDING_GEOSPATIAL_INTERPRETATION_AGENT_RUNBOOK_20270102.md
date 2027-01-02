# Phase5 G13 | G12既存64D埋め込みの地理的解読（Agent正式指示書）
Date: 2027-01-02. Phase5研究責任者包括研究利用GOを継承。**G13未実行、学習更新0を原則**。

## 0. 目的
G12 Q1–Q3の固定プロトコル実データ9モデル（540 optimizer updates）の**実測**から、追加学習せずに、複合系入力の寄与と学習した64D空間表現の地理的意味・安定性を検査する。C11/C12で実装した景観解釈の方法・原本定義・評価注意事項を再利用する。ただし既存AlphaEarthの埋め込み・PCA・区分は一切学習・再評価の教師に使わない。事後の独立した解釈資料としてのC11/H27参照は、その独立性・循環性を明示した別工程でのみ使う。

## 1. 起動時の最小参照（冗長監査禁止）
- Master Catalog README・MANAGEMENT_POLICYを最初に一度参照、関連台帳行だけ選択。Phase5 C11/C12既往報告、G12事前登録と原報告 `LIT_Phase5_Local_GeoFM/G12_20270102_113825_748f0c01/`、G12 Mac `restricted/G12_NATIVE_AGGREGATES/G12_REPLICATION_SUMMARY.json`、Q1–Q3 `restricted/Q*/native_v1/MANIFEST.json` と各 `*_LATENT_AND_ABLATIONS.json`, `*_restricted_predictions.npz`, `*.pt`, `G12_CROSS_FOLD_PER_BAND.csv`, `G12_CROSS_FOLD_MODEL_METRICS.csv` を読取専用で使う。
- G12 run folder Mac: `$HOME/LIT/LIT_Phase5_G12_Runs/G12_20270102_113825_748f0c01`。まず所在・必要なファイル存在のみ、既存G12原本の大規模SHAやC11全変数の再計算はしない。
- G12 Mac結果：Q1,Q2,Q3すべて学習PASS、9モデル、540更新。二群（自然＋H27建物＋2021農地筆形状）は訓練平均比較でraw+scaled MSEとも3/3 PASS。自然のみはQ2で大幅悪化。段階投入の二群同時に対する優位は確認できない。Q2の強い地理k8参照には二群も達していない。
- 実行条件はG11-NEXT可視8/GEO6/no-context2、seed42、各fold60step, 64D、2層4head。G12 Q0の探索結果は複製・再学習しない。Q1–Q3学習時の訓練領域は互いに重複。誤差改善を「景観分類成功」に直結させない。

## 2. G13-A｜G12実結果の完全棚卸し（再計算最小）
- G12 `G12_REPLICATION_SUMMARY.json` を再集計するのではなく、その判定とfold別表、より強いk8との差、3種類のマスク条件、バンド別 raw/scaled MSE/MAE、最悪foldを取り出す。**既存閾値のPASSと科学的な意味ある優位は区別**する。
- 既存`LATENT_AND_ABLATIONS.json` を優先してfold×arm×context別の有効ランク、上位10主成分累積寄与率、近150m／遠500m類似度、地形・建物・農地筆を推論時に落としたアブレーションの生/標準化誤差変化を整理。新たな再学習はしない。必要な情報が既存集計にある場合は元checkpointを読み直さない。
- 学習上の寄与（train時の情報追加）と推論時のアブレーション（trained modelから入力を消した分布ずれ）は異なることを明記し、アブレーションを因果証明と誤読しない。
- 可能なら G12 private `*_restricted_predictions.npz` の実64D埋め込みを安全に解析し、**原座標は閉域に残す**。既存の64D latent arraysからtrain-only centeringの固定基底によるPCAを作る場合、G12が保留側のみlatentを保存しているなら**heldout PCAは探索的な表示**と明示（その同じheldoutのPCAを独立検証とは呼ばない）。fold間の潜在表現は別々にゼロから学習され回転・並進・順列不定のため、次元を機械的に一対一比較せず、procrustes/CKA等を行う場合はアンカーとfit/holdoutの分離を前提にする。
- **重要**：G12の保留アンカー数は各84–90点で、10m全域167千セルの64D地図を生成済みとは言わない。Sparse point/anchor mapの表示はプロット点の密度・被覆を図に表示。滑らかな面に補間した場合はあくまで**探索的補間・NOT OBSERVED**と明記し、正式景観区分図と称さない。

## 3. G13-B｜地理的同質性・異質性・構造
- 保存済み heldout latentsだけで、地形と建物/筆地の空間文脈あり/なし、二群 vs 自然のみ、GEO vs VISIBLE、foldごとに、距離階級別の64D cosine/Euclidean、空間ラグ、近接・離隔、相関の地理スケール、局所近傍のばらつきを比較。空間的自己相関でペア数を独立標本数と見なさない。
- 同質性には局所密度・近距離類似度、異質性には隣接・境界またぎの変化率、物理/社会変数群で条件づけた潜在距離、fold内分布変化などを使う。既存の建物・農地筆変数で区分を教師化しない。区分らしさを評価する場合、比較用の独立要素と学習入力と共有要素を区別。
- C11でのAE-PCA可視化と、G13 Local GeoFM latent PCAは**別の由来**。G13で既存AE/Global GeoFM PCを学習入力に使わない。後日の事後参照を行うなら研究責任者の先行判断に従い循環性を警告。
- 有効ランクが依然低ければ、その負の所見を隠さず、64Dの名目的次元と実際に使う情報次元を区別。埋め込みが意味ある景観分類を自動形成できていると即断しない。

## 4. G13-C｜次の実験設計（結果を見た後に反復を増やさない）
- 現状の主目的関数は2017 S2中心10バンドの再構成。地理的意味、地域の文脈、建物/筆地の寄与は別の目標。改善してもLocal GeoFM景観区分の成功とは限らない。
- 科学的な新規課題が明確なら、**次の単一の探索的拡張案**を報告：例）local/mid/global relation tokenと、建物形状/農地筆の空間関係のコントラスト・自己教師あり目的、または10m anchor全域に対する局所推論mapを検証する別版。G13では自動的に巨大領域GPU訓練・多数seed・全域64D生成を始めない。
- 文字情報の保留側有効点0という既存の制限は維持。現在の三群学習は未実行のままであり、原文を細胞ごとに意味付けする近道は避ける。

## 5. Agent実行形態・保存
- Agentは今すぐ **既存成果の読込と解釈、コードが必要ならCPUでNumPyを使う診断、公開可能な原図・図表作成・技術報告の保存**まで連続実行。Macに閉域の実測潜在値があり、実測図が可能なら同じMacの隔離領域で直接分析する。原G12 checkpointや原座標の上書き禁止。
- Codex制限付き実行環境はTorch importが Xbyak EPERMの可能性あり。G13で既存NPZ/JSONならTorchを不要にする。checkpointが必要なら通常Macターミナル向けread-only解析scriptを準備して`WAITING_FOR_NATIVE_TERMINAL_EXECUTION`と正しく報告。MPS実学習は今回原則不要。
- 主要出力 `G13_<run_id>` の `G13_SCIENCE_SUMMARY.csv`, `G13_LATENT_RANK_CROSS_FOLD.csv`, `G13_SOURCE_ABLATION_METRICS.csv`, `G13_GEO_SPATIAL_DIAGNOSTICS.csv`, sparse coverage map図、PC寄与図と潜在特徴図、`G13_METHOD_AND_LIMITATIONS.md`, 原図SVG/PNG, 図版埋込自己完結HTML+PDF, コード、原本SHA参照と新出力SHA、メタデータ・実時間・QAログ。
- 予測行・64D per-anchor原特徴・private座標、建物元形状・学生情報・モデル重みはMac restrictedに保持。公開GitHub/Driveにはsource-safe要約/図のみ。図が元座標を露出するリスクがある場合は粗い集計/模式図へ切替え、実測地図と誤認させない。
- GitHub `wyan60/LIT/LIT_Phase5_Local_GeoFM/G13_<run_id>/`、Google Drive、Master Catalog ASSET/LOCATION/AUDIT、Issue #80へ成果の検証・回読・所在登録をする。QA完了と科学的適格性を混同しない。ブラウザ表示未検証はそう書く。
- 人間の形式的な工程承認を要求せず、許可済み非破壊作業は連続。ただし著作権上禁止の再配布・機密公開・原本破壊は行わず、その部分だけHOLD。
- 結果をもとに、G12の地域間改善、k8との比較、潜在次元・空間構造の科学的解釈を率直に報告。負の結果も正式成果として残す。

## 6. 現在の真の状態
本runbookは作成・GitHub保存された段階。**G13 Agentは未起動、G13解析はまだ未実行。** 既存G12から新たにモデルを訓練する指示ではない。G12のQ1–Q3 540 real optimizer updatesとG11-NEXT Q0 180は実行済み。
