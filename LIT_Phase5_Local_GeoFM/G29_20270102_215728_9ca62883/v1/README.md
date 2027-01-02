# G29 最終成果

起点は [Issue #89](https://github.com/wyan60/LIT/issues/89) と、[G29実行規程](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G29_FULL_ROI_COVERAGE_EXPANSION_AGENT_RUNBOOK_20270102.md)。

- `G29_REPORT_JA.html` は図版を内包する技術報告。`G29_REPORT_JA.pdf` は印刷版。
- `G29_VIEWER_PUBLIC.html` は4×4区画の集計。`restricted/G29_VIEWER_PRIVATE.html` はMac閉域の10mマップ。
- `SUPPORT_PRIMARY.csv` は排他的な欠落主因。`SUPPORT_OVERLAP.csv` は重複を許すフラグ。
- `PCA_SUMMARY.csv` と `PCA_VARIANCE.csv` はG29の全域S2・AEとG28の同一セル三者を識別。
- `SPATIAL_ASSOCIATION.csv`、`PC_SCORE_CORRELATION.csv`、`BUFFERED_BLOCKS.csv` はGEO対S2の空間対応。
- `G29_RUN_MANIFEST.json` は実行記録。新規適格セルが0件のため追加推論はNOT_RUN。推論範囲と科学的採用は別管理。
