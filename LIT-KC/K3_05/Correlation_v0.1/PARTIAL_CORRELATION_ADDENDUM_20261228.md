# K3-05 最小追加計算：偏相関追補（2026-12-28）
**資産** LIT-KC-K3-05-PARTIAL-001 ／ **追加GEE実行なし、モデルfitなし、科学的採用HOLD**。

既存100行GEE集計CSV SHA256 `6c9d6beddf35b5464a087463f4f8964b48ced599bc460ecde5f336722b5f7de2` を直接使用。NDVI・PC2・PC5の相互Pearson相関と各地形変数とのPearson相関から、相関行列の条件付き共分散（Schur補完）により偏相関を代数計算した。全域n=166042、NDVI0.4–0.6はn=38671。地形はElevationSD_50/150、Relief_50の3指標。対象PC2/5×3地形×2条件×2調整式=24通り。

| NDVI＋他方のPCを調整 | 全域偏相関 | NDVI 0.4–0.6偏相関 |
|---|---:|---:|
| PC5×ElevationSD150m | −0.343 | −0.453 |
| PC5×Relief50m | −0.337 | −0.430 |
| PC2×ElevationSD50m | −0.213 | −0.251 |

**結論**：PC5と地形起伏の負相関はNDVIとPC2を調整しても残る。PC2もNDVI・PC5を調整後、起伏指標との負相関が残る。これは元のG2-04視覚的観察と整合する探索的統計であり、地形に対する因果効果、PC変数の独立した予測力、景観別原単位への適合性を意味しない。10mセル空間自己相関、NDVI条件付けの選択効果、地形同士の共線性、信頼区間、モデルfitは未評価。

**成果**：[1頁PDF](https://drive.google.com/file/d/1zrOxFf9ivcHJFH5skWV1HKFNW8JMXbut/view)、[図内包HTML](https://drive.google.com/file/d/1XhUS8ApiyHrrUYy95dFwQ0aErIo5bubu/view)、[24行詳細CSV](https://drive.google.com/file/d/1MLuTXuMLKUOsfFo89B4lvhX5_efXzgjn/view)、[検算コード・原本SHA・図版・PDF/HTMLを含むZIP](https://drive.google.com/file/d/1lIjaXjL_oKdMKLPTW37Cn1seKs1SMBhB/view)、109014 bytes, SHA256 `f61d33234d8b4761ffa704cc287505161e515b8736355cab0b154dd4fd486b74`。ZIP CRC・PDFレンダリング・Drive SHA一致。正式Knowledge Core/Formula/Viewer/shadow変更なし。
