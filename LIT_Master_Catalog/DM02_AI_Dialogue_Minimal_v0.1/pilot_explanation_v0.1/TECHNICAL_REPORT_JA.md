# DM02-5 Pilot C：根拠付き対話説明パケット v0.1
2026-12-22｜既存Pilot A/Bと接続する独立Pythonモジュール（本体未統合）。

## 目的
「この景観型はなぜ施設農業ではないのか」等の問いに、分類辞書だけで原因や施設機能を断定しない。既存情報・追加証拠・説明保留・研究者判断を明確に分ける。AI生成の前に検証可能な説明パケットを作る薄い層。

## 入出力
Pilot Aの`lit.dialogue.context.v0.1`とPilot Bの`lit.dialogue.knowledge-result.v0.1`、利用者の質問、任意の外部証拠（evidence_id / source_ref / status / statement）を受け取る。Site/Grid/分類版/Z03/大中細分類が対応しない場合は拒否。候補関係を承認済みに書換えない。最大12証拠件数。分類名と対象空間、追加の照合事項、説明状態`not_established`、人間の採否欄を返す。知識書込なし。

## ソフトウェア
- [explanation_packet.py](explanation_packet.py) : deterministic packet composer, no LLM calls
- [test_explanation_packet.py](test_explanation_packet.py) : 5 synthetic fixture tests
- [diagram](EXPLANATION_GATE.svg)

## 実施した検証
同内容のコードを隔離ローカル環境に配置し、`python -m unittest -v test_explanation_packet.py` で5試験PASS（根拠なしで断定しない、明示証拠の保持、選択Context不一致拒否、未検証状態の不正変更拒否、出典なし拒否）。この試験は合成fixtureであり、実際のPhase2 Knowledge Core、Mac Viewer、GEE、実AIに接続した検証ではない。

## 研究解釈上の制約
元の景観分類から温室や農業生産性を確定できない。H27土地利用・GH候補・C11/Phase1の分類変更履歴・時点や解像度の差を照合するまでは`not_established`。これは科学的説明の検証システムではなく、根拠と未解決事項の仕分けである。

## 次
実際のPhase2 Knowledge SQLiteとPilot Aから同一セルContextを取得し、Pilot B→Cの縦断試験を行う。外部で実行するAIには、根拠の格付けを維持して説明させ、研究者の確認なしにKnowledge Coreへ書かない。

## 原仕様
[Minimal Dialogue design](../TECHNICAL_REPORT_JA.md) ／ [Pilot A](../pilot_context_v0.1/TECHNICAL_REPORT_JA.md) ／ [Pilot B](../pilot_knowledge_v0.1/TECHNICAL_REPORT_JA.md)
