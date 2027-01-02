# LIT Phase5 G10｜独立Local GeoFM・実データ学習のCodex実行指示書
**2027-01-02／研究責任者包括実験許可 P5-G10-DIRECTOR-RESEARCH-GO-20270102 適用**

## 0. 実行許可と禁止事項
研究責任者が、収集済み研究素材の内部研究利用、独立Local GeoFMへの学習投入、閉域研究実験を包括許可した。**各段階で形式的な承認を繰り返し求めず**、安全かつ自律的に実装・実学習・検証・来歴保存を進める。旧G9Bの「学習承認0だからすべてHOLD」は歴史記録として保持し、内部実験の停止理由にしない。

ただし第三者の契約・著作権、個人情報・原文・座標・モデル重みの外部公開にはこの包括許可で無制限の権利を得たわけではない。使用不可が明確な第三者資料は当該入力のみ除外し、他は実行を続ける。原本・既存C11/C12・Phase3/4の凍結データと旧Runは読み取り専用。H27の土地利用ラベル、AE/Global GeoFMの重み/埋め込み/分類・KC ontology・AEフィルタ抽出表・2020人口は**一切の学習入力/教師・損失に使わない**。独立した64D Transformerをゼロから学習。地域文字資料は原権利・再同定リスクを尊重して閉域処理し、外部API/LLMへ原文を送信しない。

