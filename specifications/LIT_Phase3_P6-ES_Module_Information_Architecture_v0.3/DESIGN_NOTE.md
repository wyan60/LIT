# LIT-ES 情報設計 v0.3 — Knowledge Core・ES相関分析の統合
2026-12-23｜研究責任者議論に基づく更新｜**ARCHITECTURE_ACCEPTED / CODE_NOT_CHANGED / SCIENTIFIC_INFERENCES_HOLD**

## 1. 設計上の決定
LIT-ESの中心はES16景観図・Z03選択とし、Knowledge Core/Knowledge Graphを「AIに聞く」だけの補助ではなく**ES地域特性、ES相関・比較、AIに聞く**で共用する。LIT-AEの「パッチ」は形態分析だがLIT-ESでは生態系サービス間の相関・相乗・トレードオフを機能分析の重要な見せ方とする。**6モジュールは維持し、第四の「ES地域比較」を「ES相関・比較」に拡張**する。Z03や同質景観の地域比較もその中に残す。名称候補は表示名称辞書の採用過程で検収する。

### メイン画面の6モジュール
| モジュール | 表現するもの | 主工程 |
|---|---|---|
| ES概要 | 選択地区の三軸、12指標、評価適用率・保留、診断結果の概況 | R03/R05→R07再配置 |
| ES構成 | 景観16型の対象面積・寄与・ストック/フロー構成 | R07 |
| ES地域特性 | 地域・型の特徴と指標の関係、出典・注意・**検証状態を伴うKnowledge Coreの定型説明** | R07（限定部分KG） |
| **ES相関・比較** | **相関・トレードオフ・相乗的プロフィール**、型間/型内/Z03間の比較、GH50/75感度 | R07 |
| レポート | 根拠付きES結果・図表・CSV・PDFの出力、診断値と仮説を区別 | R08 |
| AIに聞く | 同じKnowledge Coreを質問応答で探索、数値/原典/Runのトレースと仮説区別 | R09 |

## 2. 相関分析は既存EV03・EV03Aを再利用
- EV03：既存16型の型間/型内の指標関係252行、対象面積率と適用率の分解256行、7知識候補、393機械検査。Spearman型等重み/面積加重・ポリゴン面積加重を区別。
- EV03A：地価代理と水田・露地畑作・施設農業を分けた30地価分布、66関係、96型別行、47検査。原単位一定なら相関は定義できない。
- EV02：同じ景観型でも異なる機能を持つこと、年次・分母・立地・施設用途を区別した9知識候補。
- **いずれも診断結果であり、正の関連を実証済みの相乗効果、負の関連を因果的トレードオフと呼ばない**。共有分母、適用率、空間依存、統計尺度、候補GH50/75、価格単位・原単位の未承認を明示。
- 0・NULL・適用不可・計算対象面積が0のときの構造的ゼロを区別。異指標の単純合計・混合点数化をしない。

## 3. 一つのKnowledge Core、複数の表示
**構造化表現の案**：`Region`、`LandscapeType`、`ESIndicator`、`EvaluationUnit`、`Observation`、`CoefficientValue`、`Rule`、`Source`、`Run`、`Finding`、`Evidence`。関係は`has_class`、`evaluated_by`、`computed_from`、`uses_rule`、`derived_from`、`supports_finding`、`compares_with`などの**確認済みID接続のみ**。候補・仮説・不一致は`candidate`または`unverified`として別扱いする。
- **地域特性**：固定形式の説明カード。「観測・計算で確認できる事実／比較結果／検証付き知見候補／解釈上の注意」を分けて出す。LLMに自由生成させる必要はない。
- **相関・比較**：定義された集計尺度、分母、値の出所、候補分類版を指定した上で散布図・順位相関・地域対照を描く。図からKnowledge CoreのFindingとEvidenceへ逆引き。
- **AIに聞く**：選択中の`selectedZ03Id`, `unit_kind`, `metric_id`, `scenario`を引継ぎ、同じverified fact、監査HOLD、条件付きFindingから説明する。根拠のない因果、正式承認、施設GH閾値の決定をAIが創作しない。
- A05最終出力行の実使用`value_id`は未確証。R05-A1で得た上流`source_stage`を実使用原単位の証明に昇格させない。

## 4. 工程と受入
- **R07-0**：LIT-AE由来のZ03選択（Z00/32地域）をES地図へ移植。ESの独立評価Contextを保持。
- **R07-1**：A05/A06/EV01/02/03/03A成果を、再計算せず`verified_facts / diagnostic_findings / hold`の三層で整理する部分Knowledge Coreを作る。IDのない推論リンクはHOLD。
- **R07-2**：ES概要/構成/地域特性/相関・比較を実装。相関パネルは元の分析単位・分母・基準版・比較条件を表示し、相関を因果にしない。GH50を通常表示候補、GH75を詳細感度として保全。
- **R08**：レポートと表示名称辞書の一括適用、ESの相関図を含む図表出力。既存ID/数値・PDF/CSVの契約維持。
- **R09**：同じKnowledge Coreに基づく根拠追跡可能なAI質問応答。対話の裏で未承認関係を自動登録しない。
- **R10**：3モジュール間の表示数値・出典ID・結論レベル一致、Z03/GH地域のContext、NULL/HOLD、計算値ハッシュ、ブラウザ・PDF・復元を検収。
工程ごとにAgentが調査/実装→SHA・コード・MD+図版HTML+SVG・Run確認→研究責任者が検収し、そこで停止。

## 5. 保全・留保
既存のR05-A2、R04-A3 v0.7、A05 27変種、K19係数DB、R01のGH50/GH75二系統は変更しない。GH50正式採用、知見の独立精度検証、因果推論、AIの科学的解釈、名称辞書最終採択はそれぞれ別ゲート。**本件は仕様策定でありモジュール完成を意味しない。**

### 既存の証拠
- [EV03](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03_tradeoffs_v0.1/TECHNICAL_REPORT_JA.md)
- [EV03A](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV03A_agriculture_v0.1/TECHNICAL_REPORT_JA.md)
- [EV02](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV02_within_class_contrasts_v0.1/TECHNICAL_REPORT_JA.md)
- [EV-DM01](../../LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV_DM01_validation_closeout_v1.0/VIEWER_REQUIREMENTS.md)
