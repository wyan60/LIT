# P4-G2 Live Source Evidence Adapter v0.3 — 実行記録
2026-12-31 / Non-destructive candidate

## 実装
前工程 v0.2 の許可済み公式HTML4件を入力に、手動起動する取得アダプター `live_source_agent.py` を実装。URLホスト許可リスト、HTTPS、タイムアウト12秒、1.5MB上限、HTML形式、取得後のリダイレクト先ホスト検査、取得HTMLバイトSHAと正規化テキストSHA、前回とのCHANGED/UNCHANGED/BASELINE比較、失敗時の個別ACCESS_HOLDを実装。既存Assertion値の文字列出現判定は再審査フラグであり、内容・時間・空間的適用の科学的承認ではない。科学採用は一切行わない。

## 実行事実
- モック通信による7ユニットテストPASS：許可リスト、PDF拒否、サイズ上限、外部リダイレクト拒否、変更検出、部分失敗継続、自動採用禁止。
- **実環境の外部HTTPS取得を4URLに対して試行、4件ACCESS_HOLD、原本HTML取得0件**。偽の原文SHAや取得済み記録なし。先行セッションWeb閲覧で照合済み公式情報はv0.2親台帳にあるが、今回のPython取得に成功したと扱わない。
- PDF技術報告をレンダリングし日本語表示を確認。HTML報告は独立表示可能でSVGを直接内包、元SVGも同梱。
- 元のPhase3 RC8、正式Knowledge Core/原単位DB、216件の科学的HOLDは変更しない。独立常駐AgentやLLMによる自動意味推論も未実装。

## 実体・正式保存
`LIT-P4-G2_Live_Source_Agent_v0.3_20261231_PRIVATE.zip`, 16,885 bytes, SHA256 `9c46050a1fbaad0512a22d77628930feb8e7d0dc887a83dd6eaa5a38f6c90855`.
Google Drive `GeoAI Platform/LIT_Phase4_Knowledge_Boundary/`, id `1xNQK30wSdEWMab9AnJWVrYTttK4DrxKf`. 原ZIP→Drive保存→再実体取得→SHA256実バイト比較PASS。ZIP CRC・内部SHA全件PASS。実行コード、親CSV、テスト、取得失敗ログ、自己完結HTML、SVG原図、PDF・Markdownを封入。

## 次の停止点
実原文HTMLの取得できるMac環境で同コードを実行した時点で、新しい原本バイトSHAと引用位置・変化差分を検証する。HTTPS取得失敗は個別HOLDとして並行研究は続ける。サイト改版を新たな科学的知識と自動同一視せず、研究者が採用を判断する。科学的採用、正本改変、公開は別ゲート。

[親工程 Issue #73](https://github.com/wyan60/LIT/issues/73)
