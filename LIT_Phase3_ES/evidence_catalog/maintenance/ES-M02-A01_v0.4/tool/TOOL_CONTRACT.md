# LIT-TOOL-ES-M02-001 v0.4.0

v0.3.0のTool契約・Agent回収手順を継承する。取得支援・既存モザイク・候補線・OCR・公式変換・10m代理診断の同一fingerprintは再実行不要。ゲートはv0.3.0 asset_gate.pyを再利用（コード修正なし）。今回の6診断runは入力/設定/コード/出力/ログ/検証をSHA256照合し REUSE と判定。未承認を承認済みと扱わない。

- [前版Tool契約](../../ES-M02-A01_v0.3/tool/TOOL_CONTRACT.md)
- [前版Agent回収規約](../../ES-M02-A01_v0.3/tool/AGENT_HANDOFF.md)
- [工程マップ](WORKFLOW_STAGE_MAP.json)
- [今回のGate検証](handoff_validation.json)
- [進捗](../PROGRESS.md)
- [図版報告](../TECHNICAL_REPORT_JA.html)

Method: new T05a official boundary/visual overlays, T05b bounded FFT/local train-holdout and fixed translation transfer, T04a stratified image review. Versioned config parameters are diagnostic, not accepted thresholds. Full general-purpose CLI orchestration and Mac capture acceptance not complete. All private data must remain owner-only.
