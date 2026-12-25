# G3 v1.0-rc4：案1幅調整の反映修正

Macでrc3版表示ながらrc2相当の列幅が確認された。親HTMLのCSS参照は `shell.css` 固定であり、ブラウザキャッシュが原因候補。ただし確定ではない。rc4のCSS URLを `shell.css?v=g3-rc4-option1-width-20261225` に変更し、列幅を左19fr／中央57fr／右24fr（左右最小190/245px）と明示。元評価、GIS、M01-M06変更なし。ZIP CRCとManifest253ファイルSHA PASS。Private Library保存・再取得済。Mac GUI未検収。

SHA256 `9c574ce2fb5d0c7de627747efccb5865091e6d180136ef0a33eeaed378be751b`。
