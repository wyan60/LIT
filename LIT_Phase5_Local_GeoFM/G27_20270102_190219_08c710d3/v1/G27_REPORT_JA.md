# G27｜LIT統合研究版と技術凍結

Run `G27_20270102_190219_08c710d3`

## 統合の設計と不変範囲

Spatial Intelligence WorkbenchのG5 Private研究用基準版と責任者USER_ACCEPTEDを正式決定記録から確認した。G4 Single-port、既存LIT-AE・LIT-ES・LIT-LI、Knowledge Graph、Knowledge Agentは既存基準のまま。別版G27を研究用の読み取り専用入口にした。

Data Coreは資料・時点・権利と所在、Computation Coreは入力・モデル・出力の指紋、Knowledge Coreは事後証拠を担う。Viewerは検証済み集計と関係を内包し、ネットワークや元SQLiteに依存しない。AE・ES・LIは検証済みの公開可能な資料参照リンクから辿れる。

G5のルート台帳、Viewerオーバーレイ、検収記録等とG4 Single-portの仕様から計6ファイルを選択ハッシュし、試験前後の一致を確認。既存ポート・Runtime・DBの変更は0件。正式Workbenchへの適用はHOLD。

![図1｜LITのデータ・計算・知識と研究Viewerの境界。](G27_LINEAGE.png)

図1｜LITのデータ・計算・知識と研究Viewerの境界。

## データ・モデル・操作

G1–G7の資料受入、G8–G12の入力と実機学習、G13–G19の既存評価を継承する。2015建物／2017分光／2021農地筆の年次差と地形実測時点留保を表示。入力13枠×36幅、G12 Transformer 64D、2層4 heads、Q1/Q3の凍結済み二群同時モデル。

G20–G22の目的・モダリティ診断の科学的留保を継承。G23の5窓352中心・各3区分から頻度・集計模式図を表示し、同一区分隣接辺76.8〜92.0%、ブロック除外ARI−0.161〜1.000を表示する。全域地図や公式の景観意味付けは対象外。

窓または関係種別を選ぶと、表と方向付きの事後説明（局所ID／文書根拠）が更新される。元項目を見る導線で登録記録、時点、支持、独立性、Source/Run/SHAを確認できる。地域文字、128D、全域10m推論、他地域実証は未実施。

## 機械検収と独立した科学状態

凍結済みG26のJSON・CSV・グラフを実体SHAで照合。HTMLに内包したJSのCSPハッシュ、ファイル・フラグメント・参照記録、機密フィールド排除を検査。NodeのDOM契約試験で5窓、マスク済み研究出力の表示、関係種別フィルタ、根拠リンクを検証した。

コード・配布データ・復元手順・画像内包報告をv1.0として固定し、機械検収FREEZE_PASS。ブラウザ接続を試みたが環境制約で実表示はGUI_NOT_VERIFIED。Mac上で同梱Viewerを開き、Q3 B2と時点不一致を選ぶ1手順をREADMEに収録。

G14・G24の独立参照未取得と分類精度NOT_TESTEDを維持。局所区分PROVISIONAL、正式モデル・景観分類・Workbench適用はいずれもHOLD。G25はLIT全体の地域展開へ延期し、方法の一般化とモデル移転を分ける。

## 主要資料

- [Issue #86](https://github.com/wyan60/LIT/issues/86)
- [G5の正式受入記録](https://github.com/wyan60/LIT/blob/main/LIT_Master_Catalog/Phase4_G5_20270101/ACCEPTANCE_AND_ARCHIVE_DECISIONS_20270101.md)
- [G26事後Adapter](https://github.com/wyan60/LIT/tree/31a822ea3a010a88dafe1fa8528f5e6a1b804b64/LIT_Phase5_Local_GeoFM/G26_20270102_190219_08c710d3/v1)
