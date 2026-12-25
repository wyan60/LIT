# LIT G3 v0.9 UI統合・表表示技術報告
2026-12-25｜**技術回帰PASS／研究責任者Mac GUI未検収**

## 対象と変更
研究責任者が4/4機能PASSとしたG3 v0.8から非破壊派生。凍結済み基本設計v1.0の操作順序「空間対象→評価群→ストック/フロー→モジュールと出力」を画面に明示。共通ツールバー、GH75参考比較A/B、MAP・M01〜M06のタブ、状態表示、iframe表示領域を余白・高さ・窓幅に応じて整理。MAPタブを先頭に配置したが、**地図とモジュールは従来どおり切替表示**であり、同時表示への設計変更はしない。

表のPresentation Adapterを共通シェルに追加し、各独立iframeの表示時にCSSを注入する。列幅上限、長いラベルの折返し、単純数値セルの右寄せ・tabular-numsを適用。元のHTMLデータ・CSV・評価値には触れない。複合セルなど一部表現は対象外で、Mac GUIで追加確認が必要。

## 変更範囲
親v0.8から変更した既存ファイルは **index.html / shell.css / shell.js の3件のみ**。M01〜M06の独立試作HTML、MapLibre・GH50/GH75・GIS、A05、原単位、42相関、施設農業特別レポートv0.2はbyte不変。

## 技術検証
- 親v0.8 ZIP SHA256、CRC・旧ファイル全件の差分検証PASS（既存差分3件のみ）。
- shell.jsのNode構文検査、同期契約テスト、Z03名称32件テストPASS。
- 既存ViewerのNodeテストファイル9件PASS。
- 生成ZIP CRCとManifest **243ファイルSHA一致**。
- Private Libraryから保存後に再取得し元ZIP SHA256完全一致。
- Mac Chromeでの画面表示・テーブル列幅/数値右寄せ・サイズ依存・全6モジュール回帰は**未検収**。

## 保全・ゲート
資産 `LIT-ES-G3-INTEGRATION-001`、増分v0.9。PRIVATE ZIP `LIT-ES-G3-INTEGRATION-001_v0.9_20261225_PRIVATE.zip`、10,654,191 bytes、SHA256 `acd0183eab7521dfbe83aded23921b77bef595e7d597b382326e292779000c5e`。Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。旧v0.8を保持。G3 v0.8機能限定Mac PASSは履歴として保持するが、v0.9新UIのG4 GUI PASSとはみなさない。科学的G2/G5、正式昇格、ライブRAG/KG/LLM接続はHOLD。

![共通操作とモジュール表示](UI_V09_LAYOUT.svg)
