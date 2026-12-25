# LIT-ES M03 二地域・二同質ポリゴン比較 v0.1（2026-12-25）

**独立Private HTML試作。Mac GUI一括検収・科学的承認HOLD。**

研究責任者がM01〜M06を一通り揃えてから検収する方針を指定。M03は既存GH50 Z03同士（32地域）およびGH75同質景観ポリゴン同士（7,264件）の**同一種類の2地点比較**として作成。Z03はGH50景観16型面積構成・A05 27評価変種、GH75は既存EV02の13診断変種を参照。

親Private Viewer `LIT-ES-MOD-IMP01-001_v0.1_20261224_PRIVATE.zip` の現物SHA256 `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb`を確認。元計算・原単位・GH50/GH75・GIS・Viewer変更なし。

比較画面では A/Bの面積ha、セル数、景観構成（Z03の16型面積ha/%、GH75は単一型）、指標の原値・単位・分母・元status/coverageを横並びで表示。未収録/NULL/未適用は0に変換しない。異単位の合算・無条件の比率算定をしない。GH75ポリゴン表示はGH50評価基準の自動変更ではない。

機械試験：Z03の16景観面積合計=地域分類済面積 32/32 PASS、GH75データ7,264件、13既存変種、JS `node --check` PASS、ZIP CRC・内部ファイルSHA整合PASS。

成果Private `LIT-ES-M03-LAYOUT-001_v0.1_20261225_PRIVATE.zip`、サイズ1,121,166 bytes、SHA256 `f39926a6cf32a146993c0d145d502920d8b8419643f5893ec69c41a01fecd38e`、保存先 `/LIT_R07_Private/M03_Design/`。内部にPrivate比較データ、独立HTML、AUDIT、レポートMD/HTML、模式図SVG、Manifestを格納。GitHubにはデータ本体を掲載しない。

**HOLD**：共通地図クリック同期、Macブラウザ実機確認、科学的価値評価の承認、地域間相関の新計算、正式Viewer統合。次の段階はM04を別の検証ゲート付きで開発する。

![M03比較方式](M03_COMPARISON_DIAGRAM.svg)
