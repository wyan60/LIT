# DM02-6｜対話型研究Viewer UX最小仕様 v0.1
2026-12-22｜設計案・実装未着手

## 上位方針
**LITは結果プレゼンテーションのためだけのViewerではなく、人間とAIが地理的問いを立て、分析し、意味を検証して知識を更新する研究環境である。** ただしシステムは簡潔に保つ。既存MapLibre Viewerを維持し、小さな対話欄を追加する。新規大型AI基盤・多数のAgent・初期段階のKnowledge Graph DB移行は不要。

## 画面設計：3領域
1. 地図：既存景観ラスタ、Z03、レイヤー選択、地点・セル選択機能をそのまま使う。
2. 選択Inspector：row/col、分類IDと名称、Z03、格子・分類版、参照年、関連Data/Knowledgeの状態。選択セル中心とクリック位置は別に保持し、混同しない。
3. AI対話：質問、根拠付きの回答、根拠/未確定表示、必要時の分析実行提案、研究者の知識「保存/修正/保留」。対話欄は開閉式。スマートフォンでは地図の上に重ねる/下部シート表示とし、地図を狭くし続けない。

## 4ステップの体験
**見る・選ぶ → 問う → 調べる → 判断する。**
- 初回は1クリックのセル選択から開始し、長い入力フォームを要求しない。
- 問いの文脈に、選択状態・時点・シナリオ・Dataの版を添える。
- 既存Knowledge Coreの登録事実と未検証候補を区別する。必要な演算は既存Methodを探してREUSE優先。勝手なSQL実行はしない。
- 根拠不足時は「未確定」と表示し、確認する資料や次の分析を提案する。
- 研究者が知識として残すものだけをドラフト化する。会話全文を自動でKnowledge Coreへ昇格させない。

## 最小実証ユースケース
問い：「このセルの景観型は施設農業を意味するか？」
既存の細分類→関連する資料・C11/C12の判断履歴→GH施設候補/土地利用の照合必要性→AIの非断定的な説明→研究者による採否。
**例示用のセル・回答を実証済みの観測結果と扱わない**。

## 初期実装境界
- Pilot A：Viewerの選択状態をContext JSONへ。
- Pilot B：SQLite Knowledge Coreに限定SELECT。
- Pilot C：根拠と未検証・解釈保留を保持する説明パケット。
- Pilot D：契約形式の合成試験用runner。
- DM02-6は**この4つを利用するUX設計のみ**。実Viewer統合、Knowledge正本DB、LLM API、本番権限やブラウザ受入は未実施。スマートフォンで議論中のためMacでの実行試験は保留。

## 実装を増やさない条件
追加すべき部品は、小さな対話欄、現存Selectionを取り出す橋渡し、Evidence/Knowledgeへ問合せる既存資産利用インターフェースのみに限定する。説明パケットはAIの作話を防ぐ契約であり、別の巨大な推論システムではない。

## 初期受入試験
- 選択セルのrow/col、属性、Z03、版が変更なく対話Contextに渡る。
- 無効セルや時点・格子不整合を拒否する。
- 辞書の分類・指標・候補状態を保ち、景観型から土地利用機能を断定しない。
- 知識の保存は人間の明示操作だけで発生し、原Knowledge DBを上書きしない。
- Viewerの従来の地図表示・Z03・セルInspectorが退行しない。
- モバイル幅で地図操作と対話欄の開閉が共存する。
- 新規サービスやAgentを前提とせずローカル優先で運用できる。

## 関係資産
[上位思想](../DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.md)、[最小対話契約](../DM02_AI_Dialogue_Minimal_v0.1/TECHNICAL_REPORT_JA.md)、[Pilot A](../DM02_AI_Dialogue_Minimal_v0.1/pilot_context_v0.1/TECHNICAL_REPORT_JA.md)、[Pilot B](../DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.md)、[Pilot C](../DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/TECHNICAL_REPORT_JA.md)、[Pilot D](../DM02_AI_Dialogue_Minimal_v0.1/pilot_vertical_v0.1/TECHNICAL_REPORT_JA.md)。

## 2026-12-22 追加設計決定：AI対話を一つの機能群として扱う
ユーザー決定：AI対話は単一の統合機能群であり、A〜Dの例示は任意の質問ヒント（A この場所を知る、B 比較・分析、C 解釈・検証、D 知識をまとめる）として選択可能にする。研究者は常に自由質問を入力できる。提示候補は強制ワークフローや別個のAI Agentではない。途中の方向転換・問いの追加を許容する。既存Pilot A/B/C/Dは内部の技術実証段階であり、画面に表示するA〜Dのヒントとは区別する。候補を選ぶ操作と自由質問のいずれも同じDialogue Adapterに渡す。表示文言・候補は将来変更可能で固定Ontologyにしない。これはUX設計の承認であり、現行Viewer実装済みではない。
