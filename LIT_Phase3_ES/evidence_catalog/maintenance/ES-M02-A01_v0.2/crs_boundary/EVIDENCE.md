# ES-M02-A01 v0.2 座標・境界・資料仕様監査

監査日：2026-12-22（JST）。以下は集計・処理方法の技術記録のみ。原本・属性個票・道路座標・網格パラメータ行は非公開作業領域に保持。正式価格層・閾値採用はしていない。

## 結果と判断

1. 藤沢R8の元SHPは日本測地系、平面直角座標IX系（EPSG:30169）。国土地理院が公開する関東用TKY2JGD Ver.2.1.1を公式URLから取得し、ZIP検査・SHA256確認済み。初回、PROJ配布変換グリッドが未配置のためGitHubの第三者保管パラメータで診断したが、全道路頂点に必要な126ノードすべてが公式関東パラメータと数値一致した（改行や空白を含む部分ファイルのバイトは一致しない）。公式原本から再抽出して再計算し、全13,882地物のWKBが初回診断と一致した。今後は公式原本を入力とし、第三者ミラーを必須依存としない。
2. 公式技術資料の手順に従い、元平面座標をTokyo Datum経緯度へ逆投影し、30秒×45秒格子の南西・東・北・北東点を用いて緯度経度補正秒を双一次補間、加算後のJGD2000をWGS84 UTM54Nへ投影した。75,022頂点、必要網格ノード不足0。従来3パラメータ変換との差（変位量）最小0.6687、中央値0.8807、p95 0.9556、最大0.9966m。ただし両変換差は位置の絶対誤差ではない。
3. GSI公式オンラインAPIと3つの任意合成地点で比較。道路頂点をAPIへ送信していない。初回は道路範囲専用の126ノード部分集合を用いたため1点のローカル補間が失敗、2点成功。別版で公式関東ZIPの12ノードを抽出して保管済みAPI応答を再比較し3点とも成功。最大差0.000171m、平均差0.000107m。数値上の実装整合を検証しただけで、現地独立基準点での地理的位置精度評価は未実施。既存pilot画像が同一TKY道路原本に合わせられているため、その結果を独立GCPと見なさない。JGD2000→WGS84のPROJ変換宣言精度1m。正式な絶対精度・採用承認は保留。
4. 2026-01-01基準の国土数値情報N03神奈川版を公式URLから取得。ZIP検査PASS、内包SHPのEPSG:6668、行政コードN03_007=14205の193ポリゴンを確認。旧2015年境界は比較用に保持。2026年版個別ページにはCC BY 4.0と明記。LITの解析結果で利用する場合は出典・加工者・加工した旨・当該ページを明記。原データをGitHub再配布しない。境界データの参考元に国土地理院の測量成果が記載されているため、法令・測量成果の別途適用があれば従う。
5. 路線価単位：市公式説明は固定資産税路線価を標準的土地1m²あたりの価格と定義。R8原SHP公開ページにはROSEN_Kフィールド単位・倍率・NULL/特殊値コードの定義が明示されていない。pilot表示数値との既存一致結果は補助的。DBFは文字型（ROSEN_K、ROSEN_N）であり、生値を保持し、価格単位を未承認のまま決めない。元・派生値の公開、実価格断定、評価用途への正式採用を保留。
6. 市の通常HPの著作権方針では法定例外を除く無許可転載・改変等を制限。市のオープンデータ利用規約はオープンデータライブラリを対象とするCC BY 4.0だが、その掲載ページに路線価SHPの明示掲載が見つからない。地理空間情報のリンク先はweb検索ツールでアクセスできず、R8 SHPが当該ライセンス対象であるとの確証なし。権利者に確認が必要。Viewer画像原本・OCR行・座標・派生価格層の非公開継続。国土数値情報N03ライセンスと藤沢R8／全国地価マップの権利を混同しない。

## 公式資料

