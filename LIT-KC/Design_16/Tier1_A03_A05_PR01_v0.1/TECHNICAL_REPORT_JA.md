# LIT Tier 1 — A03原本からA05 PR01結果への保存数値照合
2026年12月27日｜Read-only technical audit v0.1｜**ROW_TRACE_CANDIDATE 2,622／ROW_VERIFIED 0**

## 1. 研究目的と対象
旧A05の `PR01_Forest2024` の数値2,622行について、原本A03が保存した当時の計算成果と数値・面積・原本系譜が一致するかを確認する。前工程R0/R1は旧A05原本SQLite 14,551行（数値2,622、NULL 11,929）、主キー重複0を確認。現工程ではA03原本を直接取得、原本変更・再計算なしで照合する。

## 2. 原本とデータ系譜
- A03 ZIP: `ES-M02-A03_PRIVATE_productivity_v0.1.zip`、1,293,173 bytes、SHA256 `9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f`。ZIP CRC PASS。
- A03 `RUN_MANIFEST.json` 記載32内部ファイルのサイズ・SHA256 **32/32一致**。`evaluate_productivity.py` SHA256 `50e8bf1618...`、`workflow/config.json` SHA256 `f17c0ed35f...` はA03 `INPUT_MANIFEST.json`の宣言と一致。
- A05 `workflow/INPUT_MANIFEST.json`が宣言するA03 ZIPのサイズ/SHAも実体と一致。A03→A05のアーカイブ来歴は確認。
- A03の`PR01_Forest2024`設定には2024年、PR-01、森林機能コード`10300`、`10400`、単一のValue ID、シナリオ状態`regional_candidate`が記録されている。Code中の計算は土地利用機能対象面積からGH ABC被覆を除外し、登録係数（JPY/m²/year）を適用する。A03の行別出力には係数ID・実行Run ID欄がない。

## 3. 数値・面積の直接照合
既存A03の`Z03_PR_PRIVATE.csv`、`GH50_polygon_PR_PRIVATE.csv`、`GH75_polygon_PR_PRIVATE.csv`のPR01行を抽出し、旧A05 SQLite `values_long`の既存キー`(series,unit_id,metric_key)`と結合。数値比較は `rel_tol=1e-12`, `abs_tol=1e-8`、面積も同じ閾値。A05の`source`を同時に確認。

| 系列 | A03/A05対応数値行 | 評価額一致 | 対象面積一致 | 適用面積一致 | A05 source=A03 |
|---|---:|---:|---:|---:|---:|
| Z03 | 21 | 21 | 21 | 21 | 21 |
| GH50_polygon | 1,303 | 1,303 | 1,303 | 1,303 | 1,303 |
| GH75_polygon | 1,298 | 1,298 | 1,298 | 1,298 | 1,298 |
| **合計** | **2,622** | **2,622** | **2,622** | **2,622** | **2,622** |

一致しない数値行は0。A03数値行のA05欠落0、A05数値行のA03欠落0。A05の他11,929 NULL行は本照合で計算による原因を再認証していない。

## 4. 認証境界
**A03実体 → A05数値行の内容・適用面積・保存系譜の対応は確認した。** ただし、A03設定の単一Value IDが各旧行で実使用されたことを示す独立の行別レシート、当時の一意なRule ID、実行主体・時刻・環境・出力と結合する歴史的Evaluation Run IDは未検証。A03 RUN_MANIFESTの`runs`にはスクリプト名、終了状態、ログが記録されるが行別Runの署名済み証拠ではない。`ROW_TRACE_CANDIDATE`を2,622行として記録し、`ROW_VERIFIED`は0のまま。

T4の別実行は旧A05のRunとして割当てない。原単位の地域適用・科学的妥当性、NULLの外的正当性、本番shadow modeはHOLD/NO-GO。PR01原本の値・式・DB・Viewerは変更しない。

## 5. 再現方法と保存
A03/A05既存ZIP原本を読み取り専用で取得→実体SHA/CRC→A03 manifest全32ファイル照合→A05 INPUT_MANIFESTとA03 ZIPハッシュ照合→A03の3つのCSVとA05 SQLiteの既存主キー結合→値・対象面積・適用面積の比較→非公開行別監査CSVと公開集計表を出力。非公開行キー・個別値は公開GitHubへ保存しない。

## 6. 検収と次ゲート
本工程は**保存数値と段階来歴の比較をPASS、歴史的行実行認証はHOLD**と判定。研究責任者ゲートで停止。次はA03の単一Value IDがどのベースライン記録に対応するか、当時のRuleとRun識別をどこまで確認できるかを独立に検討する。36系列への推定昇格は禁止。
