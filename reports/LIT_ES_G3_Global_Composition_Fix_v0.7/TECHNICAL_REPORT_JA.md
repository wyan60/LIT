# G3 v0.7 — 全域景観構成の正規コード修正
2026-12-25｜技術検査PASS／Mac GUI・科学的承認HOLD

## 修正理由
5モジュール監査でM05/M06の全域景観構成の面積保存不一致を検出。全域レコードが連番1〜16を使い、ES16分類コード（1,2,11,12,21,22,30,40,50,60,71,72,80,91,92,160）と食い違っていた。

## 実装（別版・非破壊）
G3 v0.6を入力し、既存32 Z03地域にある正規16コードの景観面積をコード別に合計。M05/M06の埋め込み全域レコードのcomp配列だけを変更。旧版v0.6、地域データ、27評価変種、原status、GIS、係数、M01–M04、地図コードを不変とした。

全域分類済み面積は1,672.45ha。修正前の全域景観内訳合計268.96haから、修正後は1,672.45haへ一致し、面積差0ha。

## 技術検査
元v0.6のZIP CRC・Manifest検証、修正対象以外の元全ファイルのbyte不変、32地域と27評価変種・元status不変、M05/M06全域レコード一致、出力ZIP CRC・Manifest235件SHA、M05/M06 JavaScript Node構文、Private Libraryからの再取得bytes一致PASS。新規ES評価計算はしていない。

## 成果・限界
Private成果 `LIT-ES-G3-INTEGRATION-001_v0.7_20261225_PRIVATE.zip`（10,191,740 bytes）、SHA256 `6b65e26caa6dcba42b7ef63cbf42a1f52a74b2972918ca514a4cec9cf286b4e3`、Private Library `/LIT_R07_Private/Integrated_Viewer_G3/`。Private数値分布やGISはGitHubには掲載しない。

**MacでのM05全域HTML/CSV・M06全域面積回答の再検収、G3全体、G2科学監査、G4全6モジュールGUI、G5正式昇格はHOLD。M04本格計算は最後。**

![非破壊修正の構造](G3_V07_FIX_DIAGRAM.svg)
