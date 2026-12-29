# C9 G1 正式SQLite実原本 — 公開証拠回読・受入（2026-12-29）

Mac実行 Run `C9_G1_20261229T035934_543328Z` のPUBLIC専用証拠ZIPを受領し、6メンバーCRC・実行ログと2 JSONレシートの整合を独立照合。Mac実行結果としてPhase2/3それぞれ登録SHAとbefore/after SHAが一致、`quick_check=ok`、FKエラー0、WAL/SHM前後無し、read-only PASS。Phase3 17表、Phase2 6表。Phase3 Registryの45 ValueすべてでValue–Rule、Value–Rule–Observation–Source実結合45/45。C9 snapshot 715 nodes/999 edges/45 values、実ノード・Rule・Edgeサンプル3/3一致。connect_exit=verify_exit=0、source_sqlite_mutated=false。

**判定：G1実原本物理およびRegistry内部の正確な連結 PASS。** GUI表示で実レコードが描画されるかは別ゲート HOLD。A05当時の個別Value/Rule/Run・Phase2↔Phase3意味的JOIN・係数科学採用もHOLD。原本バイトはMacに留まり、公開ZIPのレシートで検証した結果であることを明記。Mac原本をここで直接読んだとは主張しない。

- [Evidence ZIP (restricted Drive)](https://drive.google.com/file/d/1cp0kAxf2reG86gTV5yCSY6N-f7w2krQr/view), 3,046 bytes, SHA256 `067558ee3475135e16ab9996531707454b7a1946afa4930b22c551d457b58d80`
- [Independent acceptance MD (restricted Drive)](https://drive.google.com/file/d/1-xEkzNPxje1nAIFW5QJa-RNoEHqUOy2C/view), SHA256 `1de8fa6ae43ff76f3e40d90fa7f392773116f432634f869466a3189e4af1d24e`
- Evidence ZIP contains neither original DB nor PRIVATE_G1_SAMPLE_IDS.json. No permissions changed.

Drive SHA metadata readback verified. RC8/Frozen Development baseline immutable.