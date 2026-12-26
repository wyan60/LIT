# LIT Knowledge Core — Design_14 追補 v0.1
## PR01_Forest2024：2015–2024年比較と空間適用の研究候補
2026-12-26 ｜ 研究責任者による2課題に対応 ｜ **統計比較PASS（公表値）、科学的適用HOLD**

### 研究課題
(1) 2015年と2024年の神奈川県資料を同じ統計定義で比較する。(2) 県平均木材生産額をH27森林区分に当てる方式の妥当性を、追加資料と研究例から検討する。登録された既存A03/Phase3原本、A05、Viewerは更新しない。

### 1. 比較結果
| 公表値 | 2015年 | 2024年 | 備考 |
|---|---:|---:|---|
| 林業産出額（全体） | 5.9億円 | 3.9億円 | 木材以外の栽培きのこ等を含む。S01/S02 |
| 木材生産額 | **1.9億円** | **1.0億円** | 同じ木材生産部門の名目統計、S01/S02 |
| 森林面積 | **94,885ha** | **94,400ha** | 神奈川県地域森林計画系列。S03/S04 |
| 木材生産額／森林面積 | **0.200円/m²/年** | **0.106円/m²/年** | 公表丸め値からの独立概算 |
| 県独自の木材生産量 | 27,441m³ | 33,597m³ | S05/S06。2015年と2024年で対象を確認する必要あり |

木材生産額は約**-47.4%**、森林面積は約**-0.5%**、面積当たり名目配分額は約**-47.1%**。2024年農林水産省木材統計の神奈川素材生産量は**7千m³**（S02）であり、県独自の2024年度33,597m³（S06）とは一致しない。**別統計の数量と産出額から単価を計算してはならない。** 林業産出額は品目別数量×山元土場価格等で推計する加工統計（S07）。名目産出額の変化を林地の生物物理的な生産力変化とは解釈しない。

![比較図](FIG01_YEAR_COMPARISON.svg)

### 2. 実際のA03計算の適用方式
A03 `config.json` は `PR01_Forest2024` に2024年県平均原単位IDを指定し、H27の機能区分コード `10300 / 10400` に限定。`evaluate_productivity.py` の `values_for()` はPR-01の該当セルへ単一の県平均係数を一律に付与する。GH被覆面積を差し引いた `eligible_function_area_m2` に係数を乗じ、Z03・GH50・GH75等で集計する。**この方法は条件付き按分額の地図であり、その土地の実伐採量、実販売額、樹木資産価値の地図ではない。** 2コードの樹種・人工林／天然林・伐採機能の厳密意味を今回原典で確証したわけではない。

### 3. 追加根拠と参考研究
- **S04（神奈川森林資源）**：2024年森林94,400haの中に人工林、天然林、公有林等の異なるタイプが含まれる。林業生産目的・伐採可能性は一様ではない。
- **S08（神奈川地域森林計画）**：森林簿・森林計画図は主に写真判読による資源基礎資料であり、樹種、面積、材積が全区画現地確認済みの精度ではない。連結しても「実際の伐採」を証明しない。
- **S09（山田・福本、2023、日本森林学会誌）**：九州7県の伐採地は緩傾斜・道路近接を優先する傾向。地域転用は未証明だが、傾斜・路網を説明変数に加える合理的な根拠。
- **S10（森林総合研究所、南足柄・山北）**：神奈川県内の森林GIS・林道からの距離・傾斜・地位を利用した資源供給予測の先行例。類似地域の参考として有用だが、藤沢近郊林へ係数をそのまま移せる根拠ではない。
- **S11（日本森林学会誌、2021）**：森林GIS、林相、傾斜、搬出コスト、植林費等を組み合わせて経済的に利用可能な木質資源を区別。資源の存在と事業としての利用可能性は異なる。
- **S12（神奈川県収穫予想表、2025）**：樹種・地域・地位・林齢による材積の候補モデル。**年成長量は年販売額ではない**点に注意。
- **S14（神奈川県林業労働力基本計画）**：県では所有小規模化・採算性不足・水源保全等により森林整備の目的が木材生産だけではないことを明記。
- **S15（2018森林路網研究、スイス）**：搬出・輸送費を含む立地別の経済的採取可能性推定を提案。日本へのパラメータ転用は未実証。

