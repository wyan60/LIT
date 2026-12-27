# K3-02 1,440セル空間分布・ブロックCV事前監査 v0.1
2026-12-27 | Asset: LIT-KC-K3-02-SPATIAL-AUDIT-001 | **SPATIAL_DESIGN_QA_PASS / MODEL_FIT_NOT_STARTED**

## 実データ
K3-01 GEE限定抽出の重複除外済みPrivate CSV 1,440固有セルを解析。S06 167,245セル母集団の代表標本とは証明していない。全15景観型あり、件数は Fine15 1=56,2=65,11=58,12=52,21=90,22=70,30=83,40=89,50=205,60=164,71=46,72=49,80=224,91=97,92=92。

## 分割候補（モデル未実行）
|ブロック幅|占有ブロック|単独サンプルブロック|5fold検証行範囲|各fold全15型|100m buffer 学習行範囲|
|---|---:|---:|---:|---|---:|
|100m|968|617|288–288|Yes|740–749|
|250m|280|14|288–288|Yes|958–988|
|500m|72|0|285–291|Yes|1045–1074|

EPSG:32654固定10mグリッドのrow/colを100/250/500mブロックに決定的割当。ブロックを分離した5foldに、今回の標本では全15分類が出現した。100m buffer感度は**サンプル点の位置**のみを用いるChebyshev距離であり、連続全域での漏洩禁止を証明していない。分割は件数均衡目的でありクラス別holdout精度、空間自己相関距離は未評価。

## 判断
250mを比較の中心候補、100m/500mを感度候補として維持。ただし優劣は科学的に未決定。モデルfit、CV精度、係数採用なし。原本GEE、A05、正式Knowledge Core、原単位DB、Viewer、shadowを変更していない。

## 証拠
- [Drive 3ページPDF](https://drive.google.com/file/d/18m3FtLSu1xZgpUdrxJZ2NBZ0a6vnvEWj/view)
- [図版埋込HTML](https://drive.google.com/file/d/1vyAkgxl6eD-QGvG4M6uLSQnFN-nekLI3/view)
- [監査JSON](https://drive.google.com/file/d/19qmOmHWbPNTHd8KI3KTUDcbW-OIdWFU3/view)
- [景観15型件数CSV](https://drive.google.com/file/d/15idXarzTBPQ_GU67jsg9kN3kRYSh6osM/view)
- [Private完全ZIP](https://drive.google.com/file/d/1xl5fjR3FmrP7Y4uhCy8QkYw5jVupkxKx/view), 1,297,736 bytes, SHA256 `ca14f0152e49155138e4c0d4c2ed8d64fbca548cbff485e4afc30e733aa95203`, ZIP CRC PASS. ZIP内に実サンプル点の空間分布図、block別CSV、検査コード、MD/HTML/PDF、SHA一覧。
- Drive metadata SHA/サイズの照合PASS。公開GitHubには集約値のみ。個別点の元CSV・詳細図はPrivate保存。

## 残HOLD
全母集団との標本代表性比較、クラスごとのfold十分性を踏まえた推定可能性判定、空間自己相関スケール、推定モデルと空間CVの実行・独立精度、科学的採否。研究責任者ゲートで停止。