|資料|URL・確認事項|
|---|---|
|GSI TKY2JGD配布|[パラメータ配布](https://www.gsi.go.jp/sokuchikijun/tky2jgd_download.html) — Windowsインストーラ配布終了、座標変換パラメータVer.2.1.1、関東版リンク。公式[関東ZIP](https://www.gsi.go.jp/common/000185219.zip)。|
|GSI 技術根拠|[世界測地系移行のための座標変換ソフトウェアTKY2JGD](https://web1.gsi.go.jp/common/000040231.pdf) — 3章、6章付近の図4/式9：格子間隔30″×45″、南西隅対応、4点双一次補間、B2=B1+dB/L2=L1+dL、欠測時の3パラメータ手順。今回は全必要ノードが存在したので欠測代替なし。|
|GSI API|[測量計算API仕様](https://vldb.gsi.go.jp/sokuchi/surveycalc/api_help.html) — TKY2JGDのGET、sokuti=1、Place=1、経緯度、10秒3回。|
|藤沢市R8 SHP|[固定資産税路線価図データの公開](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/rosenka.html) — 2026-04-01更新、2026-01-01基準、市全域、TKY／IX系。|
|藤沢市評価の定義|[土地の固定資産税評価](https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/tochihyoka.html) — 標準的土地の1m²当たりの価格。|
|藤沢市通常HPの著作権方針|[著作権・リンク](https://www.city.fujisawa.kanagawa.jp/kouhou/shise/koho/hp/chosakuken.html) — 一般的著作権方針、法定例外のほかは許諾を求める。|
|市オープンデータ|[ライブラリ](https://www.city.fujisawa.kanagawa.jp/kyoso/shise/kekaku/kakushu/datalibrary.html) / [規約PDF](https://www.city.fujisawa.kanagawa.jp/documents/13230/riyoukiyaku20250401.pdf) — 対象とライセンス、路線価SHPへの直接適用未確認。|
|全国地価マップ|[留意事項](https://www.chikamap.jp/chikamap/chikamap/Content/pages/notice.html) — 各市町村から受領した固定資産税路線価データの公開。市公開図面と一致していることまでは保証していない。|
|国交省N03|[行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html) — 令和8年1月1日、JGD2011、CC BY 4.0、N03_007自治体コード。神奈川版[ZIP](https://nlftp.mlit.go.jp/ksj/gml/data/N03/N03-2026/N03-20260101_14_GML.zip)。|
|国交省規約|[コンテンツ利用規約](https://nlftp.mlit.go.jp/ksj/other/agreement.html) — 2026-03-23施行、出典・加工記載、個別法令の制約。|

N03出典候補：国土交通省「国土数値情報（行政区域データ、令和8年版）」（https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html）をもとにLITで抽出・座標変換・10m格子化して作成（CC BY 4.0）。

権利者確認事項：藤沢R8 SHPのROSEN_Kフィールド定義（円/m²か、倍率、項目例外値）、公開ライセンス、研究用途の派生加工・公開集計・Viewer再配布の条件。市資産税課へユーザーが確認する必要あり。今回は問い合わせ送信・許諾申請は行っていない。

## 保存・再現性

- `mesh_requirements.py`：道路に必要な網格ノード抽出
- `source_access_config.json` / `try_sources.sh` / `source_access.log`：入手情報・試行経過
- `tky_grid_diagnostic.py` / `tky_grid_summary.json` / ログ：初回診断（公式一致確認以前の留保は歴史記録として保持）
- `official_parameter_validate.py` / `official_parameter_validation.json` / ログ：公式126行照合とPROJ操作
- `verified_official_roads.py` / `verified_roads_summary.json` / ログ：公式パラメータで別版出力、全地物WKB一致
- `gsi_api_check.py` / 設定 / 集計 / ログ：独立ソフト照合初回失敗を含む
- `gsi_api_recheck_v02.py` / `gsi_api_recheck_v02_summary.json` / ログ：3点再照合、再実行可能
- `manifest.json`：非公開資産の識別子・SHA、公開技術記録のSHA
