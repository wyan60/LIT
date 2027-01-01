# LIT Phase5 G8 — Agent実行指示書（Mac MPS復旧・実データ学習採用判断）
**2027-01-02 / runbook v1.0 / G7後継の1回限りの委任**

## 0. 目的と許可範囲
研究責任者はこの工程について、Codex Agentに**途中の形式的な確認なし**で安全かつ非破壊的な技術調査・必要最小限の修正・技術検証・証拠保存まで連続実行することを指示する。ただしこの指示は **実データの科学的な正式採用、未確認の利用権許諾、非公開原本・モデルの公開、Phase3/4凍結資産の改変、既存環境の大規模再インストール／破壊的更新を許可しない**。それらが必要な箇所は HOLD を明示し、安全に実施可能な別工程は継続する。

研究の主目的は、C11/C12・Phase1〜4の検証済み資産を再利用し、AlphaEarth等に依存しないLocal GeoFM 64D Transformerの**実マルチモーダル学習を将来正当に行える状態を作ること**。単に環境の再導入や学習更新回数を増やすことが目的ではない。

## 1. 最初の参照
1. GitHub `wyan60/LIT/LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` をこの工程の入口で一度だけ読む。関連台帳の対象行のみ参照する。
2. G7正式成果の正本 `LIT_Phase5_Local_GeoFM/G7_20270101_233230_51608616/` を参照する。特に `G7_REPORT_JA.md`、`G7_GATE_A_B_C_D.json`、`G7_NATURAL_INPUT_CONTRACT.json`、`G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json`、`G7_FIXTURE_QA.json`、`G7_RUN_MANIFEST.json`、保存済みスクリプト・実行ログ・SHA一覧。G7 Run IDは `G7_20270101_233230_51608616`、Git commit `fe5d71afab4407130d822cc3dc0fab3fb1d49f55`。
3. C11/C12既存検証再利用台帳 `LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md`、Phase5 G7夜間指示書も参照。**G4/G5の24ファイルSHA、6ラスタ92バンド、12ベクトル・スキーマ検収を繰り返さない。**

## 2. G8-A｜PyTorch / Apple MPS障害の原因切り分け（優先）
G7で `~/miniforge3/envs/lit_p5_mps` においてPyTorch読み込み時 `Xbyak error 11` が発生し、既設Anaconda環境の `torch 2.2.2` CPUにフォールバックしたという実測記録がある。**エラー原因はまだ確定していない。** 「MPSの問題」「macOSの問題」「CPU命令の問題」と推測で断定しない。

- 最初に動作環境と過去G7クラッシュログを取得。CPU種別、arm64/x86_64、Mac OS、shell・Conda環境、Python/torch位置とバージョン、`conda list`該当パッケージ、`DYLD_*`/`PYTHONPATH`/`OMP_*` 等の干渉要因を**機密値を出さずに**比較。System logやCLIクラッシュログにある Xbyak/error11 のスタック情報を検証。
- 短い独立子プロセスで（子プロセスクラッシュでも親Agentを落とさない）、`python -c "import torch"`、`torch.backends.mps.is_available()`、小テンソルの CPU/MPS 演算およびforward/backwardの実測を環境別に記録。固まる場合は明示的にタイムアウトさせる。バージョン読込でクラッシュするなら**import前**にパッケージメタデータからバージョンを参照し、クラッシュを重ねない。
- `lit_p5_mps` の現状、`lit`、Anaconda CPU fallback の差を調べる。環境の共有ライブラリ競合、アーキテクチャ不整合、前回の更新時点など根拠が取れるところだけ記録する。
- 原環境の `conda install --update-all`、`pip uninstall`、`rm -rf`、システム変更、既設 torch 上書き、不要なパッケージ再導入は禁止。
- 軽微な**プロセス限定の環境変数設定**やPATH切替で安全に回復できるなら、原因の対照比較と再現スクリプトを保存。そうでなければ元環境を残したまま**別名のテスト用隔離環境**を新規構築する方法を検討し、既存の安全なパッケージキャッシュだけで再現可能なら非破壊で実施してよい。ネットワーク依存・大きな再インストール・元環境変更はHOLD。
- MPSが回復してもそれは`MPS_RUNTIME_SMOKE_PASS`であって科学的なLocal GeoFM成功ではない。回復しない場合は`MPS_RUNTIME_HOLD_CPU_FALLBACK_AVAILABLE`と理由・次の最小修復方法を報告。

