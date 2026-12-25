# LIT表示用語辞書 v0.2｜日本語表示修正とK14説明

2026-12-25。Private Libraryの93語・13分類v0.1を回読し、表示名のみ4件修正した新バージョン。**A05元ラベル／内部ID／係数／数値／承認状態は不変**。

## 表示名の4件差分

| source_key | 旧表示 | 新表示 |
|---|---|---|
| PR03_FieldLegacy | 露地畑作（旧藤沢係数） | **露地畑作（藤沢係数2012）** |
| PR05_CommerceLegacy | 商業 旧藤沢係数 | **商業 藤沢係数2012** |
| PR06_IndustryLegacy | 工業 旧藤沢係数 | **工業 藤沢係数2012** |
| EN02_legacy | 森林年間吸収 2012教材 | **森林年間吸収 2012NID** |

## K14の根拠と意味

A05 Privateの`TECHNICAL_REPORT_JA.md`、`VALIDATION_PRIVATE.json`、`workflow/INPUT_MANIFEST.json`を照合。K14は**過去に集計・保存されたZ03小地域単位の環境評価アーカイブ**を指す内部参照名（`K14_Z03_ENVIRONMENT_REUSE_PRIVATE.csv`、`K14_Z03_EN01_EN02_EN03_REUSE_PRIVATE.json`）。EN01炭素ストック・EN02森林年間吸収・EN03住宅年間CO₂にK14アーカイブ由来の既往診断値がある。現在のA04環境評価系列とは独立で、K14のポリゴン配分結果はない。K14という略号の**正式な展開名は未発見**。未検証の意味を創作して付与しない。

**原典注意**：EN02_legacyの原本`source_label`は「森林年間吸収 2012教材」のまま。表示名「森林年間吸収 2012NID」は研究責任者の指定に基づくものであり、旧教材と2012 NIDの原典同一性・係数系譜は未照合。科学的承認への昇格は行わない。

## 保存

`LIT-DISPLAY-TERMS-001_v0.2_20261225_PUBLIC.zip`、19,715 bytes、SHA256 `7cb74e07cba64fe850805bd62127f80418dcb69248c5070e4ca44166a1d48530`。Private Library `/LIT_R07_Private/Display_Dictionary/`保存。ZIP CRC・Manifest5件SHA一致。辞書CSV、JSON、全93行HTML、MD、SVGを収録。v0.1原本ZIPは不変。Viewer表示コードはこの工程では変更していない。

![データと表示名の分離](TERMINOLOGY_FLOW.svg)
