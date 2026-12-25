# LIT-ES M01 景観階層・面積データ監査 v0.1（2026-12-25）

**実データ監査PASS／ES16から大・中区分への正式クロスウォークはHOLD／Viewer原本無変更**

## 確認した原本

親Private Viewer `LIT-ES-MOD-IMP01-001_v0.1_20261224_PRIVATE.zip`、実体SHA256 `0acfa1a3fcadc396852339f0185fdf6089eb34ef5edfcf47b9de6af35e0b40cb` を検証。LIT-AE `data/metadata.json`・`grid_attributes.i32`、LIT-ES `data/class_legend_DIAGNOSTIC.csv`、GH50/GH75の`class16_*_utm54_u16.bin`、`r07_p2_z03_profiles_PRIVATE.json`を読んだ。公開GitHubに空間座標・Z03別非公開評価値を転載しない。

## 分類体系

- **LIT-AE**：Major5・Small10・Fine15を定義。167,245有効セルの実レコードで、Fine15の15種類はそれぞれ一意に大分類5・中分類10へ対応する。対応はPrivate側の元属性から抽出してCSV保存。
- **LIT-ES**：GH50/GH75の独立した16景観型。GH50ではコード160（施設農業候補）が2,121セル、残りのうち3,211セルの分類コードがAE Fine15と異なる。GH75はコード160が1,502セル、残りのうち3,220セルが異なる。よって**ES16＝AE15＋施設農業という単純な1段階追加ではない**。
- **Z03**：32地域×16型×GH50/GH75＝1,024構成レコード。32地域×2案の**64/64**で各Z03の分類セル数と区分別セル和が一致。Z03-3は0有効セル。

## M01表示の実装判断

| スケール | 確認済み面積表示 | 保留 |
|---|---|---|
| 全域 | ES16 GH50既定の面積haと構成比、GH75参考分布 | ES16と大5・中10を同一系列の上下階層と断定しない |
| Z03 | 原Z03名・対象分類面積ha・16区分構成比 | 人口・世帯・建物の元年次・空間単位・算定方法の検証 |
| GH同質ポリゴン | 原A02面積・16景観型・ID。GH75は参考主題図 | GH50の既存32件以外の全件主題図は未実装 |
| AE元階層 | 大5・中10・細15を**AEの別系列**として表示可能 | ES16からの換算・混合集計の正式契約 |

M01は「地域名・面積・対象スケール→定型概要100〜200字→ES16面積グラフと表→確認済みの補助統計→出典・制約」の順で設計する。大・中分類を参照するときは**AE元分類と明記**し、ES16の上位カテゴリと誤表現しない。分類や評価の科学的承認はHOLD。

## 保存と監査証跡

Private Library `/LIT_R07_Private/M01_Design/LIT-ES-M01-AUDIT-001_v0.1_20261225_PUBLIC.zip`。サイズ5,968 bytes、SHA256 `69dd0f97cbe274ef6af1f34386c5c855dad40e988e8f5f246eb22c0996f8e79a`。ZIP CRC、内部6ファイルSHAとmanifest一致PASS。内部にAE5/10/15の対応表CSV、ES16差分CSV、集計監査JSON、図版SVGとHTML/MDを含む。非公開値やGIS形状は含まない。

![AEとES分類体系](M01_HIERARCHY_DIAGRAM.svg)
