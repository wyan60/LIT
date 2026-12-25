# G3 v0.7 — 5モジュール最終整合性監査 v1.0
2026-12-25｜非破壊技術検証・正式科学承認なし

## 対象
G3 v0.7 Private ZIPに収録された M01・M02・M03・M05・M06。M04は研究責任者の方針で最後に実施。

## 結果
**18/18項目PASS**。32Z03×ES16の512景観面積、32Z03×27評価変種の864評価値・分母・原status、M05/M06の33空間単位・27変種定義が一致。全域ES16の構成合計は16,724,500㎡、全域面積との面積差は0。M02/M05の全域27評価値一致。欠測は0に変換せず照合。

親v0.6と現v0.7の差分を再検証。M05/M06の埋め込み評価データの変更は `units.ALL.comp` のみ。他モジュール、32地域、27評価変種、GIS、原単位、Runは変更なし。ZIP CRC・Manifest235件SHA、親版・現版ZIP SHA照合PASS。

## 検収範囲
ユーザーMac画面でM05全域1,672.45ha、M06のZ03-5葛原と回答名・68.59haの一致を確認。今回の18/18はプログラムでの横断整合性検査であり、Mac上の全域出力CSVの独立数値監査ではない。G2科学的監査・G3全体の受入・G4全6モジュールGUI・G5正式昇格はHOLD。M04は未実施。

## 保全
監査の詳細・検証コード・差分記録をPrivate Library `/LIT_R07_Private/G3_Validation/LIT-ES-G3-FIVE-MODULE-CLOSEOUT-001_v1.0_20261225_PRIVATE.zip` に保全。8,940 bytes、SHA256 `d5ed05a13ea651acc66b27afcd4e3efd57bae930a4447be776054cccf95ab449`。保存先から再取得byte一致。Private GIS・数値内訳はGitHubに公開しない。

![監査概要](AUDIT_OVERVIEW.svg)
