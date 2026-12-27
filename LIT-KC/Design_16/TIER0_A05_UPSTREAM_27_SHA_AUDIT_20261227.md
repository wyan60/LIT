# Tier 0 — A05上流入力27件の実体SHA監査（2026-12-27）

**26/27入力の元ファイルSHA256直接一致／1件未アクセス／SHA不一致0件**。

A05原本の `workflow/INPUT_MANIFEST.json` が宣言する27件を、既存Private LibraryのA02/A03/PR03修正版/A04原本ZIPの実バイトと内部ファイル、Google Drive Phase1正式アーカイブのZ03境界10m GeoTIFFと照合。各ファイルのサイズとSHA256の双方を検査した。

- **26件：BYTE_VERIFIED**。うち4件は原本ZIPそのもののSHA一致。他はZIP内のCSV・GeoTIFF・GeoPackage・JSONなどの実バイト一致。
- **Z03境界10m TIFF**：Google Drive `LIT-P1-07_Phase1_Local_Archive_v01/data/LIT-P1-02c_Z03_H27/LIT-P1-02c_Z03_H27_10m.tif` を直接取得。6,964バイト、SHA256 `95a9686b4389da4aaaa8c7c5e1b90ae326b694838486014003a254cc3b467f45`、A05のINPUT_MANIFESTと完全一致。
- **1件：NOT_ACCESSED**。C11 `C11_Landscape_5_10_15_2017_10m.tif`、期待75,119バイト／SHA256 `cb3862f6185029ca2c4c16852103bdcd3a2257d45beb416734462297489597f8`。接続済みC11/C12完全版とPhase1保存先等の名称・階層を調査したが同一原本実体は取得できていない。「存在しない」や「SHA不一致」ではない。
- **0件：MISMATCH**。

このPASSは**A05が宣言した上流入力実体の保存・参照来歴**を証明する。旧A05の392,877結果行を実行した主体・時点・各行Value/Rule/Run IDを認証したことにはならない。既存36系列の行単位 `ROW_VERIFIED` はHOLD。T4の1地域PR01新規診断Runは旧結果へ遡及割当てしない。Phase2正本の直接照合、実組織認証、科学的正式採用、実稼働shadowはNO-GO/HOLD。原本SQLite・A05・Viewerは無変更。

成果：27件の非公開照合CSV（入力キー・期待SHA・実体所在・状態）、検証コード、JSON、図版HTML/PDF、SHA一覧を非公開Google Driveで別版管理。次工程では未アクセスのC11指定10m TIFFの既存原本の所在を限定探索し、見つかった場合だけ直接SHA照合する。研究責任者検収ゲートで停止。
