# G26 Knowledge Adapter v1

`python3 -B adapter.py --window Q3_B1` は公開可能な凍結スナップショットを照会する。出力は窓の局所区分と対象範囲全体の文書根拠。新規ビルドは既存Mac資料を所有者領域内に置いた状態で `lit/bin/python -B adapter.py --workspace ~/LIT --out <空の新規ディレクトリ>`。出力先は上書き禁止。

各資料の観測・作成時点を分離。JSONのnullは根拠未確認、CSVの空欄は対応するnull。既存SQLite、Viewer、学習、分類ラベルを更新する経路はない。
