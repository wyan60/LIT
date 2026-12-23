# R02 v0.2.1 MapLibreインストーラ修正・検証
2026-12-23｜ユーザーMac実行エラー対応｜**MOCK_INSTALL_PASS / REAL_NPM_PENDING / BROWSER_HOLD**

## 症状と原因
ユーザーのMacで `python3 install_local_maplibre.py` が `unsupported operand type(s) for +: 'PosixPath' and 'str'` を出して中断。その結果MapLibre vendorファイルが生成されず、Viewerは静的地図表示のままだった。既存Node座標11/1716、分類108/Z03 testsはPASS。

v0.2の実コードを確認したところ以下の問題があった：
1. `open(dest/name+'.tmp','wb')` が `Path + str` となりTypeError。**`open(dest/(name+'.tmp'),'wb')`** に修正。
2. `tempfile.TemporaryDirectory`を抜けた後に `sha(tgz)` を実行していた。展開一時ファイル削除後にFileNotFoundErrorとなるため、**`tgz_sha=sha(tgz)` を一時ディレクトリ内**で計算し、出力JSONでその値を使用。
3. `vendor`フォルダは最初に`mkdir(exist_ok=True)`を実行（未展開時の防御）。

## 再検証
- Python `py_compile` PASS。
- ネットワーク・本物のMapLibreを使用せず、3つの公式distファイル名を含む**模擬npm tarball**を返す一時npmスタブを別テストディレクトリに生成。インストーラを最初から最後まで実行し、`RUNTIME_SHA256.json`の3ファイルとtarball SHAを検証、PASS。2回目の起動は既存vendor上書き拒否、PASS。
- 元のNodeテストも再実行、11座標・1716格子・108サンプル・167245 mask・GH50=2121/GH75=1502・619差分・Z03=31/43、PASS。
- 新しい独立ZIP `LIT_ES_R02_Viewer_v0.2.1_BOOTSTRAP_PRIVATE.zip` を作成。**382311 bytes / SHA256 837ebd57afd88cbe49b7f6a1443903f1109c8bd6ea09eaa976900e32a114225e**、20実ファイルをmanifestでSHA/サイズ照合、ZIP CRC PASS。
- Private Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.2.1_BOOTSTRAP_PRIVATE.zip` に保存。
- **本物のnpm registryへのアクセス・本物のMapLibre動的import・実ブラウザ・Worker/WebGL動作は今回未実行**。模擬テストの成功をMapLibre実画面PASSと混同しない。

## Macでの最小修正
すでに展開したv0.2の`lit-es-viewer`にいるなら、`Ctrl+C`でHTTP serverを終了し、以下を実行する。新規ZIPへ移動して再展開してもよい。

```bash
python3 - <<'PY'
from pathlib import Path
p=Path('install_local_maplibre.py')
s=p.read_text()
assert "open(dest/name+'.tmp','wb')" in s
assert "'npm_tgz_sha256':sha(tgz)" in s
s=s.replace("open(dest/name+'.tmp','wb')","open(dest/(name+'.tmp'),'wb')")
s=s.replace("with tarfile.open(tgz,'r:gz') as tar:", "tgz_sha=sha(tgz)\n  with tarfile.open(tgz,'r:gz') as tar:")
s=s.replace("'npm_tgz_sha256':sha(tgz)","'npm_tgz_sha256':tgz_sha")
p.write_text(s)
print('Patched v0.2 installer → v0.2.1 logic')
PY
python3 install_local_maplibre.py
python3 -m http.server 8766 --bind 127.0.0.1
```
ブラウザで `http://127.0.0.1:8766/` を開き直し、左欄の`MapLibre GL JS 6.22.0・ローカル同梱・地図操作有効`を確認。静的地図モードのままならブラウザConsoleの最初のエラー、`vendor/`の実ファイルを診断。GH50/75・Z03・ズーム/パン・Inspectorを実測する。旧Phase2正式Releaseへの変更はしない。

## 工程判定
**R02: installer fix independently verified; runtime/browser still HOLD; R03 not started.** 本v0.2.1はv0.2を上書きせず別版保存。未承認分類・色はそのまま。
