# K3-03 空間CV独立性・分離距離監査 v0.1
**2026-12-27｜LIT-KC-K3-03-INDEPENDENCE-001｜DESIGN_QA_CONDITIONAL_PASS／MODEL_FIT_NOT_STARTED**

## データと方法
K3-02のPrivate重複排除済み1440セルCSVを再利用。EPSG:32654/10mのrow/colで100m・250m・500mの決定論的5foldを再生成し、テストセルから非テストセルまでの最近傍ユークリッド距離をKD-treeで監査。0/50/100mのChebyshev距離バッファ除外について学習残存数と全15景観区分維持を確認。**モデルfit、予測精度、残差推定は未実行。**

| ブロック | 占有数 | 未緩衝最短距離 | 100m以内に学習セルがある検証セル | 100m buffer後の最短距離 | buffer後の学習数（5fold） |
|---|---:|---:|---:|---:|---:|
| 100m | 968 | 14.14m | 1067/1440 | 110m | 740–749 |
| 250m | 280 | 14.14m | 582/1440 | 110m | 958–988 |
| 500m | 72 | 14.14m | 295/1440 | 110m | 1045–1074 |

各blockは単一foldに割当てられるが、別foldの近接セルが存在する。**ブロック単位でのfold分割だけでは空間的な分離を保証しない。** 100m buffer適用で、今回の標本の最近接点は110m以上離れ、全15景観区分の学習例を保持。これは空間自己相関が消えたという証明ではない。

## 研究判断
250mをモデル比較の中心*候補*、100m・500mを感度候補とし、100m bufferを当面の試験条件候補とする。標本は167245有効セルのうち重複除外1440セルで、母集団代表性未検証。空間自己相関の距離減衰・fold景観別の安定性は今後の科学ゲート。NDVIは中間目的変数、最終EN01炭素密度ではない。

## 成果
- [詳細PDF（2ページ・図2点）](https://drive.google.com/file/d/1J7kQymeO8hdkUMQIfC2vCde5Iq07CokG/view)
- [図版埋込みHTML](https://drive.google.com/file/d/1rastzOdJT6M8rAZfzZJUOd2MqPygRYH4/view)
- [公開集計CSV](https://drive.google.com/file/d/1ngNLI_nRU-nrThX67FxNv2oOrAgHPffM/view)
- [Private完全ZIP](https://drive.google.com/file/d/1mdDlEQOw99dgVvj-wv8vprdOh9tRHpwA/view) : CSV・検査コード・PDF/HTML/MD・図原本・Run manifest・SHA一覧。**298438 bytes, SHA256 `017a2d23d841ec21f1cdd7d9b761b2ac364771017080ca956ae9b80e466fb26c`**、ZIP CRC PASS、Drive metadata size/SHA一致。
- Reportはユーザー抽出の実データのローカル監査。追加GEE Taskや認証済みRunの実施を主張しない。個別座標とfold詳細表はPrivate ZIP内のみ。

## HOLD
母集団との代表性、残差・変数の空間自己相関、CVモデルfitと独立誤差、景観条件別Formula係数科学採用、旧A05の歴史的Value/Rule/Run真正性、Phase2正式KC原本直接認証、K4/Viewer/Shadow移行。
