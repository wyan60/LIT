# G27-E PCA-RGB 静的補遺 v1.1.0

既存G27-E v1.0への別版補遺。ViewerやWorkbenchへの組込みは行わない。公開可能な図は4×4中心ブロックの16中心平均で、G23はブロック内の最多局所ID。同率の場合は最小ID。

- PDF・自己完結HTML・MDとPNG/SVGを収録。
- PCA_RGB_NORMALIZATION.csv は条件・PCごとに寄与率、累積率、分位点、対称幅、正規化と量子化の範囲、クリップ数を記録。
- Mac閉域版 G27E_PCA_RGB_PRIVATE.html は元Runの restricted/ にある。8×12の相対配置を使用。学習済み64Dや原座標は元のMac閉域資料で管理する。
- 計算再現には同じ固定資料と同等のPython環境が必要。build_rgb.py は新規Runへの出力を想定し、INPUT_LOCK.jsonを既存の出力へ上書きしない。
