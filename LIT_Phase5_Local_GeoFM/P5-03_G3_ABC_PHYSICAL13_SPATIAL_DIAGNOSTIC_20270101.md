# P5-03 G3 A/B/C既存探索地区 × Physical13実重畳診断（2027-01-01）

**Run ID:** P5-03-G3-ABC-P13-20270101  
**判定:** 12/12技術QA PASS; A/B/C全地区がPhysical13有効域と重複; **広域トークン追加の科学的有効性は未判定**。

## 既存資産を原本から再利用
- Physical13 TIFF: 8,130,922 bytes, SHA256 `5a9efdd8d0f2d091ea8ea77e0136d4fdd4df10b21aa657d026a43bcd7324e812`, 431×402×13, EPSG32654, 10m, 全13バンド有効163,898セル; Drive file ID `1SJJS7j7TQnNtAQZiPIW_ip8dY0T894J-`。
- K3-04B B1既存PRIVATE ZIP: Drive file ID `1UVgKRaRMnRWbm0GZEzFqpon8hILyLQxQ` 内の `C11_Terrain_RepresentativeRegions.geojson` を現物取得し直接使用; GeoJSON SHA256 `433969ac3b5c56df5d299b67c353f3ca7abd8538e1541a718dd4a0b1fd8b553e`。WGS84からUTM32654へ変換し、10mセル中心でラスタ化。原本ポリゴンの座標は公開報告に再掲しない。
- A Western Plateau：ポリゴン内19,648セル、全13バンド有効19,648（Physical13全有効域の11.99%）。
- B Northeastern Plateau：ポリゴン内12,089、全有効12,089（7.38%）。
- C Southern Yato：ポリゴン内13,960、全有効13,734（8.38%）。既存B1の元1,440セルでの地区集計とは分母・グリッド・対象が異なり数値を混同しない。

## 地域差の非学習・探索的診断
13バンドをPhysical13全有効域の分布で**説明用だけ**標準化、各地区の中央値のRMS差 A–B **0.665**、A–C **1.713**、B–C **1.288**。主な変動差は標高・地形粗度・傾斜分散など。Physical13に既に地域間差が表現されている可能性を裏付ける。しかし区分ラベルの学習や新規埋め込みの改善ではない。

A/B/CはK3-04B既存の便宜的・非代表的探索地区であり、南部・西部・中北部の全域分割そのものではない。教師ラベル、事前の区域知識、train/test stratificationに使わない。説明用の全域標準化統計を実学習foldへ流用しない。既存AE・Global GeoFM・H27土地利用・Knowledge Coreの区分を入力に使っていない。

## 次の科学的比較
現行64D局地モデルを固定した上で、同一Physical13、同一fold・train-only正規化・学習更新数で、局地 / 局地＋中域 / 局地＋中域＋広域の追加効果を比較する。広域を自動採用せず、追加の表現力・一般化とコストを検証。今回は新規学習なし、Phase3/4凍結資産不変更。

## 図版・実行結果・再現性
- [図版入りPDF（3ページ）](https://drive.google.com/file/d/1tzZbtQ-NuxRiaFrC-Fj9VVF-iBDMBUxR/view)
- [3実測図を埋め込んだ自己完結HTML](https://drive.google.com/file/d/1g2OaKOrf1biip4vUS0fq-4fq1kmHbkc8/view)
- [Python、3図、地域×13変数39行CSV、区域対比CSV、QA、manifest、SHA一式ZIP](https://drive.google.com/file/d/1F_l53c0ZQUadVdDpaC6kOMYcu-3m3KTl/view)

ZIP SHA256 `382dee462d12575d2b551bc4af2644d381b29e2ba0323f1515464b17128f8d51`、ローカルCRC/メンバーSHA PASS、PDF 3頁レンダリング確認、HTML3図Base64埋込PASS。Driveアップロードは受理、Drive原本バイト再回読は未実施。