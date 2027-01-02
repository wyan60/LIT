# LIT Phase5 G26→G27 一括実装・検収・保存 Agent Runbook v1.0
2027-01-02 | EXECUTION_HANDOFF_READY / AGENT_NOT_LAUNCHED

## 権限と到達条件
研究責任者はG26とG27の一括連続実行を承認。**G26の最終保存後、承認待ちなくG27へ進む**。単なる設計報告や新規Runbook登録で終了しない。G26はLocal GeoFMとKnowledge Coreの事後接続を機械検証可能な研究用スナップショットに実装する。G27は既存Spatial Intelligence Workbenchと矛盾しないread-only統合研究Viewer/パッケージを別版に構築して技術凍結する。

Source-of-truth: `wyan60/LIT/LIT_Master_Catalog/{README.md,MANAGEMENT_POLICY.md}` を着手時に一度読み、ASSET/LOCATION/必要専門台帳のみ選択回読。Issue #86 と `G26_G27_BEFORE_G25_LIT_INTEGRATION_DECISION_20270102.md`、G23/G24の実測原資料・上流G12/G17/G18/G19の検収済み記録、Knowledge Core・Regional Ontology・LIT-AE/ES/LIの既存接続仕様を参照。古い全体監査や再学習は繰り返さない。

## 科学的・技術的境界
- G23は10mの**5局所窓・352中心**を固定k=3で分割したPROVISIONALな無教師結果。各窓の区分番号は独立の局所ラベル。独立景観境界0適格、accuracy NOT_TESTED、正式意味論/モデル採用HOLD。全域地図として表示しない。
- Local GeoFMは独立した表現学習モジュール。既存LIT-AE/ES、Global GeoFM、Knowledge Core、Regional Ontologyは事後照合のみ。教師、重み、クラスタ数選択、モデル再調整、知識を利用した結果最適化は禁止。
- 既存2015建物／2017分光／2021農地筆などの時点は別々に保持。古い谷戸調査の文脈は観測・計画・解釈を分ける。
- 既存Phase1〜4/G5凍結版、SQLite、既存Viewer、モデルcheckpoint、G23ラベル、元台帳を変更しない。**追加成果は必ず別版**でread-only。
- 公開可能な集計・コード・図・参照IDのみGitHubに置く。個人情報、元調査全文、私的座標、個別64D、checkpoint、秘密のデータはMacのrestrictedおよび正当な権限がある保管先から動かさない。

## G26：事後Knowledge Adapter
1. `G23` PRIVATE局所ラベル・支持と公開レポート（5窓352中心、未承認）を既存のRun ID/SHAと紐付け。Mac閉域にある実体を読む必要がある場合は既存登録所在を辿り、単にGitHubにないことで「原本不存在」と結論しない。原ファイルを改変せず新しい研究用派生を作る。
2. Knowledge Core・Regional Ontology・既存LIT-LIの概念/関係/根拠に対して、**後から**候補の関連エッジを構築。最低限の機械可読フィールド: `local_cluster_id`, `source_run_id`, `location_support_type`, `time_support`, `source_asset_id`, `knowledge_assertion_id`, `relation_kind`, `evidence_independence`, `relation_basis`, `validation_state`, `limitations`, `lineage_uri`。実在しないIDやJOINを作らない。
3. 関係の種別を `SHARED_INPUT_CONTEXT` / `POSTHOC_INTERPRETATION_CANDIDATE` / `INDEPENDENT_EVIDENCE` / `TEMPORAL_MISMATCH` / `EVIDENCE_INSUFFICIENT` / `CONTRADICTED` 等に分ける。独立性が確証されないものを独立の検証データと扱わない。入力とKCが同じG7/C11由来なら共有依存と明示。
4. データ・知識・区分の対応を見られる表・関係図を作る。対応できる範囲だけで構成し、不明・未対応をゼロ値や誤った自動解釈に置換しない。
5. 検収: 参照元ID/epoch/geometry support/権限・不明値のintegrity、無理なAE15/ES16クラス名への対応禁止、raw学習経路への逆流禁止、全窓352中心数と3区分の定義保持、見つからない主張のNULL保持。負例試験を含む。
6. 図版入り詳細技術報告（原図+自己完結HTML+PDF+MD）、Adapterスキーマ・コード/CSV/JSON、限定的な実行デモ、入力→出力→説明系譜、SHA256/ZIPを生成。Mac restrictedの座標・点別埋め込みは外部公開しない。
7. GitHub＋既存所有者限定Driveへ新規正式保存、Master Catalog ASSET/LOCATION/AUDIT追補、保存先から再取得しSHA/ZIP CRC照合。独立した科学・技術・アーカイブ・ブラウザ検収を記録。**そのままG27へ進む**。

