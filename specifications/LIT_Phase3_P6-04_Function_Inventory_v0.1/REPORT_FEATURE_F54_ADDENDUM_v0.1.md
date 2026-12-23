# P6-04 棚卸し追補 F54：GEE版レポート機能の継承漏れ候補
2026-12-23｜実GEEコード・採用記録・印刷HTML・Phase2受入範囲を照合

## 発見と訂正
ユーザーが現在のLIT 1 Viewerを確認し「GEE版にあったレポート機能が見えない」と指摘。従前の53項目機能比較表は小地域カルテや技術報告を記録したが、**ユーザー向けのレポート生成・CSV出力・印刷**を独立機能として数えていなかった。F54を追記して54項目とした。元53機能版の技術報告は履歴として残す。

## GEE版の実装を確認
- `wyan60/note/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-06_Explorer/scripts/LIT-P1-06b_Explorer_Beta_v13.js`：`buildReportWorkspace()`、`レポートを作成`ボタン、`Z03`小地域、5/10/15分類レベル選択、景観構成・85指標・地域構造を参照するレポート、出力CSV群。ソースGit blob `a6b72e3fc3ac39edf94fa6b30252b3a254a08811`。
- `LIT-P1-06_Explorer/reports/LIT-P1-06b_Explorer_Beta_Acceptance_v13.md`：小地域レポート・CSV維持と明記。ただしCSVダウンロード回帰確認は未完。v13暫定採用、完全受入ではない。
- `LIT-P1-06_Explorer/reports/LIT-P1-06b_Report_Print_v04.html`：小地域レポート `LIT_Z03_Report_v04`のJSON/GeoJSONをブラウザで読み、景観構成等・地図画像をA4で印刷する独立HTML。Git blob `6694a57710e968e3b1595368b4861aaad1d00a44`。GEE版採用記録ではPDF印刷のExplorer統合は延期と明記。独立HTMLが存在することと統合済/ユーザー受入を区別する。
- **適用範囲**：GEE版のレポート対象はZ03小地域のROI内部分。全域や任意領域の同等レポートが実装済みとは言わない。

## 現在のLIT 1への移植状態
- Phase2 `ENV-07f1` MapLibre Viewer生成v1.1の`main.js`を回読：地図/分類/Z03/10m選択/Inspector/座標/opacity/fitは存在するが、レポート生成ボタン、CSV/PDF出力に対応する実装は確認されない。
- ただしPhase2 `ENV-07f2`固定地域カルテ統合UI、`ENV-07f3`任意領域統合UI、最終正式Release内部の実コードは今回のGitHub照会だけでは直接読めていない。**したがって、正式LIT 1で「完全未実装」とまでは断定しない**。ユーザー現行Viewerの目視と07f1ソースからの「継承漏れ疑い」を受け入れ、Release実体を確認する。
- 技術報告HTML/ZIPを残す「研究記録生成」と、Viewer利用者が地域を選んで出す「レポート機能」は異なる。後者の欠落を前者で埋め合わせたとみなさない。

## 再利用決定
F54 `RECOVER`。以前の53件 `FUNCTION_COMPARISON_REGISTER_v0.1.csv`を54機能へ追記。
1. **LIT 1**：GEEの`buildReportWorkspace()`、レポートデータ構造、CSV出力、印刷HTMLを回収。まず最終Release内の類似機能と現行Viewerの不足分を正確に比較し、最小移植で回復する（既存Viewer正本への直接上書き禁止）。
2. **LIT-ES**：MapLibreを継承して土地利用景観16区分をベース地図とする。レポート・CSV・印刷のUI/フォーマットは共通コンポーネント候補。ただしESはZ03/ES16型・同質景観ポリゴン、12評価指標・係数/シナリオ/Runの別データ契約を持つ。GEEの85指標レポートを名称だけ変えて流用しない。
3. **HOLD**：GEEのPDF印刷がExplorer本体に統合されていたとする認定、Phase2最終Release内のレポート機能の不在の確定、ES16の正式分類基準/係数の承認、レポート自動生成とAI解釈の実動作。

## 修正後の全体像
LIT 1で **マップ/選択 → 地域・景観カルテ → レポート → CSV・印刷** を継承すべき研究成果の流れとして明示。LIT-ESは **ES16地図 → 空間評価/原単位/シナリオ → ESレポート/エビデンス** に拡張する。LIT1とESは独立Viewer、UI部品は必要時共有。

## 追加確認（2026-12-23）：PDF延期の理由
研究責任者の回想により、GEE Explorer時代にはPDFを作れず、PDF出力はペンディングとしたことを明示確認。既存v13採用記録の「PDF印刷延期」と一致する。**Z03小地域レポート生成・CSV出力と、PDF出力は独立の機能・独立の受入状態**として扱う。印刷HTML v04の存在をPDF機能の成功・GEE本体への統合済みと解釈しない。F54 RECOVERの範囲はレポート生成・CSV、PDFはNEW/HOLD（実装と受入は未実施）。
