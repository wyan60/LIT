# K3-01 空間ブロックCV事前設計・実施結果 v0.1
2026-12-27 | 資産 **LIT-KC-K3-01-PREFLIGHT-001** | 結果 **DESIGN_AND_SYNTHETIC_QA_PASS / DIRECT_GEE_NOT_ACCESSED / FIT_NOT_STARTED**

## 実行した工程
研究責任者が承認した[Agent Hand-off](../K3_01_AGENT_HANDOFF_v0.1_20261227.md)のA〜Fについて、独立Agent起動ツールがないため、接続済みGitHubとローカル実行環境で同期実行した。既存K3-P0 GEE ConsoleエビデンスをREUSEし、旧35セルROI差・131セルH27差を再計算しない。Python環境で earthengine-api 未導入、GEE credential/config未設定、GEE実画像直接API取得は **NOT_ACCESSED**。これは画像不存在の意味ではない。

## 検証の成果
- G2-04 S03経緯度ROI 167210、S06 UTM ROI 167245、差35（USER_GEE_CONSOLE）を固定。
- H27土地利用意味論で167114、S06有効から131除外（USER_GEE_CONSOLE）を固定。
- 共通10mグリッドEPSG:32654、431列×402行、affine `[10,0,354260,0,-10,3919300]`、`grid_id=row*431+col`。
- セルデータの15項目契約（row/col/ID/中心座標/Fine15/NDVI/PC2/PC5/PC10/mask/年次/原本fingerprint/Run ID/証拠レベル等）作成。
- 空間ブロック候補100/250/500m、5-fold候補、0/50/100m buffer感度、景観15分類のfold欠測検査と空間漏洩対策を設計。
- 局所Python格子構造16件の試験を**16/16 PASS**。合成格子とブロック関数の検査であり、GEE実観測値、独立モデル精度、空間CVの実行結果ではない。
- M0訓練平均NDVI、M1景観のみ、M2 PCAのみ、M3景観別PCA の比較計画を記録。**Fitは実施せず**。

## Google Drive成果
保存先：`GeoAI Platform/C_series/LIT開発/LIT_K3_01_20261227`
- [3ページPDF](https://drive.google.com/file/d/1QtTnjJskhMy3SbaQNvpONSQgwEDbXfD3/view)
- [図版入りHTML](https://drive.google.com/file/d/1mXkQAM12APzSvcj1g9AeGUcgZkH5YTet/view)
- [セルデータ契約CSV](https://drive.google.com/file/d/1kffjGMcYbG9xqKOOM2Eoj_HTFOio8OTu/view)
- [ブロック設計CSV](https://drive.google.com/file/d/1CdCM-MlU668Z_5gIEqVbMiCe_HhI6_U1/view)
- [完全ZIP](https://drive.google.com/file/d/1Qf69dH8mM3jLgxA2ZhnLUSlCR8hjOBA7/view): MD/HTML/PDF/図版/CSV/設計Python/16検査CSV/manifest/SHA256。
- ZIP: **35964 bytes**, SHA256 **14ac52190a4f32e062b022150dcef29679c56e6fc7ff52afbbcefd6264a4ad4f**。Drive metadataによるサイズ・SHA一致、作成元ZIP CRC PASS。PDFはレンダリングで1ページ目を目視確認。

## 停止ゲート
全件セルCSV Export **NOT_STARTED**（許可されていない）、GEE直接イメージ取得 **NOT_ACCESSED**、fold実割当・クラスごとの独立検証 **HOLD**、CV回帰・係数推定 **NOT_STARTED**、モデルの科学的正式採用・正式Knowledge Core/原単位DB/Viewer/Shadow変更 **NO-GO**。歴史的旧A05のROW_VERIFIEDは本工程で昇格させない。

**次の研究責任者ゲート**：15項目データ契約・セルデータ保存権限、限定Export、空間CV実行前のデータ独立性の判断。Issue #59に監査記録を残して停止。
