# Design_13 Mac Codex 読み取り専用原本照合指示

## ゲート
Design_12承認を受けた**1指標の実係数監査**。旧A05、原単位DB、Viewerを変更しない。原単位正式採用・科学的承認・評価Run実行はHOLD。

1. `LIT_Master_Catalog/README.md`・`MANAGEMENT_POLICY.md`を回読し、`LIT-KC/Design_13/` のコードとこの指示書を取得。
2. 原本 `/Users/w.yan16/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite` はSHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85` と一致する必要がある。異なれば停止。
3. `PR01_Forest2024` を**候補の実証対象**とする。A03原本の設定と既存非公開クロスウォークを読み、対応する `coefficient_id` が明示的に得られるか確認。`PR-01` という名前だけからIDを推測しない。複数の候補なら全候補を記録してHOLDし、採用の裁定を行わない。
4. 一意で出典が確かな `coefficient_id` がある場合のみ、`python3 -B audit_one_coefficient.py --db /Users/w.yan16/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite --metric-key PR01_Forest2024 --coefficient-id '<<既存設定で実証したID>>' --new-output /Users/w.yan16/LIT/KC_Design13_RealCoefficient_20261226_<<新規識別子>>` を実行。入力係数IDが確認できなければHOLDして実行しない。
5. 出力 `PRIVATE_ONE_COEFFICIENT.json` の実値・式・根拠・適用条件を読み、単位・時点・適用範囲・出典・評価式の全てが確実であるか**判断用メモのみ**作成。`rule_id`一致は式が今回の用途に適する証明ではない。
6. 原本の作業前後SHAを確認し、`PRAGMA quick_check`・FK検査結果・表構成・行候補数・未確定項目・SHA manifestを記録。私的IDや係数値を含む成果は非公開。図版入りHTMLとPDFの日本語はNoto Sans CJK JP等を明示し画像描画を確認。
7. 新規の成果物のみ梱包し、SHA/CRCを再検証。公開・Privateの区分をつけ、`HOLD_RESEARCH_DIRECTOR`で停止。**次の評価計算やA05の改訂には進まない**。

## 実行安全条件
- DBは `mode=ro&immutable=1`、`query_only`、書き込みは禁止。WAL/SHMがあれば停止。
- 原本の権限や版が未確認なら再生成しない。
- `update_runs` は原単位候補取込履歴であり、評価Run IDとして使わない。
- 診断値の再演算・原単位正式採用・Viewer統合は別の検収ゲート。
