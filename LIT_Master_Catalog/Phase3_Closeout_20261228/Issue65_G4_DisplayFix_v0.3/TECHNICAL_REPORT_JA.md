# LIT Issue #65 / G4 — AE地図のZ03表示境界修正 v0.3

2026-12-28｜**派生版のみ実装・静的整合PASS、Mac GUI未検収**｜最小統合RC正式凍結ではない

## 問題と判断
AE・ESの景観ラスタ画像（EPSG:3857、1073×1007）は表示座標範囲・画素有効マスクが一致。AE元UTM格子の見かけ上の約0.918°の傾きは再投影に伴う正常な現象。AE原Z03ポリゴン32個とESの格子由来Z03表示境界43ポリゴンは表示対象が異なる。元のAE10m格子に由来するZ03表示マスクとESのZ03格子ポリゴンを表示格子で照合すると、共通の地域帰属画素1,009,113中、1,009,112画素が一致し、異なる地域IDは1画素のみ。

## 派生版の表示修正
- AE `data/zones.geojson`（原Z03・32地域）と正式10m格子・地域カルテデータはバイト不変。
- ES `z03_grid_boundary.geojson` の43ポリゴンを既存AEの32 Z03 IDにグルーピング。各レコードには原Z03の名称・ID・既往feature_uidを継承し、`display_only` と元の表示境界出典を付与。ESに有効セルのないZ03-3は `geometry:null`、地域項目・カルテ自体は保持。
- 追加ファイル `base/LIT-AE/data/z03_grid_display_only.geojson`、AE MapLibreソース `zones-display` と表示線 `zone-halo / zone-line` をこれへ切替。カルテ選択時の `region-highlight` の表示も新境界に追随。
- カルテの地域ID・原Z03原ポリゴン・集計・セル属性・クリック位置取得を維持。M01〜M06、ES、C9、評価結果を変更しない。
- 元の親ZIPにあった既存296ファイルのうち、変更したのはAEのJS 1ファイルとAEの`index.html` 1ファイルのみ。新しい表示境界GeoJSONを1件追加。

## 技術検証
| 項目 | 検収 |
|---|---|
| 既存親ZIPとの差分監査 | 変更2・追加1、その他294件バイト不変（PASS） |
| 原Z03の地域ID・地名 | 32/32保持（PASS） |
| ES43ポリゴンのZ03まとめ | 31非空地域、Z03-3空（PASS） |
| 区域ごとの表示ジオメトリ面積 | ES原ポリゴン合計と全区分一致（PASS） |
| AE有効セルとES表示区域の画素ID | 1,009,112 / 1,009,113一致（PASS） |
| AE JS構文 | Node `--check` PASS |
| Mac実機AE地図・地域選択・レイヤON/OFF・カルテ | HOLD。ローカルChromiumアクセスがERR_BLOCKED_BY_ADMINISTRATOR |
| G1 C9本物のMac SQLite / G2統合AE–ES GUI | HOLD、今回新規検収なし |
| G3 正式最小統合凍結 | HOLD・研究責任者判断が必要 |

## 修正前後図
元Z03原ポリゴンの赤線と、ES格子に合わせた表示境界の水色線を、同じAE細分類画像に重畳した図版：`G4_AE_BOUNDARY_BEFORE_AFTER.png`。現地地物位置の科学的正確性を証明する図ではなく、表示方式の差を示す。

## 一括Mac検収（ユーザー操作1回）
1. 派生ZIPを展開してその中の `viewer` フォルダで `bash diagnostics/G1_G2_G4_MAC_GATE.sh` を起動（標準Viewerのlocalhost起動）。
2. 統合画面を確認し、ブラウザのURLの `/index.html` を `/base/LIT-AE/index.html` に変えたAE派生Viewerを表示。Z03地域境界ON/OFF、Z03-7選択と地域カルテの一致、Z03-3空集合を確認。
3. G1端末ログの `C9 SQLite: PASS_PHYSICAL_READONLY` とレシートの状態を確認し、統合ViewerのAE×ES導線を一度確認。UI不具合があればスクリーンショットのみを共有。
4. Mac検収後にG4を最終判定。G1/G2とともに揃えばG3正式凍結の研究責任者ゲートへ進む。

## 保全
原本R04・ES・元のDB/評価・知識・係数等の更新なし。新しい派生ZIP・SHA256・コードと検証表をGitHub/Driveに登録し、再取得後SHA/ZIP CRCを回読する。独立Agent常駐実行ではなく、このターンで直接の技術作業。
