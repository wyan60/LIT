# Issue #65 v1.0-rc2 — Mac 一括検収（最小）

## 親版と修正
唯一の親版は `LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip`。このパッケージは原ファイルを上書きせず新規派生したものです。
G4-Aの境界表示改善、既存M01〜M06、ES GH50、C9、Coefficient Manager、Knowledge Explorerを維持します。
AE–ES bridgeのES16を12件に切り詰めていた表示上限を解除し、全域に戻した際のURLに前回のZ03が残る問題を修正しています。

## Macでの一回の起動
新ZIPの `viewer` 内で `bash diagnostics/G1_G2_G4_MAC_GATE.sh` を実行。
このコマンドでC9は元DBを読取専用で照合します。検収ヘルパーは**PUBLIC集計レシートのみ**をホームディレクトリ `~/.local/share/LIT/Issue65/` 配下に別出力し、PRIVATEの実ID・値をHTTP公開用viewerフォルダへ置きません。ローカル原本DBは一切移動しません。

- G1：コンソールのC9表示とPUBLIC_G1_RECEIPT.jsonのSHA/quick_check/FK、内部Value/Rule/Source実JOIN件数。理論上のリンク0件や正式科学採用と混同しない。
- G2：ESでZ03-7（打戻）を選択→感度分析→「LIT-AE × ES」→画面でもZ03-7、AE大5/中10/細15を切替。ES16の全有効クラス表示と27評価系列を確認。Z03-3が空であることを確認。
- G4-A：既往Macの地図境界USER_PASSを再利用。地域ハイライトとカルテの既往PASSも引継ぐ。
- G4-B：元Z03/UTM/ROI35セルの原因未解明は別研究HOLDで非阻害。

## G3の決定
実原本C9詳細receiptと新RC GUI連携を確認した後、研究責任者が**技術版の凍結可否だけ**判断します。原単位科学的承認、旧A05 Run真性、AE分類原本改変、外部公開は今回しません。
