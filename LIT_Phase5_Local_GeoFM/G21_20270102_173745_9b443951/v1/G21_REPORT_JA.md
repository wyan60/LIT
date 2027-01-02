# G21｜表現の質と地理情報寄与

Run `G21_20270102_173745_9b443951`

## 同じ評価条件で候補を比較

G20の正式保存済みQ1〜Q3数表をそのまま読んだ。GEO中心化ランクが上昇したQ1でraw MSEとraw MAE、Q3でraw・scaled MSEが悪化した。Q2はランクが下がった一方、4種類の誤差が改善した。

軸標準化ランクは3/3で低下。地理4近傍回収率はQ2のみ+0.60ポイント、地形との対応はQ1・Q2で低下。rank単独で候補を選ばず、同じheldoutでCONTROLとAUXを並列研究候補に残した。

G19の密なG12 CONTROLではQ3の窓平均差が全変動の61.3%。農地筆・地形の残差関連は窓で異なり、建物は一部で支持が不足する。AUXの同じ密窓の比較と地物寄与は未検証で、候補間の空間性能の優劣は確定していない。

![図1｜同一foldのGEO誤差と中心化有効ランクの差。](G21_PAIRED_DIAGNOSTIC.png)

図1｜同一foldのGEO誤差と中心化有効ランクの差。

## 根拠

- [Issue #85](https://github.com/wyan60/LIT/issues/85)
- [連続実行規程](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G20_TO_G24_CONTINUOUS_AGENT_EXECUTION_POLICY_20270102.md)
