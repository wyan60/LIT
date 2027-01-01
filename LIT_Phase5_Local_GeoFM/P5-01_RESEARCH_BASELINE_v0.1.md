# LIT Phase5 — P5-01 独立Local GeoFM研究開始仕様 v0.1
Date: 2027-01-01
Status: DESIGN_BASELINE / DATA_AUDIT_NOT_STARTED
Repository: wyan60/LIT
Authority: Research discussion 2027-01-01; scientific model acceptance not yet granted.

## 1. 目的
対象地域に散在する2015年を基準としたマルチモーダルなデータ・情報・知識から、既存LIT-AEやGlobal GeoFMに学習入力・教師・重みを依存せず、64Dおよび128Dの独立した地域埋め込みを学習する。埋め込みを起点に土地利用・景観区分を自律的に形成し、Knowledge Coreで根拠と意味を解釈する。

## 2. 基本条件
- 基準年: 2015年。各原典の観測年・作成年・適用年・時間ずれは別項目で記録し、すべての資料が2015年観測とみなさない。
- 初期対象: 既存LITの藤沢・周辺研究領域。詳細な幾何範囲は既存台帳の確定資産IDで指定する（未照合）。
- 現有資料を優先的に再利用。新規大規模データ収集を既定としない。
- 高解像度衛星画像は基本学習から除外。将来の追加モダリティ比較は別実験・別承認。
- 既存LIT-AE分類、既存Global GeoFM埋め込み・学習済み重みを学習入力、擬似ラベル、損失関数の教師に用いない。評価時の事後比較は可能。
- Landsat/Sentinel由来等の既存科学的観測指標（NDVI等）は、生成元・時間・空間解像度・リークの有無を確認して候補入力とする。画像自体の深層特徴学習とは区別する。
- 既存のLIT Data/Knowledge Coreと資産台帳は再利用するが、既存AE/ESの推定値や事後解釈結果を無批判に教師化しない。
- Phase3 RC8 Freeze、Phase4の正式資産、既存DB/Viewerは非破壊・読取専用で扱う。

## 3. P5-01 ワークパッケージ
P5-01A: Master Catalog上の既存資産を選択的に検索し、2015年時点の候補資料を所在・版・原本SHA・時間整合性・公開条件付きでインベントリ化。
P5-01B: 候補情報を、地形・水文、植生/環境観測、土地利用の原始観測、人口/社会統計、道路/施設/都市計画、歴史資料、文章/地域知識等のモダリティに分類。投入と検証専用を区別。
P5-01C: Source Registry設計（source_id, asset_id, parent_source_id, provenance, observation_date, valid_time, geographic_coverage, spatial_unit, resolution, license, original_sha256, derived_method, leakage_risk, role, availability, verification_status）。
P5-01D: 学習単位の候補（10mセル、異種地理オブジェクト、階層的領域）を比較し、対象地理現象によって選択できるようにする。既存AE/ES格子を無条件に最終tokenとして固定しない。
P5-01E: 64D/128D埋め込みの共通実験条件、モダリティ欠測、特定ソース優勢を測る寄与分析、ablation、空間block分割、2015年の時間リーク防止、区分の安定性と事後評価を設計。
P5-01F: 研究責任者ゲートへ提出する設計報告（図版入り自己完結HTML、MD、必要ならPDF、CSV/コード/SHA/Run manifest）を作成。

## 4. ソース優勢防止
高解像度画像を除くことだけでは十分ではない。統計・地図・文献等いずれの情報源も優勢になり得る。モダリティごとの特徴量規模、欠測率、学習への寄与、単独モダリティ対照、除去実験を計測する。重要度の均等化を前提とせず、実際の結果に基づき制約を検討する。

## 5. 科学的・技術的検収
- source原本と派生の系譜、2015年との時間関係、ライセンスの追跡可能性。
- 学習・検証の空間リークおよび既存AE教師漏洩がないこと。
- 固定シード・入力manifest・コード/環境fingerprint・出力SHAの再現可能性。
- 空間・時間・意味の評価と、64D対128Dの比較。
- Knowledge Coreによる説明は後段に配置し、学習に循環的に流入させない。
- 機械試験、GUI、科学的妥当性、保存受入を独立に記録。
- 新規成果は既存版を上書きせず、GitHub/Driveの正式保存と回読照合を行う。

## 6. 実施状態と次ゲート
本書作成時点では設計着手のみ。既存入力の現物SHA検証、学習、埋め込み生成、区分形成、実機検収は NOT_STARTED。P5-01A〜Fの実査が完了するまで学習を開始しない。研究責任者判断が必要なモデル定義、教師・入力境界、科学的評価基準の重要変更はHOLD。

## 7. 参照と残課題
- LIT_Master_Catalog/README.md
- LIT_Master_Catalog/MANAGEMENT_POLICY.md
- Phase3 RC8およびPhase4受入版は別資産として保全。
- Phase4-G5私的研究版受入は2027-01-01のGitHub記録にあり、Phase1〜4全資産の包含確認は別途HOLD。
- 初期ROI厳密範囲、学習単位、入力データ別適格性、将来の高解像度画像実験は未確定。
