# P5-02 採用素材の時点別入力ゲート監査 v0.1

Run ID: P5-01-RUN-20270101-BRANCHGATE01
Date: 2027-01-01
Status: MATERIAL_BRANCH_POLICY_SCHEMA_PASS / DIRECT_TRAIN_SCIENTIFIC_HOLD

## 再開・科学的条件
Master Catalog README / MANAGEMENT_POLICY、Agent Runbook、P5-01 Selection v0.2、文書・statement・素材索引、最新T0MASK02進捗、DEM5A継続判断、Issue #77を回読。研究責任者の素材一括採用と、歴史2006年頃/2015年基準分離を継承。現行DEM5A/Physical13を維持しDEM5Bへの切替・再計算は行わない。

## 新規の差分実作業
従来の10採用素材グループに、前工程でバイトSHA・生成系譜・マスクを独立監査済みのPhysical13 DEM5Aを第11のT0物理候補として明示した。計11素材群 × T0/T1/T2/T3/EVAL の5分岐で**55行**のMaterial Branch Temporal Policy Matrixを新規作成。
T0は物理特徴量のみの候補、T1は同時点・根拠確認済み構造化事実の追加候補、T2は権利・時点を満たす地域テキストの追加候補、T3は*同じ固定表現に後付けする解釈*、EVALは教師に流用しない評価群という設計。
歴史的TXT/XLS/語彙を2015年の直接観測値に書き換えず、観測日UNKNOWN、同一記述の地域支持、source_created、assertion_validを別の属性として保持。2015年イベントの記録は有効日が2015年でも掲載ページの後年更新を区別し、当時存在した文書として無条件に学習させない。
H27土地利用、2017 AE/Global GeoFM、2020人口、2026/27 Knowledge Core、2009計画の5群をT0〜T2でBLOCK_TRAINとした。H27等は完全に放棄するのでなく、EVALまたはT3の認証された参照役割に分離。GeoFM独立性を確保するため、評価ラベルを特徴選択に戻す操作も禁じる。

## 監査結果
新規CSVのGitHub回読後、**8機械構造テストが全PASS**：55行、11群、5分岐各11行、重複キーなし、禁止5群すべてT0/T1/T2遮断、歴史資料の2015年再ラベルなし、Physical13 T0/T1/T2の科学的HOLD、3群評価専用。
14の定性的・政策的ゲートのうち10 PASS（台帳仕様）、3 HOLD（DEM測量時点と権利、旧調査の回答者分母、後年更新されたイベント記事のas-of時点）、1 NOT_RUN（独立64D/128Dモデルの実学習）。
これらは**台帳設計・文字列条件の検査**であり、原文11群の権利を外部機関へ照会したものでも、特定素材の独立学習が科学的に採用された証拠でもない。

## C1–C7
C1=B/HOLD、2006頃と2015を分離、DEM実測日および個票日不明。C2=B、既存AE/Global GeoFMからの教師・重み・埋め込みのブロックは検証。C3=B、谷戸活動コア形状と物理ラスタの支持は前工程で実測、地域文書の地理範囲はケース別未整合。C4=A、地域素材11群は研究責任者一括採用の対象。C5=A(台帳データ)・B(各原典の個別来歴)、ソース監査のSHAとRegistryの状態を区別。C6=U、テキスト・測量元データ等の具体的な再利用許可は未確認。C7=B、旧調査の回答者分母や地域別の記述偏りなどは未解消。

## 判定と次へ
Material adoption = accepted. Model training input eligibility = **not approved**, no training/embedding generation. Phase3/4 frozen unchanged。新規GitHub CSV、MD、自己完結HTML、原図SVG、manifestを保存し、回読して台帳・Issue #77を更新する。
次回は時間・地理・権利条件が実際に照合できる各文書/statement別レコードを既存原本から段階的に増補。歴史の約2006年観測と2015の地域状態の比較可能性は、一致する空間支持/指標/観測法を得た場合にのみ議論する。DEM日付について繰り返し形式照会せず、現行Physical13で入力準備を進める。