## 1. 固定参照と重複回避
最初に `LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を一度だけ回読。次を必ず読んで実体照合する。
- 包括実験許可：`LIT_Phase5_Local_GeoFM/G10_DIRECTOR_RESEARCH_EXPERIMENT_BLANKET_AUTHORIZATION_20270102.md`
- C11/C12検証済み入力：`P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md`、当時の分光・地形・LST・建物/筆地・文字資料の原記録
- G7 Run `G7_20270101_233230_51608616`：G7入力契約、元資料のMac restricted assets、プログラム・4-fold/32-cell purge・ソースmask SHA、G7重複建物13,313組（同一建物確定ではない）
- G8 Run `G8_20270102_080401_1dc1725e`：Xbyak問題は制限Codex実行環境で発生。Mac通常ターミナルMPSは動作。
- G9 Mac：`G9_SYNTHETIC_MPS_TRANSFORMER_SMOKE` arm64 torch 2.16.0 64D、3合成更新PASS／0.815606秒。G9B比較契約（G9B 33/33 QA）のfold/parity/二種評価を引継ぐ。
G4/G5の24 SHA・92bands/12 vectors/schema、C11/C12元データの既存検証を繰り返さない。元資料全件探索・再変換も不要。**必要な依存変更時だけ最小検査**。

## 2. G10-A｜実学習工程の閉域ランタイム確定
- 実際のMac通常ユーザーターミナルの `~/miniforge3/envs/lit_p5_mps/bin/python` を唯一のMPS学習用Pythonとして指定する。Codexの制限付き子プロセスから `torch` をimportすると `hw.optional.floatingpoint` EPERM/Xbyak 11に至る場合があるため、**Codexサンドボックス内の失敗をMac全体の故障とみなさない**。
- Codexはコード・入力契約・実験計画・QA・保存を担当し、通常ターミナルで動く**単一の非対話実行スクリプト** `run_g10_native.sh` とその呼出し先Pythonを準備。通常ターミナルの実行結果がない限り`REAL_TRAINING_NOT_RUN`。不正なサンドボックス脱出、権限操作、独断の環境再インストールはしない。
- ユーザーが通常ターミナルでAgentのプロセスを起動している場合は、そのAgentから許可されたランナーを適切に起動できるか確認し、実際のstdout・Run manifest・ログで証明する。できなければ通常ターミナル用run scriptだけ保存し実行待ち状態を明記。

## 3. G10-1｜自然系実データの初回研究学習
- G7 restricted入力資産を**読み取り専用**で使用。Natural 23バンド（Physical13＋S2観測10、PC1–3を学習から除外）。S2 2017 L1Cは元10m×4／20m×6、DEM実測年不明・2015基準年とのずれをソースメタデータに保持。C11で確認済みのバンド・品質・mask定義を再利用し、新版名の対応に争いがある場合は原C11名順だけを限定的に確認（必要なら該当バンドのみ差分検証）。
- native20m S2の依存元や地形TPI等の近傍支持がtrain/test境界を跨がないよう、実際の**モデルreceptive field、入力フィルタ窓、native観測単位**に合わせてG7 4fold/purge32を検証。32セルが足りなければ拡大し、新split fingerpint記録。train-only標準化、予測ターゲット情報の禁止、漏洩否定試験を実行。
- まず**小規模の自然系Transformer 64D実学習**（例:1fold、1seed、上限160更新）を実行し、少なくとも実データのloss曲線、valid_mask、空間ブロックholdout結果、非学習ベースライン、実行時間、最大メモリを回収。T0既報17モデルを再実行しない。Baseline改善ゼロでも負の結果を正確に残す。
- LST100m夏冬相対2変数は別感度入力とし、10mネイティブ観測に偽装しない。

## 4. G10-2｜複合系の段階的導入
- H27建物＋藤沢PLATEAUを一つの建物地物群とする。両者を並列独立teacher/同じ地物の二重入力にしない。G7の13,313重複組は多対多の暫定対応であり、同一実体確定と扱わない。H272015を初回形状基準案、PLATEAUは部分収録・2025製品版・LOD0 roof edgeとして**比較感度案**（当該収録域と一致する条件で実施）。
- PLATEAU元CityGML由来属性候補 height_m / floors_ag / usage は存在。高さ17,007/17,142、階数12,472、用途17,142。建物群の形状単独→属性追加の**意味ある差分**を検討。既存H27土地利用分類を教師/入力と混ぜない。農地筆6138件は形状のみ、2020調製/2021公表で2015時点現況と主張しない。Morphology24は元地物の派生なので無条件に追加しない。
- 10m出力アンカーに対して建物・筆地の固有面支持、面積重み、位置関係、欠損、neighbor contextを保持する。入力トークンは点/面/画像に恣意的な画素真値を付与しない。
- G10-1と同じ学習・評価方法に揃えた小規模追加実験を走らせ、科学的に重要な差がなければ高度化を停止して分析する。

## 5. G10-3｜歴史・地域テキストを閉域で導入
- P5-01で採用済み資料（TXT 1,748点、XLS 1,661点、地域語49・16系列、Y06 2015 2件12主張）から、時間/空間支持の原記録に忠実なサブセットを選び、private Mac内に限定して入出力を保持。TXT/XLS 87件差を自動補完しない。2006-06-30は割当日、観測日とは限らない。Y06の経路/地域支持を単独10mセル教師に変換しない。
- シンプルな研究専用テキストのエンコーディング方法を比較し、Tokenizer/embedding出典、語彙・言語モデル由来の先入知識、秘匿性を明示。外部APIは禁止。独立Local GeoFMの「Knowledge Coreを予め与えない」設計に従う。ソースに問題があれば当該記録だけHOLDし、実験を止めず別サブセットで継続。
- Text領域がfoldを跨ぐ場合は文書単位除外/グルーピングし、可視・盲検の利用可能情報を同一条件へ。文書・地点・地物の内容を公開ZIPに含めない。

## 6. G10-4｜逐次 vs 同時の実データ比較
- 比較アーム：STAGED（自然→自然＋複合→自然＋複合＋文字）と SIMULTANEOUS（同じ許可済み情報を初回から同時）。両者のseed、初期重み、fold、eligible source、target mask、train-only normalization、sample order、optimizer、パラメータ予算・総更新数を一致させる。10mセルという出力位置と、tokenに反映される物理的支持は別。
- 4 fold比較は小規模pilotの成立を確認後に行う。1foldで記録すべきQA・科学的な有効性が不明なら無闇に12fold・多seedへ進まない。
- 評価は「保留地域内に他の画素が見えている課題（visible-neighbor baseline）」と「完全盲検地域（train-fold mean baseline等）」を分ける。前回T0の負の結果を継承する。MSE/MAEだけでなく64D埋め込みが地域内部の多様性・境界・異種情報の関係を表現するか空間的に独立した追加の診断を行う。学習が無学習基準に負けた場合も**科学的な負の結果**として完了判定をする。
- 学習用の入力が存在しない段階を欠損にすり替えず、アーム間で入力可用性が違う場合はその差を計測して表示する。
- 実行中に環境が壊れたら既存pythonを上書きせず正常なCPU fallbackで研究上妥当な小規模対照だけ実施。時間/VRAMをログ。実際のoptimizer更新回数と用いた原本SHAを記録。

## 7. 自動継続・停止ルール
- 開始から4工程を**途中の形式的な人間承認なしで連続**する。ただし科学上の重大な入力不整合・リーク・機密原文の外部転送・原資料改変・既存環境修正を必要とする処理は該当部分をHOLD。引き続き安全に進める工程は進む。
- 差分修正前にコード・設定・環境・G4-G9資産台帳を確認。runは独立した `G10_<timestamp>_<id>` に保存。既存のG7/G8/G9出力を上書きしない。実データのraw/学習モデル・私的テキストは閉域Mac（許可済みread/writeパス）のrestrictedに保存、GitHubには公開可能な集計・図・コード・台帳のみ。
- 通常Mac CLIにG10 real runを起動できなければ、Agentが作成した`run_g10_native.sh`と検証済みコードを残して**WAITING_FOR_NATIVE_TERMINAL_EXECUTION**と報告。これは研究責任者の新しい学習承認待ちではなく、ランタイム起動手段の制約。
- 公開リポジトリやDriveで原本・個人情報・未許諾データを再配布しない。署名・必要な出典表記と公開条件を記録。

## 8. 必須成果と検収
- 実験設定（source IDs/manifest SHA、コード Git commit、フォールド、seed、learning schedule、encoder仕様）、実行run/CPU/MPSログ、各タスク秒数、loss/metric、検査CSV/JSON、実学習optimizer update count、モデル重みとinput source SHA、各GateのPASS/HOLD/NOT_RUN。
- 図版・図表入り自己完結HTML、PDF、Markdown、原図、ライセンス/来歴レジストリ、SHA256SUMS、公開可能成果ZIPを生成し、Mac固定Run/ GitHub `LIT_Phase5_Local_GeoFM/G10_<RunID>/` / 権限に適したDrive / Master Catalog ASSET/LOCATION/AUDITへ保存。回読、DriveのSHA可能時の照合、HTMLとPDFの最低限の表示検証を行う。
- 研究責任者向け最終報告：工程ごとの実行実績、使用した入力群、性能比較、実時間、保存先、明示的な研究上の限界・次に必要な判断。**実行していないことはPASSと書かない**。
- 指示書GitHub保存はAgent起動ではない。実際のCodex Macプロセスを研究責任者が起動し、端末実行結果が得られて初めてRUN_STARTEDを宣言する。
