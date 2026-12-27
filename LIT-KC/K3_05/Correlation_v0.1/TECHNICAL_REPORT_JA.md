# K3-05 技術報告 — NDVI × AE-PCA × 既存C11地形の多尺度相関（2026-12-28）
**Asset `LIT-KC-K3-05-CORRELATION-001`｜実測GEE集計受領・算術QA PASS／探索的相関／科学採用HOLD**

## データ・有効セル
ユーザーがGEE Code Editorで実行した `LIT_K3_05_NDVI_AEPCA_TERRAIN_CORR_100_v02.csv` の実ファイルを受領。100行・9列、2条件×50組、欠損・r範囲外なし。**全域共通有効セル166042**、**NDVI 0.4–0.6共通有効セル38671**。S06基準AE/S2の167245セルとの差1203セルはC11地形完全ケースでの除外、除外位置は未監査。

2017年NDVI（S2 B8/B4）、AE-PCA PC2/PC5/PC10、既存C11 `C11_Terrain32_T1b_90_10m` 標高・傾斜・TPI/Relief/ElevationSD（50/150/500m）を同じEPSG32654 10m S06 ROI・共通有効maskで、Pearson積率相関。地形11×4対象の44組とNDVI/PC相互6組の計50組、2条件で100行。再計算した地形Rasterも個別10mセルExportもなし。PythonでCSV集計・比較グラフ・報告書を生成したが元GEE画像の独立計算はしていない。

## 主要Pearson相関（r）
|組合せ|全域|NDVI 0.4–0.6|
|---|---:|---:|
|NDVI vs PC2|−0.47655|−0.5006|
|NDVI vs PC5|+0.20269|−0.3022|
|PC2 vs PC5|−0.00251|+0.3856|
|PC2 vs ElevationSD_50|−0.410|−0.467|
|PC5 vs ElevationSD_150|−0.229|−0.548|
|PC5 vs Relief_50|−0.210|−0.541|
|NDVI vs ElevationSD_50|+0.479|+0.390|

NDVI 0.4–0.6限定集合ではPC5と地形起伏（ElevationSD150m・Relief50m）の負相関が全域より強い。PC2は全域でも起伏との負相関が見られ、PC10は地形起伏との多くの相関が相対的に弱い。NDVIによる条件付けでNDVI–PC5の符号反転やPC2–PC5の相関変化が生じており、**条件付け自体が相関を変える選択効果**に注意する。

## 研究解釈と制約
谷戸とまとまった残存緑地、畑・住宅・植木などの零細混在緑地でNDVIが同程度でも、AE-PCAと地形起伏の関係が異なる可能性を定量的に示す探索的証拠。PC5単独をRGBの青色に直接対応させない。C11の地形変数とNDVI/PC間で見られる相関は**因果・独立した説明寄与・景観識別精度・予測改善ではない**。10mの166042セルは互いに独立ではなく、単純なp値は用いない。多尺度Relief/ElevationSDは互いに共線性があり得る。Spearman・偏相関・空間CV残差・地形条件別回帰係数・EN01への転用は未検証。地形の欠測1203セルの空間偏りも未検査。

## 成果保存・再現
- [Drive PDF 4ページ・図3点](https://drive.google.com/file/d/1L16tSg1Hia2tOOkRZ9uFO6N-JmGkk6Cg/view)
- [Drive自己完結HTML（図埋込）](https://drive.google.com/file/d/1Mgo9dkpmMgKE3gX3UPcBNoDuC185evZA/view)
- [Drive元GEE CSV100行](https://drive.google.com/file/d/12Jp0noV7EKszaXQloXFshFYgaLaJAIX-/view) SHA256 `6c9d6beddf35b5464a087463f4f8964b48ced599bc460ecde5f336722b5f7de2`
- [Drive地形相関比較CSV](https://drive.google.com/file/d/1G8dp4yXtUzCaB_UMO8bGsJPQ4kor2ahv/view)
- [Drive成果ZIP（図版原本/再現コード/元CSV/結果/manifest/SHA一覧）](https://drive.google.com/file/d/1G8JOwSk-LKRKpQLRdq39kbWgTC-961Ca/view) **1136260 bytes / SHA256 `849f6f37636ee281c199d74e16c5bbe42923e5af7910b748fd5716119b32aa14`**。ZIP CRC PASS、Drive size/SHA一致。PDF 4頁レンダリング確認。

## 次ゲート
ここで研究責任者判断へ停止。探索的Pearson相関をもって景観別関数型原単位の係数・PC効果の科学的採用はしない。新規地形分類B3、既存Knowledge Core、原単位DB、Viewer、shadowいずれも変更なし。次の目的が独立寄与なら、NDVI・PC2・PC5・地形の偏相関・最小限の回帰診断を、空間依存を考慮した別工程として設計する。
