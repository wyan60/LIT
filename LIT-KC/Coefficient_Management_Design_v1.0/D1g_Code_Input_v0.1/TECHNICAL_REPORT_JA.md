# D1g — 既存計算入力と景観参考変数の証拠区分監査

2026-12-28｜資産 `LIT-KC-D1G-CODE-INPUT-001`｜**REUSED_CODE_EVIDENCE_PASS / CROSS_DB_SEMANTIC_HOLD / FORMAL_VIEWER_NO_GO**

## 結論
Phase3の36系列をPhase2の85景観辞書と無理に結び付けない。既存のK2コード経路監査の結果を再利用して、**計算経路で明示された変数名**とD1fの**景観解釈用参考候補76ペア**を分離した。D1gでは元スクリプトや正式原単位DB・Phase2 Knowledge Coreを再実行・変更していない。

## 原本と再利用範囲
- K2原本：`K2_36_FORMULA_OCR_CROSSWALK.csv` 36行、Google Drive [原本](https://drive.google.com/file/d/1Xf8CT8kAWMf53sGSJ70p5XC7APoslAcG/view) を実取得、SHA256 `7dab6302226d6ab4d287ce4c9a2d75117c36fbecfdf23e1fe21b555d442a0a68`。
- [K2先行技術監査](https://github.com/wyan60/LIT/blob/main/LIT-KC/K1K2_Integration/K2_Formula_OCR_v0.1/TECHNICAL_REPORT_JA.md) の**コード証拠水準と原source_member/source_code_lines/source member SHAを継承**。実コードの新規再読込や旧Run真正性の追認ではない。
- [D1f景観参考候補76ペア](https://github.com/wyan60/LIT/blob/main/LIT-KC/Coefficient_Management_Design_v1.0/D1f_Dictionary_Review_v0.1/PHASE2_CONTEXT_CANDIDATES.csv) は文脈関係のみにとどめる。Phase2由来17景観変数の既往候補であり、実際の原単位計算入力と断定しない。

## 36系列のコード証拠区分
|状態|系列数|解釈|
|---|---:|---|
|CODE_PATH_CONFIRMED|18|既往K2監査でコード実装／入力変数名・参照行を確認。ただし歴史的A05のRun認証や科学的採用は別。|
|DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD|17|A04/K14等の出力取込、またはA08下流の処理は見えたが、上流式・観測入力に未確認が残る。|
|NO_EMITTED_RESULT|1|PR03非施設残差は監査候補であり、最終評価系列の出力を確認できない。|
|RELATED_CONTEXT_CANDIDATE|76ペア|Phase2景観変数との意味的関連案。36系列の実入力を示すものではない。|
|SEMANTIC_CROSS_DB_BRIDGE|0|Phase2辞書→Phase3係数・Ruleの正式意味的連結は未承認。|

**18件のCODE_PATH_CONFIRMEDは上流の計算コード経路の証拠水準であり、過去のRunが実行者認証済みという意味ではない。** 17件は輸入済み成果と上流の計算根拠を区別する。

## 代表的な4経路
- **EC01_mean**：A02価格代理値と面積の加重平均。コード経路確認。ただし円/m²への通貨単位認定はHOLD。
- **PR01_Forest2024**：機能対象面積×円/m²/年の候補係数。A03のコード経路確認、地域外挿・科学的原単位の採用はHOLD。
- **EN01**：A05によるA04結果の読込は既往コードで確認。ただしA04内の森林・植生に対する上流計算式はK2では直接未確認。K3-05地形/PC解釈は炭素評価式へ反映しない。
- **EN04_ElectricCO2_Q1**：A08で電力kWh×2015年供給者係数0.500kg/kWh÷1000の計算経路を確認。ただしA04からの電力量の上流生成はHOLD。

## 実装への判断
U01一覧は36系列とコード証拠状態を**読取専用・未承認付きで表示可能な設計候補**。U02は当該式の証拠が実際にある範囲のみ、U03はソースアーカイブ/コード行までの参照のみ。元A05 392,877行のValue/Rule/Runを補完しない。Phase2指標17種を正式原単位の入力として自動接続しない。D2正式DB接続、科学的ADOPTED、本番Viewer変更はHOLD。

## 研究責任者ゲート
関連候補の自動昇格0、正式DB間意味的リンク0。次工程は**未確認上流（A04/K14）の既存証拠を限定照合**するか、**本番DB非接続のU01読取専用候補表示**を別版で検証するかを研究責任者が判断。元原単位DB・Knowledge Core・Viewer・EN01炭素評価は不変。

## 保存先
- [報告PDF 2頁・図版付き](https://drive.google.com/file/d/1-k4A-BjkSDNayfUefR5TmOhHXF5uKX3K/view)
- [画像内包HTML](https://drive.google.com/file/d/17Qyx4lZlllSmINsGcTCRukPzLvwF3JkH/view)
- [完全成果ZIP・SHA/CRC検査済](https://drive.google.com/file/d/1sdFkQSOSbfZVZW7c0r8gkEORMhwJuFcr/view)
