# LIT Phase3 UI判断 — Knowledge Explorer入口の配置（2026-12-28）

状態：**DESIGN APPROVED / GUI IMPLEMENTATION NOT STARTED**

研究責任者は、既存Viewer左側の「感度分析」折畳みパネル内に、既存「原単位管理（根拠を参照）」と**「Knowledge Explorer（知識を探索）」**を並列配置する案を採用した。

## UI配置
- 左サイドバー「感度分析」の現在の「施設農業の抽出条件」とGH50などの選択UIは現状維持。
- 同パネル内に「原単位管理」と「Knowledge Explorer」の2導線を並列配置。列幅に余裕がなければ縦2行で表示し、同階層であることを表現する。
- 両導線は独立ワークスペース（原単位管理U01〜U06／Knowledge Explorer）を開く。M01〜M06のタブを増設・置換しない。モジュール状態・地図・Z03・評価群・系列の現在Contextを参照専用で引き渡す。
- 現在の原単位管理入口がM02 provenanceへリンクしている既存動作は、独立U01〜U03接続の受入まで壊さない。実装時は既存導線からの遷移と戻りを非破壊で確認。
- Knowledge Explorerは概念・関係・Evidence・出典・Run・科学的判断を参照するが、係数編集や科学承認UIは持たない。

## 検収条件
1. 両導線の表示、キーボード操作、画面遷移と戻り。
2. Z03/景観/指標/系列Contextの引継ぎ・不明項目の明示。
3. 既存M01〜M06・M04の3候補・地図・原単位管理の非回帰。
4. 未承認/NULL/科学HOLDと歴史的Value/Rule/Run未認定を維持し、新しいDB書込・正式公開は行わない。
5. 独立派生Viewerで試験し、実機GUI・成果MD/図版HTML/PDF/SHA・正式保存とCatalog回読。

## 境界
本記録は**位置と導線の設計判断**であって、実装・動作検収の完了ではない。Knowledge Coreは共通L2基盤で、Viewer各M01〜M06から根拠参照できる原則を維持する。M04の既往研究機能は変更しない。

関連：LIT-KC/Knowledge_Integration_Decision_20261228.md、Issue #62、Issue #64。
