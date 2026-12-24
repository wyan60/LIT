# R06-3 LIT-ESシナリオ操作Viewer試作 v0.1
2026-12-24｜**Node構文・回帰PASS / Mac Chrome未検収 / 実A05・Python Runner接続HOLD**

## 実装
R07-L3 v0.4のMac検収済みLIT-ES Viewerを別派生コピーとして、右A05パネル末尾に「R06-3 シナリオ操作試作［TEST］」を追加。元の実働Viewer・AE/ES GIS・係数SQLite・A05評価JSONを変更せず、別Private ZIPにのみ収録した。

`src/scenario_preview_core.mjs`はBigInt十進演算による架空の世帯数×係数、仮想基準・変更後・差分を計算。負数、NaN、指数、過大活動量などを拒否。`scenario_preview_panel.mjs`は架空データ用UI、入力・リセットを担当。元`evaluation_panel.mjs`は選択セル、GH50/GH75、評価単位とmetric_keyの**参照文脈**をTESTパネルへ渡すだけで、A05値を仮想計算に投入しない。

**R06-2のPython診断RunnerとViewerが連動したわけではない。** 今回のUI計算は別JS実装の操作デモであり、実データtrusted resolver、実Run保存、科学的採用は未実装。旧A05最終27変種のvalue_id/rule_id/run_id未確認はHOLD。

## 静的検収
- 元LIT-ESの3ファイルのみ派生変更：`index.html`, `style.css`, `src/evaluation_panel.mjs`。その他元ファイルのbyte一致PASS。
- 新規3モジュール構文検査PASS（preview core、panel、evaluation panel）、Node既存回帰5本＋追加TEST1本 **PASS**。
- Container Chromium PlaywrightでローカルUIを試験しようとしたが、localhostへの接続は`ERR_BLOCKED_BY_ADMINISTRATOR`のため**実ブラウザの動作PASSとはしない**。
- これまで受入済みのR07-L3 Chrome合格は既存v0.4に対するものであり、今回の派生v0.1の実画面検収を代替しない。

## Macでの最終操作
1. ZIPをDownloadsへ展開し、その最上位フォルダへ移動：`cd ~/Downloads/LIT-P3-R06-3-001_v0.1_20261224_PRIVATE`。
2. `python3 -m http.server 8790 --bind 127.0.0.1`。
3. Chromeで `http://127.0.0.1:8790/lit-es-viewer/`。
4. 右A05パネル下部のTEST欄で、架空世帯1000・基準2.38・変更2.60 → **2380／2600／差220**。変更2.80 → 差420。負値は拒否、リセットで復帰。
5. 地図セルとGH案・A05選択を切替え、上部の既存評価・原単位根拠と分類が不変であること、TESTの値に実評価が流れ込まないことを確認。

## 成果と境界
Private ZIP `LIT-P3-R06-3-001_v0.1_20261224_PRIVATE.zip` 6,777,736 bytes、SHA256 `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c`。内部152 entries、ZIP CRC・151 source SHA PASS。Private Library `/LIT_R07_Private/Prototypes/`に保存しraw取得完全byte一致。

同梱物：独立派生LIT-AE/ES Viewer、JSコード/テスト、`VALIDATION_RUN.log`、`SOURCE_INTEGRITY.json`、`BROWSER_TEST_ATTEMPT.md`、PACKAGE_MANIFEST、図版入りHTMLとMarkdown技術報告・原図SVG。

**R06-3_STATIC_AND_NODE_PASS__MAC_CHROME_HOLD__REAL_A05_RUNNER_INTEGRATION_HOLD__DIRECTOR_GATE**。R06-4未着手。

![接続境界](SCENARIO_UI_FLOW.svg)
