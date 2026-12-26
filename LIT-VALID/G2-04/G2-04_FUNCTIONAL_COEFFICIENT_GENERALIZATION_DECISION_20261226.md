# G2-04研究成果の横断適用：景観条件依存・関数型原単位
2026-12-26｜研究責任者方針承認、個別式と係数の採否HOLD

## 確定した基本原則
一つの指標に固定数値だけでなく、適用条件に応じた複数の計算式・変数の組合せを管理できるようにする。景観区分別のNDVI/AE-PCA関係が異なるG2-04の経験を出発点とする。ただし、NDVIやAE-PCAを全指標の必須説明変数としない。原単位計算式の適用選択ロジック・Formula Registry・Input Asset Lineageを共通化する。科学的承認は指標・式・パラメータごとに別ゲート。

## 既存12指標に対する仮説的スクリーニング
|指標|検討対象となる条件変数|初期候補優先度|備考|
|---|---|---|---|
|EN-01 炭素ストック|景観/NDVI/AE-PCA|高・G2-04成果|炭素への実測較正は未実施|
|EN-02 CO2吸収|景観/NDVI/植生季節条件|高|ストックEN01とフローEN02を混同しない|
|PR-01 森林生産|景観/林地立地/植生状態|高|産出額をNDVIから直接換算しない|
|EC-01 土地単価|立地/交通/制度/景観|高|公式路線価等の代理値と実取引を区別|
|EN-04 非住宅エネルギー|用途/建物規模/設備/年次|高|建物延床面積分母を維持|
|EN-03 住宅CO2|世帯/住宅/地域/年次|高|世帯数と建物数は異なる|
|PR-02 水田生産|作物/地域/年度/面積|中|NDVIと収穫価値の検証は別|
|PR-03 露地畑作|作物/地域/年/栽培条件|中|施設農業PR04と二重計上しない|
|PR-04 施設農業|施設形態/栽培シナリオ|中|GH50基準・屋根面積と栽培面積の分母差|
|PR-05 商業生産|用途/商業地域/規模|中|売上と付加価値を区別|
|PR-06 工業生産|業種/設備/地域|中|出荷額と利益・付加価値を区別|
|EC-02 地代利回り|市場/用途/シナリオ|中|現行5%は研究シナリオ|

## 最小のDB契約案（既存DBを変更しない）
- formula_id/version: 変更不能な式識別・版
- indicator_id / coefficient_id / candidate_value_id: 既存体系との対応
- expression + function_family + parameter_schema: 監査可能な数式と変数仕様
- applicability: 景観ID、地域・年次、分母、対象用途、優先・例外規則
- input_asset_refs: NDVI、PC2/5/10等の入力資産ID・版・格子・計測時点
- reference_ids / evidence / uncertainty / status: 原典、妥当性・承認状態
- run_id + output_sha: 実行時の計算系譜
- fallback_rule: 欠測時は勝手に0や既定値を代入しない

## 次の検収ゲート
既存INDICATOR_CATALOG 12件、BASELINE 45値、K18u研究候補249件、地域移転プロファイル12件を新規計算なしで精査し、各指標について CONSTANT / FUNCTION_CANDIDATE / CONDITIONAL / HOLD を提案。原本・既存評価・Viewer・NID係数は改変しない。G2-04 M2a回帰係数を炭素係数として転用しない。

参照：[ES指標定義](../../LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv) ／ [G2-04報告](https://drive.google.com/file/d/1Xtrt8hkL7xTnRudGgpYSbYH6aYt6Z-vK/view)
