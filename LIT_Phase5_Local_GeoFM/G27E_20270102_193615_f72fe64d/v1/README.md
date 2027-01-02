# G27-E Local GeoFM Embedding Explorer v1.0

配布ZIPを新規フォルダに展開し、SHA256SUMSを照合して G27E_VIEWER_PUBLIC.html を開く。配布版は7集合の粗集計。各模式区画は16中心、ヒートマップは8成分ごとの平均。セル単位64Dと原座標は含まれない。

Mac閉域版は元のRunの restricted/G27E_VIEWER_PRIVATE.html。通常Macブラウザで開き、Q1 GEOのQ1 Aを選択し、PC散布点を一つ選ぶ。格子・ヒートマップ行・64成分の表示が連動することが実機確認の手順。GUI_NOT_VERIFIEDは技術検証と別。

凍結済み配布アプリの再生成は、新規フォルダの safe/ に G27E_PUBLIC_DATA.json、compile_viewer.py、public_summary_adapter.py、viewer_template.html、viewer.css、viewer.js、integration_bridge.js を配置し、既存lit環境で python -B safe/compile_viewer.py を実行する。Nodeの機械試験は node safe/test_viewer.js safe/G27E_VIEWER_PUBLIC.html。Mac閉域の実値版を照合するときは第2引数に閉域HTMLを追加する。レポート生成には閉域入力を開ける既存Runが必要。

DataAdapterの検証範囲と分析前固定は G27E_BUILD_LOCK.json。G27E_NUMERIC_QA.json と G27E_RUN_MANIFEST.json が検収記録。Module manifestは MODULE_MANIFEST.json。文脈の手渡し、イベント、閲覧APIの詳細は lit_module_contract.json。現行Workbenchの変更・接続・DAG再計算・DB更新は行わない。

PCAの「軸z-score後にPCA」はfitを切り替える。含有値の表示「軸z-score」はヒートマップと選択値の色・数値だけを切り替える。寄与率は対象集合の分散であり、入力因子の重要度ではない。G23の局所IDは窓間で意味を共有しない。
