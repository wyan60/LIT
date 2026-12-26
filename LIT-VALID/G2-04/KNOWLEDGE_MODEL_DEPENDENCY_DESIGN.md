# LIT Knowledge Core構造拡張：指標・変数・原単位推計の多段階依存
2026-12-26｜研究責任者の概念的指摘｜具体モデルと既存DB改変はHOLD

## 発見
G2-04で景観条件によってNDVIとAE-PCAの関係が異なることを観察し、景観別に説明変数と関数形を選ぶ原単位モデルを構想した。これを経済性・生産性・環境性に一般化すると、**一つの指標・空間変数がモデルAでは目的変数、モデルBでは説明変数**となる。EC01では地価（円/m²）が目的変数、G2-04 M2aではNDVIが中間目的変数であった。これらを一律にNDVIやPCAで説明するわけではない。

## 理論的区別
- 数学的な非線形：閾値・飽和・交互作用等の関数形であり実測検証を要する。
- 知識・演算上の多段階依存：原単位も別モデルの出力となり、評価式の入力となる。各式が線形であっても成立する。
- 循環依存：指標AとBが相互に説明変数となる場合、同時循環は検出・拒否し、時間差・固定点モデル等は明示的な別契約による検証後に扱う。

## 二層の計算
`c_{j,i}(x,t)=f_{j,i}(X_j(x,t); θ_{j,i})`
`E_j(x,t)=A_j(x,t)×c_{j,i}(x,t)`（面積・数量は指標の分母に応じて変える）。

推計した原単位と評価値を分離する。中間的なNDVI説明係数を炭素密度係数へ転用しない。

## Knowledge Coreへの拡張
既存の `evaluation_items → coefficient_definitions → coefficient_values / calculation_rules` は維持。
- Variable Registry: 変数の単位、年次、空間スケール。TARGET / EXPLANATORY / INTERMEDIATEなどの**役割はモデルとの関係**として管理。
- Formula Registry: 関数形・版・パラメータ・入力／出力変数・適用景観・条件。
- Dependency Graph: 入力資産、推計モデル、原単位、評価式、評価指標、結果の有向系譜。
- Evidence / Validation: 実測とモデル推計の区別、独立検証、研究判断、出典・適用条件・不確実性。
- Computation Core: 依存関係を解決しRunと出力SHAを管理。Viewerから式と資産系譜を追えるようにする。

## 検収
研究責任者の構造上の問題提起として採録。既存DB/EN01等の計算値・Viewerは変更しない。具体スキーマ、モデル、係数、学術精度と自動フィードバックはHOLD。次の設計ゲートで既存Core契約に照合する。

参照：[指標別変数方針](G2-04_INDICATOR_SPECIFIC_TARGET_VARIABLE_POLICY_20261226.md)、[管理規程](../../LIT_Master_Catalog/MANAGEMENT_POLICY.md)。
