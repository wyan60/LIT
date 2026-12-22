# LIT Road Price Map Toolkit — v0.3.0（開発版）
ID: LIT-TOOL-ES-M02-001。ES-M02-A01から抽出する再利用可能なツール群。現時点ではワークフローと実装部品、証跡管理の標準化であり、本番価格面を任意地域で自動生成できる完成製品ではない。正式価格面は0セル。

## 入出力・段階別実行
入力契約：地域境界・ROI・年・対象路線価種別・CRS・縮尺・取得規約・利用許諾を明示。画像はSHA、格子ID、送出中心、画像取得時中心、日時、URL、縮尺、画素寸法を別フィールドで管理。取得時の実中心や利用条件が未確認なら不明として保留。公式線と画像を別系統に保つ。原属性の単位・倍率は承認までraw扱い。

- Capture: v0.1 map center、v0.2 grid centerの両方を回収。最新の格子送出コードを選択、個別取得は手動。元のグリッド生成は藤沢周辺固定ROI/対象市町であり任意地域向けにはパラメータ化が必要。
- Registration: 単画像の原登録コード回収、相対モザイク照合・合成を既存v0.2.1から再利用。回収したlegacyコードの依存ライブラリや固定パスはそのまま保存し、今回再実行しない。
- Candidate extraction: 新RGB候補マスク・連結成分・閉処理・細線化・vector graph。画像由来価格はNULL。候補の幾何・原属性は非公開。
- Validation: 公式線で位置残差と空間holdout検証。一律平行移動を自動採用しない。OCR候補は既存7方向出力を再利用し、相対配置から候補線へ近接照合。目読で正しい道路との対応を確認する前に価格を付けない。
- Official branch: 公式原本・CRS・行政界・単位・利用条件。公式変換済み線を再利用し、10m距離・次点余裕・Z03とFine15系列の集計は入力変更時のみ更新。
- Viewer: 40条件診断ControlとオフラインHTMLを再利用し、Mac本体組込は実機承認後。取得支援と評価表示は別Control。
- Export: 公開可能なコード・設定・集計・図版のみGitHub。非公開原本・空間データはLibrary/Mac。MD/図版入りHTML、図版原本、run manifest、採否、回読を必須にする。

[工程別Script参照・状態](WORKFLOW_STAGE_MAP.json)を工程の入口とする。台帳正本はMaster CatalogのSCRIPT/RUN/WORKFLOW/COMPUTATIONAL_ASSET_REGISTERであり、このマップはID参照のみ。既存版を複製しない。歴史的な処理の実コードが見つからない箇所（最初のモザイク作成・旧単独色抽出・9内部対応点の完全な元実装）は欠落と明示し、再構成版は原本と区別する。

## 現行の実行方法
リポジトリ公開コードと非公開ZIPを別管理し、作業ルートに各版フォルダ、private_inputs、private_v02、private_v03をmanifest記載の状態で配置する。パラメータ、出力先は新規版に変える。旧版は上書きしない。Python/GDAL/SciPy/NumPy/OGR。過去の単画像register.pyには geopandas/OpenCV/Shapely が必要。source provenance、配置、利用条件の違いに注意。

現行新規工程の例（同一入力での再処理は不要）:
    /usr/bin/python3 ES-M02-A01_v0.3/color_vector.py ES-M02-A01_v0.3/color_vector_config.json
    /usr/bin/python3 ES-M02-A01_v0.3/alignment.py ES-M02-A01_v0.3/alignment_config.json
    /usr/bin/python3 ES-M02-A01_v0.3/ocr_link.py ES-M02-A01_v0.3/ocr_link_config.json

実行前に Agent handoff gate の計画チェックを行う。登録済み同一fingerprint・出力SHA一致ならREUSE。コード／設定／入力／環境／承認条件変更はUPDATE。未実施はNEW。入力欠落・失敗同条件・未承認production処理はHOLD。自動オーケストレーターは未実装、既存工程の呼出しには各版のconfig/依存関係を使用。
