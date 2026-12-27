# K3-P0 G2-04 GEE空間整合性・総合技術検収 v1.0（候補）
2026-12-27 | Asset: LIT-KC-K3P0-CLOSEOUT-001 | Evidence tier: USER_GEE_CONSOLE

## 判定
S03/S06 35セル差のROI原因再現 **PASS (user console)**、H27意味論上の131セル差 **PASS (user console)**、S06 167245有効セルの格子ID一意性 **PASS (user console)**。独立GEE API原本ログと歴史的Row/Run認証、科学的精度、K3回帰・空間CV、正式DB/Viewer変更は**HOLD**。今次報告は研究責任者検収前。

## 集計条件
- CRS EPSG:32654 / affine `[10,0,354260,0,-10,3919300]` / 431×402 / 10m。
- S03経緯度ROI `[139.395683041579,35.37085418061849,139.44237493611024,35.406400386021225]` でM3=M15=167210。
- S06 UTM ROI `[354260,3915280,358570,3919300]` でM3=M15=167245。
- 同じマスク、同じ格子でROIを入れ替えるだけで差35セルを再現。PCAの15バンド共通マスク原因仮説は不支持。
- S04 H27 band `b1` のmask-only 167114。元S04に準じて0/65535/-9999を除外後も167114、マスク内除外コード0、M3からの除外131、S04有効でM3外0。
- `grid_id=row*431+col`。有効数167245、範囲外0、復号エラー0、`countDistinctNonNull`=167245、GEE gate `PASS_DETERMINISTIC_GRID_MAPPING`。
- `countDistinct` の167246は差1の診断結果として保全。原因確定なし。格子データの重複と誤認しない。

## 技術報告と証拠
- [Google Drive PDF](https://drive.google.com/file/d/1HOhC3dbrJCK267T2sQMUlv62KBa2ZJn8/view)
- [Google Drive HTML](https://drive.google.com/file/d/1Dn-Gx3ZX7b-QZ9M6VS0_fuY0H72CuFVp/view)
- [Google Drive 監査CSV](https://drive.google.com/file/d/1amkMZ8fRjyISL-sN9_V9cYgTBc1Y3kxv/view)
- [Google Drive ZIP (figure PNGs, MD, HTML, PDF, CSV, JSON and SHA256SUMS)](https://drive.google.com/file/d/1DXwBWwAgtjKMqdSpWUO0wGbB6BcnDNKb/view)
- Drive ZIP SHA256 `1eed92f972d41077bb47c0acc38bcd24d6b0470c6791b5c32971b0957a7fd1b9` (112776 bytes, Drive metadata matched local SHA); ZIP CRC test PASS.
- PDF 3 pages, first page rendered and inspected; in PDF/HTML figures are reconstructed charts/concept diagram, *not original GEE screenshots*.
- GEE 原コード [S03](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/scripts/LIT-VALID-G2-04_Matched_NDVI_AE_PC_2017_v0.1.js) / [S04](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/scripts/LIT-VALID-G2-04_H27_AE15_NDVI_CrossTab_2017_v0.1.js) / [S06](https://github.com/wyan60/LIT/blob/main/LIT-VALID/G2-04/scripts/LIT-VALID-G2-04_S06_AE15_PC2510_NDVI_OLS_2017_v0.1.js)
- [格子一意性検査 v0.2](https://github.com/wyan60/LIT/blob/main/LIT-KC/K3P0/K3P0_GRID_ID_RECONCILIATION_v0.2_20261227.js)

## 証拠・検収境界
本報告の実測値はユーザーがGEE Code Editorから転記したConsoleに基づく。GEE execution trace、画面原本と実アセットバイトSHAをAgent自身が回収したものではない。旧S03/S04/S06の歴史的Run/Rowレシートの代替にはしない。LIT-AE旧ROI枠と画像の傾きはLIT-AE改修時に別途再確認する。既存アセット・係数・Viewer変更なし。K3モデル、scientific formula approval、shadow mode NO-GO。

## 次ゲート
研究責任者が本報告と保存成果を確認し、K3の実験条件・空間CV・独立参照データの設計への着手可否を判断する。
