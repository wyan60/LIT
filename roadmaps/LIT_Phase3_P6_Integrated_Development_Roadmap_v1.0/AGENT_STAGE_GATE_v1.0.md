# Agent段階実行と研究責任者検収ゲート v1.0
2026-12-23｜正式運用決定｜実Agent未起動

## 決定
**LIT開発はAgentに全工程を一括委任しない。各工程で必ず停止し、研究責任者の判断・検収を経てから次工程へ移る。**

## 実行手順
1. 工程起動前：Master Catalog、管理規程、関連台帳、既存正本を選択的に確認し、工程ID、対象、入力SHA、権限と禁止変更を決める。
2. Agentに単一工程だけ委任する。実行前のコード、設定、入力manifestを保存し、REUSE／UPDATE／NEW／HOLDを明示する。
3. Agentがコード・出力実体・実行ログ・SHA・検証結果・未解決課題・MD＋図版HTML＋原図を提出する。
4. 親側で成果回収・回読・技術的整合を検証する。Agentの完了宣言だけでは受入不可。
5. 研究責任者が ACCEPT、REVISE、HOLD、REJECT のいずれかを判断し、採否理由と根拠を残す。
6. **明示的ACCEPTを得るまで依存する次工程・下流Agentを起動しない。**

## 運用境界
最初の工程はR00。R00の成果を研究責任者が検収するまでR01以降に着手しない。科学的承認・係数の採用・GH閾値・公開許諾・最終受入は人間が決定する。LIT-AE既存Release、ES原本、非公開原資料を上書きしない。

関連：LIT_Master_Catalog/MANAGEMENT_POLICY.md、LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md、STAGE_REGISTER.csv（13工程）。

現状態：運用決定を記録したのみ。実Agent実行はまだ開始していない。
