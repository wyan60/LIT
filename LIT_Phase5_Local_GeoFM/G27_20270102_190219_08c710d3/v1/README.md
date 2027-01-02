# G27｜LIT Local GeoFM Research Integration v1.0

ZIPとSHA256SUMSを確認し、別フォルダへ展開する。Viewerは `G27_VIEWER.html` の静的な読み取り専用ページで、ローカルファイルとして開ける。窓と関係種別を切り替えると、10m局所区分の集計と出典への根拠リンクを表示する。既存WorkbenchのポートやDBは使わない。

配布ファイルだけから実装を復元するには、空の作業フォルダに `viewer_template.html`、`viewer.js`、`build_viewer.py`、`G26_ADAPTER.json`、`INTEGRATION.json` をコピーし、`python3 build_viewer.py` で生成する。元の配布ファイルのハッシュと照合できる。操作ロジックは `node test_viewer.js G27_VIEWER.html` で確認できる。実ブラウザの描画確認とは別試験。

API相当の読み取り契約はG26 JSON/CSVと、関係グラフJSON。Viewerは凍結済みJSONを内包して窓・関係のローカル選択を実行する。外部通信、SQLite接続、編集、教師ラベルへの変換は存在しない。Graph/Agent・AE/ES/LIへの導線は公開可能な正式根拠への参照リンク。既存のRuntimeへの挿入と本番適用はHOLD。

Mac実ブラウザでは同梱の `G27_VIEWER.html` を開き、窓をQ3 B2、関係を「時点不一致」へ切り替える。区分3行、関係1件、PROVISIONAL/NOT_TESTED/HOLDの表示を同じ画面で確認する。

G25 DEFERRED_TO_LIT_WIDE_CROSS_REGION_MISSION。LIT全体での方法の一般化と学習済みモデルの移転は別試験とする。
