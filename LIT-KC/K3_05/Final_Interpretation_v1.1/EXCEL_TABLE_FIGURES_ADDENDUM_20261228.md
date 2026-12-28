# K3-05 最終解釈報告 v1.1 — 集計表（Excel閲覧用CSV）の分析結果を図版化
2026-12-28｜資産 `LIT-KC-K3-05-INTERPRETATION-EXCEL-FIGURES-001`｜**K3-05 v1.0原本不変・追補v1.1**

## 変更内容
研究責任者の要望により、これまでの最終解釈報告（4頁）に実測表の数値分析結果を**図版として3頁追加**し、7頁版PDF・図版内包HTMLを作成した。元となる実ファイルはGEEから出力された100行の相関CSV `LIT_K3_05_NDVI_AEPCA_TERRAIN_CORR_100_v02.csv` と、そこから計算済みの24行の偏相関CSV。**別個のネイティブExcel .xlsx ブックは今回の素材として確認できていないため、Excelの書式や計算式ではなく、Excelで閲覧できる集計CSVの分析値を図版化した。**

## 追加図版
- **図A1**：全域（n=166,042）とNDVI 0.4–0.6（n=38,671）それぞれの、地形11変数 × NDVI・PC2・PC5・PC10 のPearson相関ヒートマップ。44組×2条件のうち地形相関を全掲載。
- **図A2**：PC5とPC10それぞれの地形起伏への相関を全域/NDVI限定で比較。PC5は起伏指標と明瞭な負相関、PC10の単純起伏相関は弱い。谷戸の地形的位置・谷底・斜面・残存緑地の複合的空間配置という解釈は保持する。
- **図A3**：NDVI・他方PCで調整した偏相関の図（既存24行分析から）。
- **表A1**：主要10組のPearson相関係数（全域・条件付き）を数値付きで掲載。PC10×TPI150は−.133/−.181、NDVI×PC10は−.113/−.201。

画像は独立した新規演算やGIS地図を意味せず、**既存の実測集計表の可視化**。RGB上のPC10谷戸対応は視覚的仮説のままで、因果・独立予測精度・炭素評価への変更ではない。

## 保存・照合
- [最終報告PDF v1.1（7頁）](https://drive.google.com/file/d/1zvDIj_f-UUwQWnNa-A7XDdbtgi1-inI0/view)、8510064 bytes、SHA256 `a6790cf6a62d4fd0b196d597890b7df40cddfd4aef3ff805482e16d0c6f52564`
- [図版自己完結HTML v1.1](https://drive.google.com/file/d/1nOvjRP6xoYHOsNA2pUO03mvAoa6l3Ims/view)、1755901 bytes、SHA256 `23f1a78d770e5608c36f7c4a32af3711dc4cf92b8dfecfb1b7586c6585e7822b`
- [再現パッケージ v1.1 ZIP](https://drive.google.com/file/d/1fJ77iJ477NBq8P2IO1xGF8yqB7K-zTox/view)、9889721 bytes、SHA256 `83bc96310d579e2b02dc99fcfb11edb8ccfa679c10d55cce545dbcd465d15917`。PDF/HTML/Markdown、PNG図A1〜A3、元100行CSV、偏相関24行CSV、SHA256SUMSを同梱。ZIP CRC PASS・DriveメタデータSHA一致。PDF7頁レンダリング・追加3頁の画面確認済み。
- [旧v1.0原本](../Final_Interpretation_v1.0/TECHNICAL_INTERPRETATION_JA.md)を保持し、過去の検収履歴と系譜を変更しない。

## 判断
K3-05の目的は**景観解釈**。NDVI炭素評価の算式・原単位・EN01既存計算値・正式Knowledge Core・Viewerに**変更なし**。未承認モデルfit・科学的係数ADOPTED・Releaseを自動実行しない。
