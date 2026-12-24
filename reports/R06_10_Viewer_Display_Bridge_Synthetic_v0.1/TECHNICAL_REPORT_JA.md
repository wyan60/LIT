# R06-10 合成APIから表示層への独立接続準備 v0.1

2026-12-24 JST｜**SYNTHETIC DISPLAY BRIDGE 19/19 PASS / R06-9 JS 7/7 REGRESSION PASS / DIRECTOR GATE**

## 範囲とREUSE
研究責任者の「ok、そちらは正本を保管とのことです。次へ行きましょう」を、R06-9合成API契約の限定ACCEPTとR06-10への着手指示として受領。R06-9 ZIP（SHA256 `62f00726e50b3ea28560581c0dfe8937f88c36883581b5c7a06b4be5b527e5b9`）を実体回収し、従前`viewer_adapter.mjs`をバイト不変でREUSE。R06-3 Private ZIP（SHA256 `4124b7849562e10d2ad6bd308409d1b54034bfbc27e3a802190d6d5a43ce826c`）の`scenario_preview_panel.mjs`を直接参照・ハッシュ確認したが、非公開Viewerの配布・上書きはしない。

## 新規Display bridge
`src/display_bridge.mjs`はR06-9アダプターの応答検証関数を再利用し、固定合成fixture ID、schema、provenance、科学的未承認、未接続状態、数値書式とdelta一致、結果SHA形式、dirty/reuseノードを確認。不一致応答は`HOLD`として値を表示せず、前回値も持ち越さない。DOMには`textContent`だけを渡しHTMLとして解釈しない。合成API応答2 JSONはR06-9の検証済み合成結果から取得。**通信サーバ・正式Viewerへの実配線・実Run保存は行わない**。

## 試験
- **新規Node検査19/19 PASS**（合成表示、ステータス遷移、誤出典/偽科学承認/実データ偽装/デルタ改ざん/SH A異常/不正応答拒否・値非表示を含む）。
- **R06-9旧JS7/7 PASS**。
- 合成`scenario_preview`：2380→2600、差+220。`dependency_preview`：A/AB/TOTAL再計算、B/C再利用。
- これらは**独立JavaScript単体試験**であり、Chrome/Safariでの実画面操作やPythonとViewerの双方向通信試験ではない。

## 成果・保存
`LIT-P3-R06-10-001_v0.1_20261224_PUBLIC.zip` **12,443 bytes** SHA256 `aa784ee99e9c23da83eaf83b1a3282e817a81e16ed8c6286a1be71476fbbc657`。Private Library `/LIT_R05_Private/`保存、raw再取得バイト一致。ZIP全15メンバーCRC PASS、PACKAGE_MANIFEST記載14ファイルサイズ/SHA一致。コード・合成fixture JSON・19+7テストログ・入力/環境Manifest・SVG・図版HTML・MD・保留判断を収録。

## HOLDと停止
A05原ZIPのSHA/CRCは先行検収PASS。一方、**Mac原単位SQLiteのSHA/schema・A05最終結果27行のvalue_id/rule_id/run_id系譜**、正式Viewer配線・実ブラウザ・実データ計算・科学的承認は未確認。既存A05、GIS、係数DB、正式Viewer、R06-3のPrivateコードは変更していない。

**R06-10_SYNTHETIC_DISPLAY_BRIDGE_19_NEW_7_REGRESSION_PASS__REAL_VIEWER_A05_SQLITE_HOLD__DIRECTOR_GATE**。次工程未着手。

![独立合成表示橋渡し図](figures/BRIDGE_FLOW.svg)
