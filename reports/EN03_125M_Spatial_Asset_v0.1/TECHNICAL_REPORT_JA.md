# EN-03 125mメッシュ面的アセット・Viewer派生追加 v0.1
2026-12-26｜原本の独立SHA検証、保存・回読PASS。実ブラウザHOLD。

## 入力・目的
既存e-Stat 2015/2020 125m国勢調査を、神奈川県E14の一般世帯・人口の**面的統計原本に紐付く派生アセット**として新規登録し、Viewerに年次切替の読取専用オーバーレイを追加。既存のA08面積配分とA05評価・原単位DBは不変。

| 年次 | 原統計 | 統合後報告領域 | Viewer表示領域 |
|---|---|---:|---:|
| 2015 | T001218 | 61,513 | 628 |
| 2020 | T001225 | 61,449 | 625 |

HTKSYORI=2の秘匿元セルには数値を推測配分せず、統合先HTKSAKIとの報告領域として管理。125m単位での統計値を10m実測値と呼ばない。年次・単位・データ系譜を個別に記録する。2015年はGPKG、2020年はGeoJSONの県全域派生。Viewerには対象範囲GeoJSONのみ使用。

## Viewer変更の限界
親G3 rc7 ZIP 260ファイルのうち258ファイルの内容SHAを保持。既存index.htmlおよびsrc/app.mjsのみUI接続変更。新規mesh125_overlay.mjsとGeoJSON 2件を追加した**非破壊派生版**。表示年次切替、世帯密度塗り分け、属性照会を追加したが、Mac実ブラウザのGUI動作は未検証、既存Viewerへの正式配備はHOLD。

## 検証
原本2015 ZIP SHA256 b87349804733345dbe781fcf6150ba74bfe23ffd130b91e57373645d5cc965f6、2020 ZIP SHA256 de4d3666b635d1e64172f3e8da5fd6a799e2c18f0c51ca6638074f1f55a82a82。両ZIP CRC PASS。派生空間形状検証PASS（対象628/625）。Node構文検査PASS。Private LibraryとGoogle Driveへ保存し、それぞれ再取得SHA一致・ZIP CRC PASS。

- 面的アセットZIP SHA256: ac8fc1f18aab46b0395fbca29e18789db8c38b00e492a9fea2b70fa18da66eb7
- Viewer派生ZIP SHA256: 3793c390ef07dac3ad85ab91d3c167b2345e39f9668df7856b3b647d5557ca95
- 元G3 rc7 SHA256: 47e7ff065def6fb8bece736cc6a2f9af8585f55bca07bbb0f64c74f0e26d702d

## 検収ゲート
**技術的生成・保存PASS**。公式メッシュ境界との独立一致、ブラウザ描画・操作、原世帯定義とのEN03評価整合、既存A08置換は別途HOLD。国勢調査の一般世帯とA08の主世帯は区別し、同じ統計量と見なさない。Google DriveにはPDF・図版入りHTML・MDとZIPを保存。公開GitHubにはメタデータ・本報告のみ。