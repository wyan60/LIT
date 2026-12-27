# K3-01 限定1,500セルGEE Export実体監査 v0.1
2026-12-27 | LIT-KC-K3-01-EXPORT-AUDIT-001 | **QA_PARTIAL_PASS_DUPLICATES_FOUND**

## 監査対象と実測
利用者がGEE Code Editorの限定抽出Taskから取得しアップロードしたCSV `LIT_K3_01_2017_10m_LIMITED1500_v0_2.csv` を、ローカルで直接読取・SHA256照合。**641178 bytes、SHA256 `b4f9c13ed6766c9e06a89cd3bfb0923dd7521a0d0e19260fb8dc53a1893d81c1`**。
- 1,444行、19列。上限1,500以下（sample numPixelsは近似）。各列欠損0。
- `row,col,grid_id`、10m UTM中心座標の整合は1,444/1,444 PASS。
- Fine15 15分類すべて出現、PC2/5/10/NDVIの数値全て有限。
- **固有grid_id 1,440件**。余剰重複4行は全19列完全一致。ID **6639, 30585, 104833, 86687**。値の競合なし。
- NDVI実測範囲 **−0.0750883〜0.7247425**。
- これは本データのCSV固有行検査であり、元GEEの167,245セル全件ID一意性とは異なる。

## 監査決定
元CSVは改変・上書きしない。重複IDについて最初の行を採用した **1,440行の派生CSV** をPrivate Driveに別版保存。現在の1,440件を空間CVの科学的代表サンプルと呼ばない。sample由来の4重複の生成機序とGEE Taskの独立ログは未確認（HOLD）。

## Private保存先
- [監査証拠ZIP](https://drive.google.com/file/d/1V_ylyRm8Eo4Gxbq6KFu6zWj4RTAn30A1/view) 91,031 bytes SHA256 `7cadb93307d4ab9c94ef113541600df5c1d8b08269fbe41b96f2231e6b032357`、ZIP CRC PASS。
- [重複除外1,440行CSV](https://drive.google.com/file/d/1gYTl_M7Cs7k518Duh9XfytRTMRbKpaQ4/view) SHA256 `a866575a509a328c819b8b5ec0b1178d618cd6519678df5c19730932714d75a1`。
- [監査JSON](https://drive.google.com/file/d/1sBTJMcpC2L0NpXaKaYjhKcx5StGIwpKo/view)。
- Driveは新規ファイルとして作成し、メタデータのサイズとSHA256を作成時の計算値に照合。

## 残HOLD
実Taskログの独立Run認証、サンプルの空間代表性、景観区分ごとのfold十分性、空間ブロックCVの実施、関数の科学的採用、正式DB・Viewer・shadow。全セルExport禁止は維持。

## 次ゲート
データ抽出時の重複原因を追跡し、研究用セル抽出契約に `grid_id` 一意性Fail Closedを必須化。データや正式評価値は変更せず、次の研究責任者判断待ち。
