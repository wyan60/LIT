# LIT Tier1 PR01 — Rule定義原本と歴史的Run証拠の限定監査

2026年12月27日｜資産ID `LIT-KC-TIER1-PR01-RULE-RUN-001`｜読取専用

## 判定概要
ES-K12の機械可読監査パッケージに、Rule ID `RULE-PR-TIMBER-KANAGAWA-V01` の**版付き定義**が保存されていることを実体確認した。元のMac SQLiteを直接取得したわけではないため、**Ruleの保存スナップショット確認はPASS、元SQLite直接SHA認証はNOT_ACCESSED** と分ける。A03に保存されたRun一覧はStage provenanceとして有効だが、当時の各評価行へ一意に結び付く認証レシートは確認できない。**ROW_VERIFIED=0、ROW_TRACE_CANDIDATE=2,622、shadow NO-GO**。

## 入力原本・検査
| 原本 | サイズ（bytes） | SHA256 | 結果 |
|---|---:|---|---|
| `ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip` | 3,470,489 | `702a79f348ad84f5b985918ef87d808aada99a0bb877f2d522a396dfd64028b9` | ZIP CRC PASS |
| `ES-M02-A03_PRIVATE_productivity_v0.1.zip` | 1,293,173 | `9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f` | ZIP CRC PASS |
| `ES-K12.zip` | 56,066 | `e1d0167dd5dd87b429b048d86187d3ab8a8173f0abd75c8f495ec44106a253f4` | ZIP CRC PASS |

ES-K12 の `COEFFICIENT_AUDIT_MATRIX.json` と `SCIENTIFIC_AUDIT.html` を読取。原本監査時の `lit_coefficient_registry_v02.sqlite` 記録SHAは `a0dc51193d8f7eef765ca186dd25304c9d323a7882ed0f2120e56bfcea291db5`。これは**当時の監査記録**であり今回の現物SQLite SHAではない。

## Rule・Value・Observation の原本保存系譜

- Rule: `RULE-PR-TIMBER-KANAGAWA-V01`、版 `1`、状態 `candidate`。
- Formula: `prefectural timber output × 1e8 / (total forest hectares × 10000)`。`implementation_ref=lit_es/sources.py:timber`。
- 元DB参照: `lit_coefficient_registry_v02.sqlite` 内 `calculation_rules` テーブル。ただし今回DB現物へのアクセスなし。
- Value ID: `VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843`、状態 `candidate`、神奈川県、2024年。
- 分子：木材生産額 **1.0 億円/年**（林野庁2024年、候補観測、資料PDF p.2 表80）。
- 分母：森林面積 **94,400 ha**（神奈川県2024年、候補観測、PDF p.3）。
- 算術検証：`1.0 × 100,000,000 / (94,400 × 10,000) = 0.1059322033898305 JPY/m²/year`。登録値と一致。

分母には非生産林を含む。個別森林区画の実木材生産額ではなく、県平均を利用したスクリーニング代理値。独立真値精度・正式採用は未検証。

## A02→A03→A05 の系譜と歴史的Run

A02 `baseline_snapshot.csv` SHA `e830b5b8f327fd62bf990e4ed9bf1c19b1c759323de40be869b94cd5ddc95462` は A03 `INPUT_MANIFEST.json` 宣言と一致。A03 `workflow/config.json` は同一Value IDをPR01に1件指定。前工程のA03→A05数値2,622行・面積・`source=A03`一致は再利用し、本工程では再計算しない。

A03 `RUN_MANIFEST.json` はスクリプト・終了状態・ログを保存（4件）。今回対象となる当時のRun識別（署名・一意Run ID・主体・各行との結合証拠）を確認できない。Run一覧を旧行の認証済みレシートへ読み替えない。T4新規PR01診断Runは旧A05へ遡及割当てしない。

## ゲート

| 検査 | 結果 | 限界 |
|---|---|---|
| ES-K12保存Rule定義 | SNAPSHOT_VERIFIED | 元SQLite直接照合未実施 |
| 2観測の登録系譜・算術 | PASS | 観測候補、外的真値の独立検証なし |
| A02→A03設定参照 | PASS | 当時の行別実使用証明とは別 |
| A03 Run一覧 | STAGE_VERIFIED | 歴史的行別Run署名なし |
| ROW_VERIFIED | **0件・HOLD** | 旧2,622行はTRACE_CANDIDATEに留める |

## 保存と停止

元アーカイブを無変更で読み取り、証拠表CSV・監査JSON・再現コード・図入りHTML/PDF・ZIPとSHAを新規作成する。原典PDFの外的内容再検証、Macの元係数DBへの実アクセス、A03実行主体・日時への追加調査はこの工程の範囲外。科学的承認・本番shadowともにNO-GO。研究責任者検収ゲートで停止。
