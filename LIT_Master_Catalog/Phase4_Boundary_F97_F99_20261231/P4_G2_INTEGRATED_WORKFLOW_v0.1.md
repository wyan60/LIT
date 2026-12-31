# P4-G2 Knowledge Boundary Agent 統合ワークフロー v0.1

2026-12-31 / 技術候補 / 科学的採用HOLD

## 実行内容
P4-G1 v0.2の実観測CSV10件・問10件・比較1件を入力として、地理的な問い→証拠選択→スコープ・単位・時点・変数の照合→暫定評価→Knowledge Proposal→次に必要な証拠の問い、を非破壊の決定規則ワークフローで実行した。条件一致候補2、HOLD8、Knowledge Proposal10、追加調査の問い10を出力した。病床230/250の差を増床量と解釈せず、連結企業数値を個別工場に配分しない。

## 実装実体
`p4g2_runner.py`、版固定の親入力CSV3点、ワークフロートレースJSON、判定CSV、Knowledge Proposal CSV、追加質問CSV、比較CSV、12件の機械検査結果、可搬再実行結果、自己完結HTML（SVG埋込）・図版原本SVG・MD・PDF・SHA256 manifest・ZIP。別の一時ディレクトリで再実行し、10問/条件一致2/HOLD8/Proposal10を再現。PDFをレンダリングし、日本語表示を目視確認。

## 独立ゲート
- 技術的な規則ベースの再実行と否定試験：PASS。
- 既存Phase3 RC8、正式Knowledge Core、原単位DB、216科学HOLD：不変更。
- 外部Web/PDFの新規取得、独立Agentプロセス、LLMによる証拠推論、研究者承認、Mac Workbench GUI統合：**未実施**。実行済みと記録しない。

## 成果保存と回読
ZIP `LIT-P4-G2_Boundary_Agent_Integrated_v0.1_20261231_PRIVATE.zip`。
SHA256 `e84e09499433ba0b7e97a1d6559d118c7341b58f9fa39a5a133896e86e8a0e38`、17980 bytes。
Drive: `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`; file ID `1dYGJOkTXHuadw66otwnEA6QcxHbXWK5J`。原ZIPとDriveから実取得したZIPのSHA256・実バイト一致PASS。ZIP CRC・ファイルmanifest PASS。

## 次の工程（P4-G2継続）
取得可能な公式HTML/CSV/APIを使う外部照会アダプターを既存の問い生成と接続し、取得した新規証拠と既存候補を逐次照合する。自動採用せず人間の審査キューに入れる。原典が取得できない場合は個別HOLDで継続する。並行して独立ラベルの妥当性検証を進める。正式科学採用は研究責任者ゲートで停止。

Parent [Issue #73](https://github.com/wyan60/LIT/issues/73)
