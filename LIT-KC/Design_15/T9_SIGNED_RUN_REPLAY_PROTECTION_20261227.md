# LIT Provenance Framework T9 — 署名・リプレイ防止の隔離検証（2026-12-27）

**Ed25519試験鍵とnonce拒否の20/20検査PASS／本番実行者認証・正式KC移行・科学的採用HOLD**。

T8隔離候補のSHA `0704e0e09ca2a38f8235c78636ce1a61f64079e76bc777356ca725e90c75f2d4` を前後一致で確認。使い捨て一時鍵で診断Runの正規化JSONを署名・公開鍵検証し、SQLiteの`BEGIN IMMEDIATE`・一意制約でnonceとRun ID再使用を拒否。改ざん・別鍵・期限切れ・用途権限昇格・偽ROW_VERIFIED・鍵失効を拒否した。

今回の署名は**T4の歴史的Runへの遡及的署名ではなく**新たな検証用の隔離Runを対象とする。秘密鍵は保存も配布もしていない。**本番の信頼アンカー・鍵保護・組織認証・外部監査は未構築**。Phase2原本直接照合とPhase3の2スナップショット差分、本番DB復元、科学的採否もHOLD。

既存原単位SQLite、A05、Viewerに変更なし。図版入りHTML/PDF、コード、隔離SQLite、試験ログ、manifestはPrivate成果ZIPへ保存し研究責任者ゲートで停止。