### 4. 方法の改善候補と判断
| 方法 | 目的 | 検証状況 |
|---|---|---|
| M0 県平均一律按分 | 既存A03診断・2015/2024感度比較 | **診断比較は可能**。実林業価値としての採用はHOLD |
| M1 生産対象森林へ分母限定 | 人工林／施業対象林／天然林の差を表す | 森林GISの照合、森林機能区分と施業実績が必要。HOLD |
| M2 生産対象×傾斜・路網距離×地位・林齢 | 林業収穫・搬出の実行可能性を推定 | 地理・価格・費用・年次・管理権限が必要。HOLD |
| M3 地域別の実伐採量・出荷量との検証 | 予測モデルの独立妥当性検証 | 市町／林小班の同一範囲実績が必要。HOLD |

**優先順位**：2015・2024の統計定義照合→M0年次感度を既存GIS不変更で算出→M1土地利用と森林機能の交差検証→M2地域別実行可能性の試行→M3独立の施業実績検証。**M1/M2で追加する係数は未承認の新規モデル候補とし、既存原単位やA05原本は上書きしない。**

### 5. 判定・Knowledge Core仕様
原単位は `numerator_stat_series`, `numerator_definition`, `denominator_stat_series`, `denominator_scope`, `reporting_year`, `landuse_year`, `operation_kind`, `eligible_forest_def`, `accessibility_model`, `target_function`, `validation_evidence`, `uncertainty`, `scientific_gate` を保持する必要がある。`PR01_Forest2024` は当面「県平均木材生産額／全森林面積に基づく**診断代理値**」と表示。年次・森林機能・地域的適用はHOLD。

**研究責任者ゲート：公表値比較PASS、方法候補整理PASS。統計の方法差の完全照合・適用修正・科学的承認・A05行系譜・Viewer変更はHOLD。**

### 原資料の所在
- **S01** https://www.rinya.maff.go.jp/j/kikaku/toukei/attach/pdf/youran_mokuzi2017-4.pdf
- **S02** https://www.maff.go.jp/j/kanbo/tiho/15sonota/2026PDF/todouhuken_gaiyou2026-14.pdf
- **S03** https://www.pref.kanagawa.jp/documents/74311/r2_ikkatu_new.pdf
- **S04** https://www.pref.kanagawa.jp/documents/33601/summary_0_8_map_2024_20250423_3.pdf
- **S05** https://www.klnet.pref.kanagawa.jp/g_archives/rest/media?cls=med02&pkey=00004682
- **S06** https://www.pref.kanagawa.jp/documents/108256/2025_all_1.pdf
- **S07** https://www.maff.go.jp/j/tokei/kouhyou/ringyou_sansyutu/gaiyou/index.html
- **S08** https://www.pref.kanagawa.jp/docs/xp8/kanagawatiikisinrinkeikaku.html
- **S09** https://www.ffpri.go.jp/research/saizensen/2024/20240229.html
- **S10** https://www.ffpri.go.jp/pubs/seikasenshu/1994/p10.html
- **S11** https://www.jstage.jst.go.jp/article/jjfs/103/6/103_416/_article/-char/ja
- **S12** https://www.pref.kanagawa.jp/docs/xp8/kanirinbunsyukakuyosouhyounituite.html
- **S13** https://www.pref.kanagawa.jp/documents/33601/summary_0_8_map_2024_20250423_3.pdf
- **S14** https://www.pref.kanagawa.jp/documents/37365/kihonnkeikaku4.pdf
- **S15** https://www.mdpi.com/1999-4907/9/4/169
- **S16** https://www.pref.kanagawa.jp/docs/f4y/03shinrin/seibi/keneirin.html