# LIT C7 — Knowledge Core / Coefficient Registry 読取専用ブリッジ v0.1
2026-12-28 / **Adapter実装PASS・合成10/10・画面HOLD表示2/2 PASS / Mac原本データ未取得**

## 目的
既存C6のKnowledge Explorerと原単位管理の外観・導線を保ったまま、正式SQLiteに存在する論理IDと外部キーから、出典・適用・式・観測までのDB内部の関係をグラフ状に追跡する。過去A05計算結果の行単位Value/Rule/Runと、Phase2–Phase3意味的ブリッジを自動生成しない。

## 入力・版
- C6 Private ZIP：バイト不変の基準ファイルを再利用。
- Phase3原単位DBの既往Mac原本SHA：a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85（本環境ではDB原本を再取得できず）。
- Phase2 KCの既往Mac原本SHA：6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd（本環境ではDB原本を再取得できず）。
- SQLite 9登録表（12 evaluation_items、12 coefficient_definitions、45 coefficient_values、18 calculation_rules、56 applicability_rules、312 coefficient_lineage等）は既往監査の登録数。**今回の実原本に対する再実行数ではない**。

## 新しいコード
- `kc_adapter/readonly_bridge.py`：SQLite URL mode=ro&immutable=1、query_only、SHA256固定版許可、WAL/SHM拒否、PRAGMA quick_check/FK検査、読み取り前後SHA。9表の実在IDに限定した参照グラフを生成。科学的承認は常にNOT_ATTESTED。
- `kc_adapter/adapter_ui.js`：両Explorerから同じlocal `verified_snapshot.json` を参照。SHA/版を検証し、DB内FKで確認した関係のみ提示する。未生成・不一致のときは読み込まずHOLD。ブラウザからDB書込なし。
- C6からの既存ファイル変更は `knowledge_explorer/index.html` と `coefficient_explorer/index.html` の2つのscriptリンクのみ。Viewer shell、M01〜M06、M04、地図・GIS・データは変更なし。

## テスト
- 合成SQLite：未知SHA拒否、read-only入力SHA不変、FK一対多関係、値2件、科学的採用遮断、WAL拒否、旧Run誤接続拒否等 **10チェックPASS**。
- 実HTML＋Chromium：原本JSON未配備時、原単位管理とKnowledge Explorerそれぞれ新接続状況のHOLD表示、既存画面の維持、JavaScript例外0 → **2画面PASS**。
- 検査範囲は合成データと既存C6画面。登録済Mac原本のSQLiteファイルバイトはアクセスできなかったため、**実DB内45値に対する抽出・リンク実証は未実施**。本番DBへの書込・公式Viewerリリースも未実施。

## Mac実データの接続方法（例外的に原本がMacに限られるため）
1. 静止したSQLite原本にWAL/SHMがないことを確認。
2. C7 Viewerフォルダ内で次を実行：

```bash
python3 kc_adapter/readonly_bridge.py \
  --phase3-db "$HOME/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite" \
  --phase2-db "$HOME/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite" \
  --out kc_adapter/verified_snapshot.json
```

3. 既存の `python3 -m http.server 8765 --bind 127.0.0.1` からViewerを開く。両Explorerの「原本SQLite」欄にDB内部の証拠付き関係が出る。**当該DB原本の再検査をこの環境で行ったとは主張しない。**

## 重要な注意
- Reference/Registryに値が存在しても科学的ADOPTEDではない。
- 指標・系列とDB item_idの厳密一致のみ。曖昧・候補は線を引かない。
- 既存Formulaと適用条件の意味論、地域移転、Z03計算、NDVI/AE-PCA→炭素算式の転用は対象外。
- 実DBへの本番接続、原単位の科学的採否、Viewer正式releaseは研究責任者ゲート。