## 3. G8-B｜既存入力と既存文書に基づく科学的採用境界
C11/C12・G7の既存結果を再利用し、科学的判断の**追加調査を最小限に限定**する。再取得や広域再監査はしない。以下をそれぞれ `PROVENANCE_CONFIRMED` / `RIGHTS_CONFIRMED_FOR_LOCAL_TRAINING` / `SCIENTIFIC_ADMISSION_APPROVED` に分けた表にする。根拠不在は`UNKNOWN`または`HOLD`。
- Natural: Physical13 13バンド（実体・マスクはG4〜G7で確認済み、G7で名称b1〜b13の意味が再照合待ち）; Sentinel-2 2017観測10バンド（PC1–3除外、4バンド元10m・6バンド元20m、CloudScore+と季節合成の既知制約）; LST夏冬相対2バンド（2016–17年・観測は100m）。
- Composite: **建物はH27＋藤沢PLATEAUを一つの地物群**として扱い、既存C11/C12の共通調査系譜・部分収録・LOD0 RoofEdgeと2015/2025製品年差を継承。G7の重なり13,313組は暫定であり地物同定済み13,313棟ではない。実属性としてPLATEAU `height_m`17,007、階数12,472、用途17,142件の先行実体統計あり。農地筆6,138件は**形状のみ**・2021公表／2020調製を元時間メタデータに保持。Morphology24を独立の新観測として重複注入しない。
- Text: TXT1748とXLS1661の差は既存記録どおり。2006-06-30は付与日で観測日ではない。Y06文章は経路・地域支持を保持し10mセル真値とみなさない。プライバシー・原著作権・言語エンコーダ選択の承認別。
- No training input/weight/teacher from AE/Global GeoFM, H27土地利用区分ラベル, KC/Regional Ontology, 2020人口, AE抽出標本。
- 明示的に許可されていない資料について、過去の「Source corpus accepted」「Mac technical QA PASS」を自動的に「新しい学習目的での利用権利＋科学的採用PASS」に格上げしない。
- **利用条件の追加検索は、未確認項目だけ**をGitHub既存資料、提供済み原資料、権威ある原著作物の規約に当たり、出典ID・URL・確認範囲を記録。自動で法的許諾を断言しない。

## 4. G8-C｜実験準備・合成テスト（無人で継続可能）
- G7の実体を直接参照し、自然・建物・農地筆・文字のinput contracts / provenance / original native support、折分割とpurgeのfingerprintを使う。新しいブランチ・出力は独立runの下に作り、G7元原本を上書きしない。
- 64D Transformer自然→複合→文字の段階的投入 vs 同時投入で、**同一fold・seed・データ・実行更新数**となるコード契約を整備する。学習入力・教師・評価に関するリーク検証を追加：マスク、訓練時正規化、地域越境support、オブジェクト多対多重複、文章の空間支持。
- G7合成試験は段階・同時とも無学習ベースラインに負けた**負の結果**。同じ合成モデルを大きな計算量で繰り返すだけの実験は禁止。環境復旧後の最小限のsmoke/backwardと否定試験で十分。
- 研究責任者の明示した新規ソース利用・科学的学習採用がそろわない場合、**実データによる新たなoptimizer stepは0**、`GATE_D_HOLD`を維持する。採用済みT0だけの再学習も合理的な新規研究目的がなければ繰り返さない。MPS復旧を実学習実行の許可と解釈しない。
- 未承認のML重み、非公開元データ、地物対応表の生レコード、学生情報・地理座標はGitHub/公開Driveへ上げない。

## 5. G8-D｜保存・検収・再開手順
- `RUN_ID`、Mac run provenance（エラー/exit code）、すべての実行コマンド、`Python/PyTorch/arm64/MPS`の診断ログ、環境間比較CSV、実行されたテスト・未実行テスト、`SOURCE_ADMISSION_MATRIX.csv`、未解決事項とその**必要な研究責任者判断**を保存。
- Source-safe `G8_REPORT_JA.md`＋図版埋込自己完結`G8_REPORT_JA.html`＋PDF、原図PNG/SVG・SHA256SUMS・ZIP、実行コード、QA、実時間を残す。**HTML図版や測定図は実際に取得した測定値から生成し、模式図ならMODELEDと記載**。報告に機密原本や座標を含めない。
- 固定版既存ソースを上書きしない。成果はMacの**実際に書込み可能な隔離領域**へ保存し、GitHub `LIT_Phase5_Local_GeoFM/G8_<run_id>/` とMaster CatalogのASSET/LOCATION/AUDITへ公開可能な記録を登録。Driveは権限確認済みの研究用保存先へ、原本利用権の制約に応じて保存。GitHub/Driveの読み戻しとSHA結果を確認し、得られなければ`REMOTE_SHA_HOLD`と記録。
- 途中で人間に「次へ」と尋ねず、独立してできる作業を継続。許諾・科学的採用・機密公開・既存環境の破壊的修復が必要ならその部分のみ停止。**実行と非実行、環境復旧と実学習、科学的結果とコードQAを区別。**
- 終了時の報告は「G8-A実行環境診断/復旧」「G8-B入力権利と科学採用」「G8-Cコード・技術試験」「G8-D保存・再開」の工程別PASS/HOLD、根拠となる数値、実際のMac/Drive/GitHub所在、次回の最小操作を簡潔に記載する。

## 6. Agent実行の境界
**このGitHub指示書はAgentを起動しない。** 実際のMac上のCodexにこのURLを読み込ませ、`G8_RUN_MANIFEST.json`に開始・終了・コマンドを残す。外部Agentが使えずにこの指示書しか存在しない場合は`AGENT_NOT_STARTED`と正しく記録する。
