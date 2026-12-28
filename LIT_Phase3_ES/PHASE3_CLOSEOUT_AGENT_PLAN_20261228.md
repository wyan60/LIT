# LIT Phase3 最小統合版 — Agent連続実行・完了判定 v1.0
2026-12-28 | status: APPROVED_AUTONOMOUS_TECHNICAL_SCOPE / EXECUTION_TRACKING | 実行許可の範囲は Master Catalog MANAGEMENT_POLICY 2026-12-28追加節に従う

## 到達目標
現行の計算・知識・表示成果を再開発せず、評価システムとして再現可能・説明可能な**最小統合版**を受け入れる。Phase3完了と将来の科学研究を切り分け、未承認値は未承認のまま保全する。細部の「次へ」確認を行わない。

## 参照する進捗・正本
- Issue #63: D1f候補76組、Phase3系列36、D1h v0.3公開原本構造10/10 PASS。正式Cross-DB binding 0。v0.4 fail-closed synthetic PASS、実Python/SQLite本体/保存は未完。#62: 独立原単位管理U01/U02/U03設計。
- Issue #61: Viewer C0静的監査、rc7系M01〜M06、M04表示不一致、Mac GUI未検収。
- Issues #56/#57: K1 19概念11関係、K2 12指標36系列・108旧Run/Rule/Value ID HOLD、K3モデル採用HOLD。
- Issues #45/#46/#50/#51: T4〜T10の154/154検査（独立・合成含む）、Phase3原単位DB二版実体差、Phase2 Mac原本未接続、shadow本番NO-GO。
- 研究成果K3-05はNDVI–PCA/地形の**解釈証拠**。炭素最終原単位へ自動導入しない。
- Master Catalog README/MANAGEMENT_POLICYと該当ASSET/LOCATION/Script/Runだけを選択回読。

## Agentが確認待ちなく連続して進める実行束

### Bundle A — D1証拠とソフトウェア安全性（最優先）
1. **REUSE** D1f 76組の公開原本、D1g 36系列のコード証拠、D1h v0.3構造10/10。繰り返し候補生成・GitHub一覧全走査は禁止。
2. D1h v0.4の監査コード/テストを既存成果から回収し、実D1f/D1gの原本バイトを同一実行環境へ配置。複合ペアキーで76/76検収・fail-closed・期待差分ゼロ・SHA/Runログを出力。既存のD1h-v0.4を使い、微小な新版本体の増殖を避ける。
3. Master Catalogが指すPhase2原本を保存先から直接探索し、見つからない場合はACCESS_HOLD（不存在と混同しない）。アクセス可能な静止SQLite実体のみ Design_04 read_only_schema_audit.py を使用。Phase3原本の既往G1実検証を**REUSE**。旧A05 108不明IDを発明しない。
4. 結果は`D1_CLOSEOUT_GATE.csv`へ集約。正式binding 0のままでもreference UI設計は進められる。科学審査が必要な個別関係はHOLD。
5. Reportは単一の包括版（MD・図内包HTML・PDF・元CSV・コード・SHA・ZIP）としてGitHub/Driveへ保存、再取得・Master Catalog検収後に完了。必要以上にv0.5/v0.6などの監査版を連発しない。

### Bundle B — Viewerと原単位参照の最小統合（Aと非破壊並走可）
1. Issue #61のC1受入項目を基準に、既存rc7/G3成果をREUSE。M01〜M06、GH50/Z03、M03 A/B、M05/M06、NULL/NOT_APPROVED、数字右寄せ・列幅・グラフを静的検査。
2. M04「評価群選択・結果不一致」は独立して原因を特定し、**正式版に触れず別版で**再現→最小修正→回帰試験。原単位値は不変。
3. 現行Viewer GUIの実機目視を要する部分は具体的・最小限のMacチェックリストだけ提出。旧P2 GUIを現行rc7のGUI PASSとは見なさない。
4. U01/U02/U03は正式DBと未接続のread-only snapshot/adapter試作を許す。ただし既存rc7へのmergeや原単位編集、承認画面の本番利用はSTOP。U01は36系列/既存証拠をHOLD付き表示、U02/U03は立証済み関係のみ表示。
5. 完了成果を一括保存・台帳回読。科学未認定を原因にUIの安全な技術改善を停止しない。

### Bundle C — 科学成果の保全と採否候補整理
1. G2-04/K3-05、AE-PCA/NDVI、施設農業、EN01照合等の既往結果をREUSEし、どの指標の**解釈**・適用条件・モデル候補に関係するかを一覧化。
2. 新しい回帰fit・景観分類変更・炭素原単位採用は**今回の完成必須に含めない**。証拠・制約・独立検証が必要な研究課題として別表へ。
3. 科学的採否が必要なもののみ研究責任者ゲートに集約。

### Bundle D — 保存と総合検収
1. 既存成果の正本所在と検証水準を区別。原本が前工程でSHA/CRC検証済みならその記録を参照し、依存が変わらなければ無意味な再計算はしない。
2. **新規成果のみ** GitHubの公開可能版とDrive GeoAI Platformの正確に確認した保存先に保存、読み戻し実バイトSHA/CRCを検証しCatalog更新。
3. `PHASE3_CLOSEOUT_MATRIX.csv`を作る。各必須項目に evidence URL, source version, test status, science status, archive status, blocker, decision owner を明記。技術PASS≠科学ADOPTED。
4. 完成報告は**最小統合版PASS／限定版PASS／NO-GO**の一つにまとめ、重要判断のみ提出。途中の小さな承認要求は行わない。

## Phase3最小統合版の受入（研究責任者に上げる前にAgentが試験）
- 12指標36系列のキー・年次/分母/空間適用条件・ストック/フロー・NULL/未承認が保たれる。
- Viewer M01〜M06が技術/GUI条件で動作し、M04表示整合が確認される。未GUIは未GUIと表示。
- 係数・来歴・Knowledge候補が**根拠水準をラベル付き**で参照でき、旧A05の未立証IDを後付けしない。
- 旧原本・既存正式Viewerの不変、版/系譜/SHA/Runを検証する。
- 図版技術報告、検証コード・ログ、正式保存、登録と再読までが完了している。

## 将来研究・Phase3最小完成の阻害条件にしない
- 景観別関数型原単位の新規科学モデル推定と独立精度確認。
- GeoFM地形解釈の高度化、全指標横断的な科学係数正式採用。
- Nexus/PPPの導入。shadow本番、実組織署名・認証など本番運用高リスク移行。
- 未観測の過去Runの歴史的再認証（不明を保持できれば表示・監査上の要件を満たす）。

## 停止条件（重大判断のみ）
研究目的/方法の大幅変更、科学的採否、正式DB/Viewerへの変更・release、本番公開、権限・秘匿変更、消去上書き、未承認係数の正式使用は研究責任者の明示承認を要する。

## 運用上の正直な記録
Issue/Runbook作成だけでAgentが自律起動したとは記載しない。実作業は各実行セッションのログに実体・ハッシュ・開始終了・保存回読を残す。GitHubやDriveにアクセスできない部分はACCESS_HOLDであり、虚偽のPASSを付けない。実行可能な次の束には人間の確認を待たず進む。