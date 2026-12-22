# LIT Phase3-6 P6-01 共通契約 v0.2 — 多主題・多尺度Data Core（設計草案）
2026-12-23｜v0.1に対する非破壊改訂｜設計承認対象・実装未了

## 1. 改訂判断
Data CoreはES用の入力保存場所ではなく、景観・人口・世帯・経済・土地利用・地価・施設・自然環境・交通・評価結果を扱う「多主題・多尺度の空間データ基盤」。点・線・面・ラスタ・メッシュ・表を含み、主題分類と空間表現を分ける。v0.1の資産・指標・係数・Method・Computation・Run・Tool・Claimの既存ID維持方針を継承。DM02既決の地図・図表・知識グラフ・解釈・根拠履歴の5連動表現を共通研究Contextで同期。

## 2. 空間データ対象と初期範囲
| 主題 | 例 | Data Core状態の取扱 |
|---|---|---|
| 景観・地表 | AE2017 10m・16景観型・土地被覆 | 登録済みの版を参照 |
| 土地利用・建物 | H27土地利用・建物・GH候補 | 既存版と精度・年次を保持 |
| 人口・世帯 | 2015/2020国勢調査125m、町丁目・小地域 | 原資料は登録済み。125m再構成/共通データ層はHOLD、未作成 |
| 経済・産業 | 商業・工業・農業など | 原資料・診断値・推計を分離 |
| 地価・不動産 | 固定資産税路線価、地価代理面、地番 | 診断/公式原資料/正式価格を分離 |
| 自然環境・地形 | DEM・傾斜・地表温度等 | 版・解像度別参照 |
| インフラ・制度 | 道路・交通・施設・用途地域 | 点・線・面・ネットワーク別 |
| 評価結果 | Z03×景観型のES結果・シナリオ | 生成Runと基準条件を参照 |

**125mの既存資料：** Master Catalog DATASET_REGISTERに LIT-SRC-ES-M02-EN03-MESH125-001-D01（2015）と -D02（2020）がある。親Assetは LIT-SRC-ES-M02-EN03-MESH125-001。正本候補の来歴・CRC/SHAは ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json。原資料ヘッダ、定義、CRC/SHAの確認のみ。メッシュGIS変換・数値配分・正式評価への差し替えは行っていない。既存OPEN_ISSUES ES-M02-EV01-I01のHOLDとユーザー判断を尊重。

## 3. Data Core内部の4契約（新規設計）
1. **Spatial Unit Contract:** spatial_unit_id, site_id, geometry_kind, reference_grid, resolution, CRS, temporal_validity, geometry_version, extent, status。10m grid / 125m census mesh / Z03 / polygon / building / parcel / administrative unit等は同一単位と見なさない。
2. **Spatial Dataset Contract:** dataset_id, theme, source_id, spatial_unit_id, variable_definition, population_universe, measure_kind(count/rate/stock/flow), observation_year, processing_year, provenance, licence, privacy, quality, approval, asset locator+checksum。
3. **Spatial Crosswalk Contract:** crosswalk_id+version, source_unit_ref, target_unit_ref, relation_type, geometry_overlap, weighting_method, temporal_alignment, coverage, conservation_test, uncertainty, run_id, approval。Crosswalkを逆用する場合は対称性を仮定しない。
4. **Derived Dataset Contract:** derived_dataset_id, input_asset_refs, method/computation/run refs, param/config hashes, output ref, coverage, validation, restrictions, release_status。既存のCatalogとRunを正本とし新たな重複台帳は作らない。

## 4. 125mメッシュの特別な扱い
- 125mと10mの比率は12.5で、格子が必ず整列するわけではない。EPSG、メッシュ境界、重なり面積を確認してcrosswalkを生成する。
- 人口・世帯はcountであり、単なる平均や中心点割当による保存則を前提にしない。ROI境界での部分メッシュ、秘匿・合算処理（HTKSYORI/HTKSAKI/GASSAN）、一般世帯/総世帯の定義を保持し、秘匿値を復元しない。
- 2015と2020の年次差、およびESの2017景観、H27建物、EN03係数年次差を可視化する。
- 建物用途などを用いた人口配分は独立した推計シナリオであり、「観測125m人口」と呼ばない。125mから10m等への按分は信頼性評価後のみ。
- 当面、既存EN03やEV01/A08の凍結結果を更新しない。人間による改訂方針と独立検証が整うまではHOLD。

## 5. 共通研究Context（DM02連携）
site_id / selected_geometry / spatial_unit_id / observation_year / landscape_version / indicator_id / scenario_id / coefficient_set_ref / result_run_ref / validation_visibilityを共通選択状態として連動させる。これらはContextの候補フィールドであり、既存実装の確定フィールドを宣言するものではない。単位変更・年次変更・係数変更は別イベントとして取り扱う。5つの連動表現は同一選択の下で表示、Knowledge Graph描画はKnowledge Core正本から必要な部分だけを取得。

## 6. 追加受入試験（提案）
P6-T08: 10m/125m/Z03/小地域のCRS・境界・版・相互関係を区別し、対応を逆引きできる。
P6-T09: countの再配分で対象範囲の保存則・境界カバレッジと欠測/秘匿値の扱いを検証。手法・不確実性も表示。
P6-T10: 2015/2020人口・世帯候補が原資料HOLD状態のまま閲覧でき、未検証の派生値が正式EN03に置換されない。
P6-T11: 地図・図表・部分知識グラフ・解釈・根拠履歴が同一研究Contextとデータ版を共有する。
P6-T12: 主題と空間表現が別属性で検索できる（例「人口」×「125m」）。

## 7. 参照と次工程
旧版：specifications/LIT_Phase3_P6-01_Common_Contract_v0.1.md
既存横断仕様：specifications/LIT_Cross_Phase_Specification_v0.7.md
既存127m関連ではなく**125m**：LIT_Master_Catalog/DATASET_REGISTER.csv、ASSET_REGISTER.csv、OPEN_ISSUES.csv、LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json
本v0.2は設計草案。新規GIS演算、DB構築、科学的採用、データ更新、承認を意味しない。次はP6-02原単位DBマネジメント設計とP6-01共通Context APIの詳細化。
