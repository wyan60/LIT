# LIT Phase5 G14｜独立景観境界を用いた疎点ペア検証 — Codex Agent正式指示書
**2027-01-02 / G13後継 / 研究責任者P5-G10包括内部研究許可適用 / Agent実行はまだ開始していない**

## 0. 研究目的
G12で得た学習済み9モデルとG13で評価した27組の保留点64D潜在表現（Q1=90/Q2=84/Q3=90、合計264点）について、**学習入力から独立して作成・判読された地理的景観境界が、潜在空間に対応しているか**を検証する。追加学習・元データ再処理・全域64D生成をしない。距離・地形条件と情報群の違いを制御し、境界内／境界跨ぎの潜在距離を比較する。正の効果も負の効果も保存。独立した境界原本が検収できなければ「INDEPENDENT_REFERENCE_UNAVAILABLE」を報告して、同資料を真値と称することを禁ずる。

## 1. 最初の資料参照と既存成果
- GitHub `wyan60/LIT/LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を1回読み、必要な DATASET/REFERENCE/ASSET/LOCATION と既存C11/C12専門台帳の該当行に限定して探索。大規模全数再走査・G4/G5/G7/G12のSHA再検査はしない。
- G13固定報告 `LIT_Phase5_Local_GeoFM/G13_20270102_121353_65eabc20/`。保存された `G13_REPORT_JA.md`、`G13_METHOD_AND_LIMITATIONS.md`、`G13_LATENT_RANK_CROSS_FOLD.csv`、G12`G12_PREREGISTRATION.json`とMac閉域 `G12_<run>/restricted/Q*/native_v1/*_restricted_predictions.npz`。私的点座標・64Dは公開しない。
- 継承：G12 Q1–Q3 3fold ×3arm 540 real updates、二群はtrain meanに3/3改善（raw+scaled）、ただし同一情報のk8基準にはQ3でのみ勝つ。有効ランクGEO二群1.83–2.84、自然のみ3.18–4.00。Q0探索を学術確認データへ混ぜない。
- C11 note `C11_note.md` / C12 `C12_EV1a_5d_YatoBoundary_Results_v01.md` を参照したが、**AE分類境界はAlphaEarth由来、5d谷戸境界はDEM/TPI/傾斜由来の探索閾値**。いずれも独立Local GeoFMの正解境界として直接扱わない。
- 既存の1954–2000土地利用図・藤沢2000年土地利用図、自治体行政図、独立した地図判読や現地調査記録の可能性を既存Catalog/Drive/研究図から選択的に探索する。**ファイルタイトル・存在だけで正式な空間境界があると認定しない**。元図・GIS幾何・読図精度・作成年次・対象エリアを実際に確認する。

## 2. G14-A｜独立境界のsource admissibility + lineage audit
候補ごとに `G14_REFERENCE_LINEAGE_MATRIX.csv` に以下を明記：source ID/出典URL、原本・編集時点、GIS幾何/紙図・georeference有無、境界種別、空間精度と縮尺、位置/時間一致、区域被覆、作成方法、input source overlap、用途、`INDEPENDENT`/`PARTIALLY_INDEPENDENT`/`NOT_INDEPENDENT`/`UNVERIFIED`。
1. **除外**: AE/Global GeoFM 既存埋込・AE15景観境界、C11/C12のAE主導の分類、C12 DEM5d/地形閾値に基づく谷戸斜面候補、G12入力のPhysical13・H27建物・筆地と同じ座標幾何から作成した閾値境界など。これらは*自己整合・地形対応の参考照合*には使えても、「独立真値」の判断には使用不可。
2. **条件付き候補**: 歴史的な1954/2000の人手地図/独立空中写真判読境界、行政独立の土地利用/森林/農地境界、現地調査・景観観察による人手境界。元のGIS/図版・作成年・解像度が確認でき、研究地域の保留点に十分対応する場合のみ。境界のラベルがG12のH27建物/筆地や地形を参照していれば完全独立とは呼ばず、`PARTIALLY_INDEPENDENT`として感度に回す。H27土地利用カテゴリはG12学習入力ではないが同じ行政調査系・原地物の共通基盤に注意。年代差が大きい古地図は2015正解ではなく**時代差を伴うhistorical comparison**。
3. 分析前に参照セット（候補の利用/除外理由）を確定。元ベクトル・人手地図との位置整合が確認不能なら境界を生成・捏造・補間しない。権利・人物識別情報の第三者公開は別。

## 3. G14-B｜疎点ペアの比較プロトコル事前登録
適格境界があれば結果を見る前に`G14_PROTOCOL_LOCK.json` とSHA/commitで分析内容を固定：
- 各foldの heldout sparse anchorsのみ。**別foldの異なるモデル潜在64Dを直接混ぜたり座標ベースで対応付けない**。各arm/conditionで別の潜在基底。主対象はGEOで二群の自然vs同時・段階の構造差。Q0は探索のみ。
- 各fold内で境界内／境界跨ぎの点ペアを生成。境界からの最小距離に測量誤差分のbufferを設け、境界付近の不確実点を除外。距離帯（例 100–200m /200–500m /500m以上、**データ支持に応じて事前固定**）を一致させ、元地形Physical13の近さ・建物/筆地密度・利用可能群の有無・時点サポートも対応。境界を使ってモデルを訓練しない。
- 比較尺度：64D latent cosine distance/Euclidean、Rank/PCA近傍密度、境界間差のmatched delta、ペア集合の被覆と不確実性。同じ保留点が多重ペアに出るので独立標本数はペア数ではなく**地理ブロック／参照境界コンポーネント**に依存。block/bootstrapを使う場合再標本化単位を保存し、サンプル不足なら非推定の記述値に留める。
- 対照として同じ地理距離と地形条件の偽境界/回転境界または適切な空間シャッフルを事前固定。ただし真境界のバッファや地域範囲外へは出ない。**境界内の潜在距離が小さい=景観理解成功**と自動的に判断しない。
- 空間支持が足りず、適格な境界横断/内側ペアが比較可能な数に達しなければ`INSUFFICIENT_MATCHED_PAIRS`。境界条件や対象点を後から緩めて有意差を作らない。

## 4. G14-C｜既存64D配列から非学習の地理評価
- Mac内部のG12 Q1–Q3 `*_restricted_predictions.npz`を読み取り専用で使用。入力/モデル重みには触らず、必要なG13座標と潜在特徴のみ（安全なNumPy）。G12各foldにある86/84/90等は実レコードで再確認し、G13報告ではQ1=90/Q2=84/Q3=90。
- 本実験の追加学習・モデル再推論**0**。モデル改善率は既存G13結果から引用。結果は`G14_PAIR_BOUNDARY_CONTRAST.csv`、`G14_MATCHING_QA.json`、`G14_REFERENCE_LINEAGE_MATRIX.csv`、`G14_PAIRED_EFFECTS.json`、実測/負/ゼロの探索図、`G14_METHOD_LIMITATIONS.md`に保存。
- 境界候補が未成立でもG14-Aの適否台帳、既存境界の科学的循環性分類、独立参照の残課題、最小必要資料の特定まで実施して報告。**独立原本がない時にC12 DEM閾値・AE15・H27を便宜的な独立真値に昇格させない。**
- 事実として標本が少ない可能性がある。疎点264は折ごとの未結合数であり、対象全域の10m網格167kを連続被覆した表現ではない。Kmeansなどにより新規フル景観境界を作成したように見せない。

## 5. G14-D｜報告・保存・Agent実行境界
- `G14_<timestamp>_<id>` へRun manifest、プロトコルlock、使用したsource ID/rights/provenanceと境界地図の粗い概念図・**実測図のみ実データと明示**、MD技術報告、Base64埋込の自己完結HTML、PDF、SVG/PNG原図、CSV、SHA256SUMS、source-safe ZIP。
- Mac閉域内に座標/元の境界GIS/raw documents/private 64Dを保持。公表可能な統計と一般図のみGitHub・Driveへ送る。GitHub `LIT_Phase5_Local_GeoFM/G14_<run_id>/`、Drive指定済み研究保存先、Master Catalog ASSET/LOCATION/AUDIT、Issue #80への保存・回読・SHA。HTMLブラウザ未確認ならそのまま記録。
- 旧C11/C12とG4–G13の元資産を上書きせず、既存モデルの再訓練をしない。安全な資料探索と独立検証は包括研究利用許可のもとで連続実行、形式的な途中GOを要求しない。機密外部配布・他者の権利制約・破壊的変更は当該部分のみHOLD。
- 最終レポート：参照の真の独立性、境界内外のマッチしたペア数・距離/地形条件、空間的な効果と負/ゼロの結果、S2回帰性能とは別のLocal GeoFM景観理解の証拠水準、次の科学的課題を明記。使える境界参照がなければその理由と必要最小資料を示し、**新規作成や資料再アップロードを安易に求めない**。

## 6. この時点の実行状態
G14 Agentに渡す指示書を作成・登録する段階であり、**G14独立境界原本の適合性確認、疎点比較、モデル評価は未実行**。先行のC12 EV1a-5d報告とC11 noteを回読し、それらが独立真値ではないことを確認したのみ。
