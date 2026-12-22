# LIT Viewer診断モジュール v0.2.1（正式価格面ではない）
Mac実装の既存roadprice.jsと本体を上書きしない。本モジュールは追加Control。
1. Private ZIPを既存LITから独立した版付きディレクトリへ解凍し、viewer_v021のPNG40枚とoverlay_manifest_PRIVATE.jsonをローカル配信ルートの非公開ディレクトリにコピー。公開Git repo・外部ホストへ配信しない。
2. roadprice-diagnostic-v021.mjsを既存ソースの新規ファイルとして置く。既存MapLibre mapの初期化後、local manifestを読み、installRoadPriceDiagnostic(map, manifest, './private_diagnostics_v021')を呼び出す。既存capture controlは保持。前提: manifestとPNGへのアクセスがローカルHTTPのみ。
3. MapLibreを起動し8距離×5位置ずれ条件、色・件数の切替、元地図との整合、削除操作を確認。既存のZ03・セル選択・路線価地図送出の機能を回帰試験。実データの外部通信がないこと確認。実機の構成に合わせるまで正式導入しない。
Node DOM/Map stub試験40条件成功。MapLibreの実ブラウザ試験未実施。実地位置精度の検証ではない。画像sourceの幾何近似誤差はoverlay_validation.jsonを参照。
