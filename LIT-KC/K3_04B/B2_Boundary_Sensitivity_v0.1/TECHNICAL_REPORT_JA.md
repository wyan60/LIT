# K3-04B B2：ABC代表地区の境界感度再計算（2026-12-28）
Asset: `LIT-KC-K3-04B-B2-001`. **技術的再計算 PASS・科学的確定 HOLD**。

## 原本と方法
C11の原ABC代表地区の既存頂点を保持。K3-01の重複排除済みPrivate 1440固有セルを再利用し、元境界／内側50m／内側100mのA/B/C各部分集合をEPSG:32654のセル中心で決定。8最近傍有向均等重みMoran's I、各条件499置換・固定seed（B1の乱数列とは別版）。NDVI、PC2、PC5、PC10について36通りを計算。景観別件数、kNN距離、Moran変化量を別CSV保存。元境界・旧計算は変更なし。

## PC5感度
|地域|元境界（n / I）|内側50m（n / I）|内側100m（n / I）|
|---|---|---|---|
|A 西部台地|187 / 0.1754|158 / 0.2151|134 / 0.1660|
|B 北東部台地|111 / 0.0530|87 / −0.0125|69 / −0.0129|
|C 南部谷戸|112 / 0.5314|95 / 0.4918|77 / 0.4988|

CのPC5は3条件とも499置換p=.002。Bではp=.260/.790/.814で正の自己相関を示す明確な証拠なし。Aは約0.17–0.22の正のI。50/100mへの縮小でCの強い局所類似性とBの弱いIという**探索的対照は維持**。しかし代表地区の恣意的描画・標本抽出・地区ごとの8近傍実距離・景観構成変化を制御した地区間差の独立検定ではない。

## 標本と実地解釈の制限
100m後の標本数A134/B69/C77、景観区分種類A13/B13/C13（Cは14→13）。最少クラスの標本不足を今後の回帰用途の研究ゲートに維持。近傍距離中央値はおよそA122m/B129–130m/C120–124m。全167245セルのABC母集団分布は未集計。Moranの低下・増加を単独で「地形の因果効果」「最適Buffer」「学習モデルの独立予測」として扱わない。

## 保存・検収
- [Drive PDF（2頁・図版）](https://drive.google.com/file/d/1M8joVJIdrvYkxBY0Q_aN1H8uLJWJwUL7/view)
- [図版埋込HTML](https://drive.google.com/file/d/1HkeI_wgfazbUNSIkYiS16V5Bial1SNDf/view)
- [Moran感度表CSV](https://drive.google.com/file/d/1PRJSTT7LDVbqD-tBqwdWrzJaXkUiuvvs/view)
- [Private成果ZIP](https://drive.google.com/file/d/1OyhNnslNBBzUQXQPZ497_gF5JSoHRW5n/view) — 443988 bytes、SHA256 `3041b5074f74277122a410b3e795c942162479501b6a15680cc4e22632fa25b7`。内部CSV/図版/コード/Run manifest/MD・HTML・PDF/SHA一覧を同梱。ZIP CRC PASS。Drive metadata SHA/sizeと一致。PDF 2頁をレンダリング表示確認。
- C11の原図形自体は変更していない。図形への適用は原頂点を保存したローカルGeoJSON由来であり、今回新しくGitHub原本バイトの独立再取得・SHA一致を実施したという主張はしない。

## 次研究ゲート
既存C11地形変数による客観的全域区分（B3）の必要性と、ABC内部母集団の件数・分布を検証するか研究責任者が判断。**K3モデルfit、空間CV予測精度、原単位科学採用、正式Knowledge Core/Viewer/shadowはHOLD**。