# LIT Knowledge Core T5 — Provenance接続実証

2026-12-27｜T4のPR01実行時来歴の非破壊接続｜**18/18独立テストPASS／正式KC・科学的判断HOLD**

実データ診断PR-01（森林生産潜在性）、実面積45,600m²、登録係数0.1059322033898305円/m²/年、実行結果4,830.5084745762708円/年を用いたT4診断レシートを、新規検証専用SQLiteへ取込み。原本DB/A03/A05/Viewerを変更せず、原本のSHA、Variable/Formula、既存Value/Rule ID参照、Run/Result/Dependency、科学的判断を分離して記録した。

| エビデンス | 記録数 | 状態 |
|---|---:|---|
| 原本スナップショット | 2 | SHA読取確認 |
| Variable / Formula | 7 / 2 | PR01診断とG2-04中間NDVI候補を分離 |
| Formula IO | 7 | 入力・中間・出力区分 |
| 係数Value/Rule参照 | 1組 | 出典DB内IDに基づく |
| Evaluation Run / Result | 各1 | T4の実際の診断Run IDを参照 |
| Lineage Evidence / Dependency | 3 / 5 | Value、Rule、Formula、Run、実入力 |
| Scientific Decision | 1 | 用途承認、係数科学精度HOLD |

**18/18 PASS**：整合性・外部キー・一意性、実行レシート、出典SHA、NDVI中間モデルの誤接続防止、結果改ざん/偽科学承認/偽実行者認証/依存消失/孤児Run拒否。

重要：実行者認証は `NOT_ATTESTED`、新規Resultは `REPLAY_VERIFIED_DIAGNOSTIC`。`ROW_VERIFIED` や科学的 `ADOPTED` への自動昇格なし。G2-04の `NDVI=f(PC2,PC5,PC10)` はNDVI出力の中間研究モデルとして式構造のみ候補登録、炭素フローEN02の正式計算式へ接続しない。

形式：Private ZIPは作成コード・独立SQLite・検証ログ・図版入りHTML/PDF・SHAを収録。GitHubには非公開Value/Rule IDの実値やPrivateレジストリを保存しない。**この検査は正式KC実装・外部認証・独立科学的精度を保証しない**。研究責任者ゲートで停止。
