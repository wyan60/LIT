# P5-01 / P5-02 採用素材の時間分離・入力ゲート一括準備 v0.1
Date: 2027-01-01
Run ID: P5-01-RUN-20270101-BATCHINPUT01
Status: RESEARCH_MATERIAL_ACCEPTED / INPUT_REGISTRY_STRUCTURED / TRAIN_EXECUTION_NOT_RUN

## 研究責任者の決定
2027-01-01の「素材は全部採用」と「2006と2015は区別」を正式な拘束条件として利用。既存 P5-01_DIRECTOR_MATERIAL_ADOPTION_DECISION_v1.0、P5-01_ADOPTED_MATERIAL_ROLE_REGISTER_v1.0、P5-01_DIRECTOR_TEMPORAL_SEPARATION_v1.0 と temporal role台帳を実読。素材群の包括採用は覆さないが、原本を学習に直接流し込む個別の科学的承認、プライバシー、著作物利用許諾、ラベル漏洩の審査は別とする。

## 実施した非破壊的作業
1. LIT_Master_Catalog README / MANAGEMENT_POLICY と P5 Agent Runbook / C1-C7 Selection、旧10文書/7 statement/18候補、P5-02実験プロトコル、ETIDSPACE03最新ManifestとIssue #77の前回判断を回読。
2. 採用10群を固定採用IDで読み、下記の14属性を持つ Phase5別版Source Registryを構築：material group、時点別temporal role、observation_time、assertion_valid_time、source_created_published、later_processing_time、spatial_support、epistemic_type、proposed_use、input_gate、rights_status、risk_flags、independence_rule。**2006の個票観測日UNKNOWNを2006日付に固定しない**。
3. 2009計画と2015実施、2015H27カテゴリと独立学習、2017 AE/Global GeoFMと入力教師、2020人口と2015の基準、2026/27 Knowledge Coreと2015時点の知識を異なる用途・時間層に分けた。
4. T0（文字なし）/T1（2015適格構造化記述）/T2（適格原文とエンコーダの出自を管理）/T3（embedding固定後の解釈）に加え EVAL を別行とする5分岐の入力ゲートを台帳化。64D/128Dは**計画構成のみ**で、生成・学習・実験スコアはゼロではなく未実施。衛星高解像度画像は標準学習から除外。
5. 規則12件の独立CSVを生成し、読み直したGitHub CSVに対して構造・一意性・2006観測日UNKNOWN・H27 eval-only・AE eval-only・Knowledge Core explanation-only・時点層の差を検査。PASS8/HOLD3/NOT_RUN1、構造エラー0。
6. GitHubに新規別版 CSV/MD/自己完結HTML/独立SVG/Run manifestを登録。既存Phase3/4の凍結資産・モデル・viewer・原単位・個人情報原文は改変・転載しない。

## 科学的解釈（重要）
**2006歴史資料は2015の事実ラベルではない**。2006当時の人々の地理認識や土地属性は歴史情報として採用される一方、2015年の景観・土地利用と直接比較できるかは共通空間支持・同じ指標の観測方法・偏りを先に確定する必要がある。旧TXT1,748・旧XLS1,661・除外87のET-ID照合、自由記述の原本、観測者/回答単位の不確実性は別の品質マスクとして参照する。2006のファイル保存年を実地観測日に転換しない。
**2015H27土地利用を独立カテゴリ発見の教師に流し込まない**。既存2017 AE/Global GeoFMの重み・埋め込み・分類、2017以降状態、Knowledge Coreの後年分類/意味解釈を独立Local GeoFMの教師にしない。二つの時点の資料を単純に積み重ねて「経年変化率」を算出しない。

## 検証状態
機械的レジストリ整合はPASS8件。HOLD3件は元資料の学習権限・回答分母/サンプル偏り・厳密な比較可能性。NOT_RUN1件は独立64D/128Dのモデル実学習。T0〜T3の分岐は仕様としてのみ整備。原本の該当SHAは過去工程の実測レコードを再利用し、今回は全原バイトの独立再ハッシュを行わない。元の密な地理データや個人回答を公開GitHubへ再掲載しない。Drive正式保存・Mac実機GUIは未検収。

## 継続タスク（GO不要）
- Source Registry を文書・statementレベルの本格時点索引へ段階的に具体化。各原典の作成/刊行と主張有効年、歴史データの位置・観測方式・学習適格性と権限を維持。
- 権限を変更せずにできる欠測・ET-ID選別87点・Y08 ROI外被覆をデータ品質フラグへ落とす。
- T0で使用する時期整合済み地形・NDVI等候補の実バイトと元系列を対象に、独立学習入力としての安全性を審査。H27/AEを教師流入させない。
- 研究責任者の科学的判定が要るモデル入力採用／学習実行の前だけ科学的HOLDを維持し、その間ほかの非破壊監査を続ける。
