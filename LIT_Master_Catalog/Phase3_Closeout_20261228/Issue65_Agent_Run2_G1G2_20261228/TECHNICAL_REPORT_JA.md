# LIT Phase3 Issue #65 — G1・G2実体再検証とG3引継ぎ報告

実行ID: `I65-G1G2-20261228-R02` ／ 実行記録: 2026-12-28T17:24:00+09:00〜2026-12-28T18:17:27+09:00（JST）／ 実行方式: 現在のチャット内で直接検証（常駐独立AgentやMac遠隔アクセスではない）

## 1. 今回実際に実行した処理
- GitHub正本 `LIT_Master_Catalog/README.md` と `MANAGEMENT_POLICY.md` を最初に確認。次にIssue #65のG1/G2/G4/G3計画・G4-A/B判断・残課題・既往実行報告を再取得。
- PRIVATEのG4派生RC v0.3の**現物ZIP**を取得済みローカルキャッシュで再検査。SHA256 `af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b`（既往登録と一致）、Driveからの既往再取得同一バイト検査PASS。ZIP 304 member/CRC PASS。**原本DBの混入なし**。
- `test_gate65_contract.py` による独立データ契約19/19 PASS。AE/ES Z03 ID 1〜32一致、地区格子数32/32一致、各地区27評価系列、Z03-7「打戻」、Z03-3 0セル、未承認状態、欠測301件の保持を確認。
- ES `tests/*.mjs` の既存9テストスイートを改めて直接実行、すべてPASS。Shell同期契約30件以上、Z03 32名称・既存JS/Python/Bash構文の試験PASS。**これは過去の合成GUI PASSではなく、今回の実行ログである。**
- C9 `c9_connect.py` を一時隔離ディレクトリ内で実行。原本不存在および意図的SHA不一致の両方を安全拒否し `snapshot_written=false`・出力なし、5/5負試験PASS。DBもコード原本も試験後SHA不変。
- Chromium/Playwrightで実際に3画面（AE Viewer、AE–ES Bridge、ES Shell）へlocalhostアクセスを試行。3件とも `ERR_BLOCKED_BY_ADMINISTRATOR`。**実ブラウザGUIはこの環境で未検証**であり、PASSに格上げしない。

## 2. 検収結果

| 区分 | 判定 | 注意事項 |
|---|---|---|
| G1/正式DB | **ACCESS_HOLD** | Macの実DBはこの実行環境から不可。原本SHA・Value/Rule/Observation/Sourceの実JOIN検収なし |
| G1/負試験 | **5/5 PASS** | 原本不存在と不一致SHAを拒否・DB無変更 |
| G2/データ契約 | **19/19 PASS** | Z03 32件一致・27系列/地区・旧A05欠測301・NOT_APPROVED保全 |
| G2/既存ESテスト | **9 suite PASS** | test_grid・R02・R03・R05・P6・P8・UX02・Workbench・UX03 |
| G2/既存Shell | **PASS** | 同期契約30+・Z03名称32と打戻・JS/Python/Bash構文 |
| G2/実ブラウザ | **ENV_BLOCKED** | Chromium localhostアクセス3画面がERR_BLOCKED_BY_ADMINISTRATOR |
| G4-A/境界表示 | **USER_MAC_PASS** | 2026-12-28の研究責任者スクリーンショットによる既往確認を再利用 |
| G4-A/地域選択 | **MAC_HOLD** | Z03-7選択ハイライト・Z03-3空表示をMacで一括確認 |
| G4-B/元AE ROI | **RESEARCH_HOLD** | S03/S06の35セル差など原因未解明、Phase3非阻害 |
| G3/正式凍結 | **HOLD** | 研究責任者判断は未実施 |

## 3. 安全性・来歴の境界
- Mac正式Phase3原本 `lit_coefficient_registry_v02.sqlite` のSHA指定値 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85` とPhase2原本 `lit_fujisawa_knowledge.sqlite` のSHA指定値 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd` は**記録上の期待値**。この実行では原本の実バイトを取得していない。
- 旧A05の歴史的行別Value・Rule・Runを新規認定していない。Phase2↔Phase3の意味的IDリンク0件、科学的原単位採用0件の現状を維持。欠測NULLを0にしない。
- G4-AのMac地図表示PASSはユーザーの既往検収を再利用。Z03-7地域選択・カルテ・ハイライト、Z03-3空表示はG2最終Mac GUIと一括確認。G4-B（原Z03・UTM・S03/S06 ROIの35セル差）は研究HOLDのまま、凍結を阻害しない。
- 既存正式AE/ES分類・SQLite・A05・Viewerは無変更。今回は新しい実装差分なし、**テスト・監査・報告だけ**を新規作成。

## 4. G3に向けた検収停止点
G1正式実SQLiteのSHA/quick_check/FK/WAL/SHM/実Value–Rule–Observation–Sourceレシートと、G2のMac実GUI（AE–ES Z03引継ぎ・Z03-7/Z03-3・M01〜M06等）に限って、一回の実機検収パケットとして確認する。結果が得られるまで**G1/G2/G3はHOLD**。研究責任者の正式凍結・外部公開は行わない。

## 5. 証拠ファイル
`G2_CONTRACT_TEST_RESULTS.json`、`G1_FAIL_CLOSED_TEST_RESULTS.json`、`GATE_STATUS.csv`、`gate65_browser_result.json`、`test_gate65_contract.py`、`test_c9_failclosed.py`、`G4_AE_BOUNDARY_BEFORE_AFTER.png`（既往図版引用）と成果manifest・SHA256SUMS。
