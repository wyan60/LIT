# R07-L3 Mac実機受入追補（2026-12-24）

## 検収情報の性格
以下は**研究責任者が提示したMac Terminal出力およびChrome画面報告・スクリーンショットに基づく**受領記録。AIによる独立Mac操作や現物原CSVの再実行ではない。元の記録・ZIP・GIS・評価結果は不変更。

## 1. 本物のGitHub原台帳の結合試験
ユーザーMacで `full_registry_acceptance.py` を実行し、`status: PASS`、`check: R07-L3_FULL_REGISTRY_READ_ONLY`。
- `git_blob: PASS`
- `45_rows_14_columns: PASS`
- `full_csv_local16_public0: PASS`
- `sha_id_regression: PASS`
- `register_add_then_deny_sha_and_missing: PASS`
- Git blob: `1c0fc399ea451089ed5ef0f206c90118a19c431b`
- 原CSV SHA256: `a322e142da30cf242953564e19e37912b2bbdd73c64c6fe1c0f8b264326701c3`
- Local: 16, Public: 0
- `browser_test: NOT_RUN` はこのCLIランナー自体がブラウザ試験を行わない意味で、下記ユーザー実画面確認とは区別する。
- Terminal末尾の `zsh: parse error` は検査PASS後のプロンプト貼付による別エラーとみられ、本ランナーのPASSを取り消すものではない。

## 2. Mac Chrome
ユーザーは **「ae, es,両画面ともok」** と報告。追加スクリーンショットでは `127.0.0.1:8788/lit-es-viewer/` にて、解析ラスタ選択（最近傍道路地価代理面）、不透明度76%、地図と道路ベクトル、セルInspector（row158/col206、Z03=7）、GH50/GH75同分類、A05評価パネルへのリンクを視認。画像はページの表示と選択セルの存在を支持するが、画像1枚だけでは全操作回帰を証明しない。

## 3. 判定
- **PASS（ユーザー実機報告）:** GitHub原CSV45×14結合・ID/SHA・追加と拒否fixture、AE/ES双方の画面起動とES画面表示。
- **HOLD:** 新規Registry追加によるViewerメニュー動的反映をChromeで直接確認する一連の操作、AE汎用overlay接続、地価属性クリック、公開権限/科学承認。
- Userの「ok」は本追補・残課題切分けの承認として記録し、全未検証項目への無条件ACCEPTとはみなさない。
- 工程状態: `R07-L3_MAC_REGISTRY_AND_RENDER_PASS__DYNAMIC_ADD_BROWSER_HOLD__DIRECTOR_GATE`。後続工程着手は別途明示的検収判断までHOLD。
