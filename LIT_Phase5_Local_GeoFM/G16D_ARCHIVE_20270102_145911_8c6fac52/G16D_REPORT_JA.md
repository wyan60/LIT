# G16D 小規模10mタイル推論技術報告

**MODEL_INPUT_PASS / TILE_OVERLAP_PASS**。既存C11派生分光・G7地物・G12 Q1二群同時投入モデルを使用。96中心、2タイル各64中心、重複32中心。追加学習0回。

## 64D埋め込みの重複一致（実測）

| 条件 | 比較 | 最大成分絶対差 | 最大cosine距離 |
|---|---|---:|---:|
| VISIBLE_NEIGHBOR | A_vs_B | 0.0 | 1.1102230246251565e-16 |
| VISIBLE_NEIGHBOR | A_vs_UNION | 0.0 | 1.1102230246251565e-16 |
| TARGET_HIDDEN_GEO_CONTEXT | A_vs_B | 0.0 | 1.1102230246251565e-16 |
| TARGET_HIDDEN_GEO_CONTEXT | A_vs_UNION | 0.0 | 1.1102230246251565e-16 |
| NO_CONTEXT_BLIND_CONTROL | A_vs_B | 0.0 | -2.220446049250313e-16 |
| NO_CONTEXT_BLIND_CONTROL | A_vs_UNION | 0.0 | -2.220446049250313e-16 |

各成分許容差 atol=3e-5、rtol=2e-5、cosine距離<=1e-6。3条件×2比較。

## 科学的・来歴上の制約

C11の10m派生製品を既存検証の範囲で再利用。ネイティブ20mバンドの元画素別寄与は再構成していない（本技術試験では非停止）。G14の独立境界はなく、景観分類精度はNOT_TESTED。全域推論は未実施。

原座標・64D個別配列・重みはMac restrictedに残す。GitHub/Drive保存検収は別ゲート。

## 系譜

- Checkpoint SHA256: 01fe78afa04c5efa5d049b651c1e40bae307e62fba085079c8e7499f12afee35
- Input QA SHA256: 077e11045d86768f1ac2388ebad4b8f16f07958a50e2ad1a5def4fcfae118728
- Inference result SHA256: 8c6fac5259242b8b25aae409eff72aa68a919ffd63c01abe8435f809f1fe5afa
- Original QA CSV SHA256: eb793a752365bd7884d02fc5c1fa25aeadbe70d1579cb2caafa17945655e7d5b
- [C11 technical report](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md)