## G27：LIT Local GeoFM Research Integration / Technical Freeze
1. 既存統合WorkBench、AE/ES/LI、Knowledge Graph/Knowledge Agent、Data/Knowledge/Computation Coreの名称と凍結状態、Phase4 Single-port/G5の非改変境界を実物・仕様で確認。
2. Local GeoFMを追加の**独立した研究モジュール**として構成。研究用の読み取り専用Viewerまたは既存統合トップと安全にリンクできる別版サンプルを作成。表示必須:
   - 学習構造: Source → 2015基準の時点・支持/権利 → 13×36 → Transformer 64D → G23局所区分 → G26事後Knowledge関係。
   - 研究領域・5局所窓の概略（非公開座標を出さず、模式図であると注記）、窓別クラス頻度、隣接同区分76.8–92.0%および安定性ARI−0.161〜1.000。表示が局所・PROVISIONALである旨を常時明示。
   - Source/Run/SHA、時点と地理支持、独立性、未検証の参照/正式採用HOLDを参照できるUI。
   - G26の知識関連は根拠へ辿れるread-onlyの表/グラフ。任意の景観意味ラベル自動採用ボタンや原単位値改変機能は設けない。
3. 独立のViewerが動作しない場合は単なる設計図でPASSとせず、静的HTML read-only研究Viewerなど利用可能な縮退実装を作り、機械テスト・ブラウザ実機テストを分ける。既存ページへの実結合が安全にできなければ非破壊な入口設計と別版デモで完了し、正式WorkBenchへの適用はHOLDとしてよい。
4. 試験: link/asset integrity・公開/非公開境界・表示ラベル・時点・HOLD、既存AE/ES/LIリンク破損ゼロ、相互運用/出典参照、HTML画像埋込のSHA。Macブラウザ検収が必要なら**工程終端で1つの最小確認手順**だけ提示。未実施ならGUI_NOT_VERIFIEDと正確に記録。
5. 総合技術報告: 理論・設計思想、環境・データ仕様・モデル学習/入力/出力・API/Adapter・Knowledge Graph・GUI/操作、図表・結果・限界・復元/複製手順、G1–G24からの検収済み系譜、科学判断を網羅。図版埋込自己完結HTMLと閲覧PDF・編集可能MD・原図・コード・設定・SHA台帳・ZIPを成果物とする。
6. 版付き研究パッケージを検収・凍結。技術的な`FREEZE_PASS`は科学的な景観区分正式採用を意味しない。GitHub＋所有者限定Drive＋Master Catalogへ正式保存、SHA/ZIP CRC・remote readback完了で`ARCHIVE_PASS`。既存凍結版変更や本番リリースは研究責任者の別判断。
7. G27終了後はG25の他地域展開を **DEFERRED_TO_LIT_WIDE_CROSS_REGION_MISSION** と記録。独立Local GeoFMだけを別地域へ移植してLIT全体の展開検証済みと主張しない。

## 実行の連続性・停止条件
- G26→G27を一括委任し、独立に安全に実行できる作業を全て続ける。報告書完成・技術保存・台帳登録・Issue #86更新までを途中停止しない。中途「はい」「次へ」の確認を求めない。
- 学術的HOLD/NOT_TESTEDだけで全体を停止しない。特に外部独立参照なし、地域テキストの適格性未確認、全域推論なし、非公開原座標はG26/G27技術研究版の完了を妨げない。
- 停止は①科学上の実質変更や正式意味論/モデル採用、②既存正本の破壊的変更、③権利/漏洩/実体SHA等の重大不整合、④Mac固有GUI・MPS等不可避の手動操作だけ。④は固定手順1本を提示して、他の成果作成・保存は継続。
- 実行ログと実在成果物のないRunは`NOT_STARTED`。IssueやこのRunbookを作成しただけでAgent起動・完了を主張しない。
