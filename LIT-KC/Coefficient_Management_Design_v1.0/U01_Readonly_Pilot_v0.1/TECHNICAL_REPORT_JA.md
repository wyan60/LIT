# U01 原単位・評価系列一覧 — 独立読取専用試作 v0.1

日付：2026-12-28　種別：Phase3最小統合版 Bundle B 技術成果
状態：**PUBLIC-SOURCE REUSE / STATIC 10-OF-10 PASS / BROWSER GUI HOLD / FORMAL RELEASE HOLD**

## 成果
- [自己完結HTML一覧](index.html)
- [固定36系列JSON](series_snapshot.json)
- 参照原本：`D1g_Code_Input_v0.1/D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv`（Git blob SHA-1 `fc9d78dea7b742f2858c7c25fac9b2244fb908bc`）。
- 旧ES/G3/rc7 Viewer、原単位DB、Knowledge Core、過去A05結果は**一切変更しない**。
- U01のみ独立ファイルとして実装。U02詳細/U03来歴の正式開発ではなく、選択系列の**既存公開コード証拠概要**を補助表示する（歴史的Runの新規証明ではない）。

## 現状
12基本指標、36評価系列（A05の27系列とA07/A08の9系列）を表示。EC/PR/EN、コード証拠区分、検索による絞込、キーボード操作での系列ごとの既往コード入力・出典・原単位分母を閲覧可能。すべて`NOT_APPROVED`、`phase2_actual_computation_binding=NOT_VERIFIED`を保持し、計算や正式DB接続は存在しない。画面上の数字は既往モデル記録からのみ表示し、実原単位の自動選択はしない。

## GitHub保存後の静的回読検証
1. 固定系列数=36 PASS
2. 系列キー一意36 PASS
3. 基本指標数12 PASS
4. 科学状態は全36系列NOT_APPROVED PASS
5. Phase2実計算結合36系列NOT_VERIFIED PASS
6. 外部JavaScript参照なし PASS
7. ネットワーク・書込API呼出しなし PASS
8. 元原本blob識別子を表示 PASS
9. 自己完結データ36系列同梱 PASS
10. 行のキーボード選択を実装 PASS

試験はGitHubコネクタによる保存後原文回読と静的チェック。**ブラウザ描画、操作性、Mac GUI、CSV原本の実DB/Run証拠の独立検収ではない。** Git blob SHA-1はファイル識別子で、実データSHA-256として表示しない。

## 次の統合作業（不要な細部確認を省略）
- Bundle B：既存rc7に触れず、U01の機械・GUI受入、M04不一致を別版で修正・回帰確認。U02/U03には根拠が証明された部分のみ展開。
- Bundle A：D1h Python実CSV照合・Mac Phase2原本は利用可能な保存先から選択取得。取得不可はACCESS_HOLD。
- Bundle D：この成果の図版入り技術報告/PDF、正式Google Drive保存・現物SHA回読、Master Catalog登録は未実施。**完全な保存検収と認定しない。**
- 最終の正式Viewerマージ・科学採用・本番公開は研究責任者ゲート。自律Agentが勝手に移行しない。
