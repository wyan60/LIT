# G2-04 研究工程終了・次工程引継ぎ記録 v1.0
2026-12-26｜研究責任者による工程区切り承認

## 完了した範囲
- AE Fine15 と Sentinel-2 NDVI 2017 の景観別関係、PC1–15相関（S02）、同一NDVI帯のPC差（S03）、H27土地利用×景観×NDVI（S04）を確認。
- S05 GEE画像表示を確認。S06 景観15区分別 OLS（NDVI = β0 + β2 PC2 + β5 PC5 + β10 PC10）は、167,245セル、R² = 0.220–0.491の標本内説明力。S07の閾値・非線形性観察は探索的であり、閾値確定ではない。
- S08で関連文献を一次整理。学術的新規性は独立に精査する必要がある。
- 条件依存型・動的原単位の**基本設計原則**を採用。「原単位の計量原理は同一でも、適用する計算式・変数・数値は景観・用途・地域・時点・評価目的によって異なり得る」。すべての指標にNDVIやPCAを強制しない。
- Knowledge CoreにVariable Registry、Formula Registry、依存関係Graph、根拠・Run系譜を追加する構想を次工程へ引き継ぐ。変数の目的／説明役割はモデルとの関係で定義。

## 研究責任者の範囲決定
- EC01は路線価を利用した10m価格代理面による**空間的相対差の精緻化を実施済み**。既存面をREUSE。新規地価回帰・形成要因寄与分析・厳密査定は実施しない。
- EN03/EN04関連の建物立地によるモビリティ由来CO₂は将来応用候補として記録するが、今回の市街化調整区域主体の評価には適用しない。
- 施設農業GH160は土壌炭素を対象、収穫作物の地上部バイオマスは土地に残るストックとして0計上。現行のEN01土壌対象の実装適合は次工程で個別確認の対象。
- 既存AE15→GH160重畳ES16の分類、EN01計算結果、係数DB、Viewerは改変しない。

## 完了・未完了の境界
**完了**：G2-04の観察・研究方針検収、図版入り総合報告 v1.0、研究判断の追加補遺・系譜記録。
**HOLD**：M2aから炭素原単位への数値換算、独立炭素観測による較正、景観別関数形の正式採用、空間holdout、Knowledge Core/SQLiteの改変。
**科学的意味**：S06のR²はNDVIの標本内説明力であって、炭素の真値精度ではない。

## 次工程：Knowledge Core／関数型原単位モデルの設計
1. 既存SQLite・Knowledge Core・ES係数台帳の構造とキーを照合し、原本不変の追加スキーマ案を作る。
2. Indicator / Variable / Model / Formula / Parameter / Applicability / Asset / Run / Evidence の関係・条件別モデル選択規則・循環検出を設計する。
3. 固定原単位、入力済み空間変化原単位（既存EC01）、関数推計原単位（候補EN01等）の3型を区別する。
4. 科学的採否・係数変更は別の研究責任者ゲートで停止。

## 参照
- [G2-04総合技術報告PDF](https://drive.google.com/file/d/1Xtrt8hkL7xTnRudGgpYSbYH6aYt6Z-vK/view)
- [S06検証](G2-04_S06_NDVI_OLS_VALIDATION_20261226.md)
- [S08文献](G2-04_S08_LITERATURE_SCREENING_20261226.md)
- [原単位関数型の一般化](G2-04_FUNCTIONAL_COEFFICIENT_GENERALIZATION_DECISION_20261226.md)
- [指標別目的変数](G2-04_INDICATOR_SPECIFIC_TARGET_VARIABLE_POLICY_20261226.md)
- [Knowledge Coreの多段階依存](KNOWLEDGE_MODEL_DEPENDENCY_DESIGN.md)
- [EC01研究範囲訂正](G2-04_EC01_SCOPE_CORRECTION_20261226.md)
