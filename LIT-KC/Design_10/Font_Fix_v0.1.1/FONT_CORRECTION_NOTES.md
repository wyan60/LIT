# Design_10 PDF 図版日本語フォント修正 v0.1.1

修正日：2026-12-26

- 修正対象：`FIG01_RUN_LINEAGE.svg` 由来のPDF埋込図版のみ。
- 原因：旧SVGの `font-family:sans-serif` による環境依存の日本語グリフ欠落・文字化け。
- 修正フォント：**Noto Sans CJK JP**。SVG内部の指定：`font-family:"Noto Sans CJK JP",sans-serif`。
- 日本語PDF本文フォント：ReportLab CID **HeiseiKakuGo-W5**（旧版から変更なし）。
- 修正方法：CairoSVGにて日本語が正しく描画されたPNGへ再生成し、PDFに埋め込まれた旧画像だけ置換。図版はラスター化しているためPDF配布時にフォント追加インストールは不要。
- 検証：PDF 1ページ維持、旧版との抽出本文完全一致、170dpiレンダー目視で日本語読取PASS。
- 旧版PDF/図版は残置。評価数値、文章、診断Runner、原本DB、Viewerは変更なし。
- 注意：SVG版を別環境で表示する場合はNoto Sans CJK JPが未導入なら代替フォントで表示される可能性がある。PDF版は固定された日本語グリフのPNGである。
