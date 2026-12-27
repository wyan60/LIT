# K3-04 空間自己相関・母集団代表性の検証準備 v0.1
2026-12-27 | asset LIT-KC-K3-04-AUTOCORR-001 | **SAMPLE_AUTOCORRELATION_DETECTED / POPULATION_REPRESENTATIVENESS_HOLD / MODEL_FIT_NOT_STARTED**

## 研究対象と証拠
G2-04の2017年10m S06 (Fine15, PC2/5/10, S2 NDVI) の限定Exportから、完全同一4重複を除いた**1,440固有セル**を既存K3-01 Private CSVから再利用。S06有効母集団は167,245セル、抽出率0.861%。本工程は **1,440点の探索的空間診断**であり、独立した母集団分布比較・モデルfit・外部正解評価ではない。

## 実測結果（有向8近傍 Moran's I）
| 変数 | Moran I | 499回置換検定 両側p |
|---|---:|---:|
| NDVI | 0.333479 | 0.002 |
| PC2 | 0.400169 | 0.002 |
| PC5 | 0.357181 | 0.002 |
| PC10 | 0.188433 | 0.002 |

近傍8セル距離の中央値125.3m。乱数seed 20261227。置換p=0.002は499回の最小分解能。推定後の残差自己相関ではなく**元変数の正の空間依存**。

## 距離帯別半分散（全標本分散で正規化）
NDVI：0–50m 0.35854、50–100m 0.60979、100–150m 0.65679、150–250m 0.75344、400–600m 0.86464、800–1000m 0.96258。短距離の似た値があるため、100m bufferによる完全な独立性は未証明。景観別・非定常・残差ベースのrange未推定。

## 前工程のfold割当を固定したbuffer感度（5fold、250mブロック）
|buffer|学習残数 各fold範囲|全15型残存|少数景観型最少学習数|
|---|---:|---|---:|
|0m|1152|yes|33|
|100m|958–988|yes|25|
|150m|736–776|yes|16|
|250m|352–389|yes|4|
|500m|13–48|no|1|

K3-03と同じPython整数ブロックキーとハッシュ順による割当を再使用。100/250/500mの各ブロックについて全fold、0/50/100/150/250/500mのChebyshev bufferを評価。250mブロック中心・100m bufferを比較出発点として残すが**科学的選定はHOLD**。150/250mで学習数と独立性のトレードオフを感度検査する。

## 母集団代表性の扱い
全15景観型が1,440セルに出現しただけでは母集団代表性の証拠とならない。全167,245セルの型別分布・NDVI/PCの平均/分散が今工程では未取得なので、**代表性はHOLD**。GEEでS06と同一ROI/mask/gridから15型別の全件度数・モーメントを計算する**読取専用、Exportなし**のJSを別版として作成。母集団表が得られてから型別標本率、分布の相違、過小代表を監査する。

## 成果・保存
- [Drive PDF（3頁、図表）](https://drive.google.com/file/d/1BgxcmuVLyETjmCH5VwfaRMwBF6IfoaIv/view)
- [図版埋込HTML](https://drive.google.com/file/d/1aHKTGwcsiW67N54sRB4auUbSK5LqRLOd/view)
- [Moran CSV](https://drive.google.com/file/d/1wJmWMOUT0-a3_ZVHbq4LwjnNUJORfq8i/view)
- [距離帯半分散CSV](https://drive.google.com/file/d/1cmmx52bAqn_HYDPq4fRCSHWC5TcSNznA/view)
- [Buffer感度CSV](https://drive.google.com/file/d/1VYzhR-Gc8N0QmXmDkf-CK0Wk6nlEiaT0/view)
- [完全成果ZIP](https://drive.google.com/file/d/1wwFN642AXjQnIx-BnknGB5TkDF803LzV/view) **801754 bytes / SHA256 `7ab2986ffdc998e556d959dc20b5627527c9e266ae6278f5c8a8f2ee81923858`**、ZIP内部15件 CRC PASS、Drive SHA/サイズ一致。
- PDF 3頁レンダリングの1・3頁目を目視。HTML図4点はdata URI埋込。全計算ソース、実験条件、Run manifest、SHA一覧はZIPに保存。
- [GEE全件母集団統計スクリプト](K3_04_GEE_POPULATION_STATS_READONLY_v0.1_20261227.js) は読取専用・Exportなしであり、未実行。

## 停止ゲート
GEE母集団全件の区分別統計、抽出偏り、景観別変数分布、回帰残差空間依存、空間CVでの性能は **HOLD**。K3モデル推定/景観別関数型原単位の科学的採用、EN01炭素密度、正式KC/原単位DB/Viewer/shadowへの書込 **NO-GO**。LIT-AEの旧ROI枠の傾きは後日のAE検証へ保留。
