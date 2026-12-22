# ES-M02-A08 v0.1 — EN03・EN04補完、PR03原資料監査

2026-12-22｜診断候補・正式承認前

A08は残る3指標の再開工程。既存A02固定格子・A03訂正畑面積・A04非住宅電力・K14既存Z03・A07市町別畑面積を再利用し、EN03の小地域から同質景観への配分、EN04電力由来CO₂換算、PR03原資料の確認だけを実行した。

## PR03 公式統計（2015）

| 市町 | 野菜全額 億円 | 花き全額 億円 | 露地野菜 ha | 施設野菜 ha | 露地花き ha | 施設花き ha | H27畑 ha | 2品目参考上限 円/m²/年 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 藤沢市 | 31.3 | 7.4 | 261.0 | X | 73.0 | 20.0 | 917.4 | 421.8 |
| 茅ヶ崎市 | 16.6 | 0.8 | 140.0 | X | 1.0 | 2.0 | 424.0 | 410.4 |
| 海老名市 | 9.6 | 1.5 | X | X | 9.0 | X | 304.2 | 364.9 |
| 寒川町 | 4.5 | 3.3 | X | X | 10.0 | 5.0 | 201.1 | 387.9 |

Xは秘匿。参考上限は野菜・花きの合計を畑面積で除しただけの検討値。評価に採用しない。

## 実行結果

既存K14の全ゾーン再現、6集計系列・6バンド回読合格。非公開ROIの地図・結果はPrivate Libraryに保存。

![図1 2015年の施設・露地合計の産出額。露地のみの値ではない。](municipal_gross_crop_output.png)

## 判断・残課題

- EN03：第8表の最細行471から秘匿統合3組を和集合として扱い、468統計領域を作成。全市町の住宅主世帯総数を照合し、元領域面積を分母として10mセルに厳密配分。旧K14と数値一致したが、町丁内の均等分布仮定・2015世帯と2023年原単位の差・K19系譜不一致は残る。住宅実際の位置・個別世帯観測ではない。
- EN04：2015年度東京電力EPの公表係数0.500 kg-CO₂/kWhを既存A04の電力原単位Q1・中央値・Q3に適用した供給者仮定。DECC年次・実際の契約不明、全燃料や全非住宅排出ではない。全燃料CO₂は欠測を維持し、家庭CO₂と合算しない。
- PR03：野菜＋花きの全市町産出額は確認したが、2015施設野菜の作付面積が4市町ともX（秘匿）。秘匿を逆算せず、当該2品目の総額÷H27畑面積のみを参考上限とし、施設分離された原単位欄は空欄を保持。全畑作の上限ではない。PR04と合算禁止、A03の畑面積二重控除を再導入しない。
- 正式係数の承認・統合A05/A06の更新・独立科学検証はまだ実施しない。EN04非電力燃料データや全形状分母未入手。Macの原資料は未アクセス。

## 検証

出典の実データ取得・元データハッシュ、K14の31ゾーン再現、6系列総量保存、6バンド回読一致、PNGデコード・HTML埋込原本バイト一致・外部リンクの既取得出典照合を確認。Chromium実体欠落のため実ブラウザ描画は未検証。

## 出典

- [2015国勢調査第8表・CSV](https://www.e-stat.go.jp/stat-search/file-download?statInfId=000031522052&fileKind=1)
- [国勢調査小地域集計一覧](https://www.e-stat.go.jp/stat-search/files?cycle=0&layout=datalist&month=0&page=1&tclass1=000001094495&tclass2=000001094509&toukei=00200521&tstat=000001080615&year=20150)
- [2015年神奈川県小地域境界ZIP](https://www.e-stat.go.jp/gis/statmap-search/data?dlserveyId=A002005212015&code=14&coordSys=1&format=shape&downloadType=5)
- [統計GIS境界利用条件](https://www.e-stat.go.jp/help/data-definition-information/download)
- [環境省・2015年度電気事業者別係数PDF](https://www.env.go.jp/press/files/jp/104452.pdf)
- [環境省発表](https://www.env.go.jp/press/103407-print.html)
- [環境省・家庭CO₂地方別](https://www.env.go.jp/earth/ondanka/kateico2tokei/co2/detail/02/)
- [2015年農林業センサス作付面積XLS](https://www.e-stat.go.jp/stat-search/file-download?statInfId=000031512195&fileKind=0)
- [2015年市町村別農業産出額PDF](https://www.e-stat.go.jp/stat-search/file-download?statInfId=000031646251&fileKind=2)
- [県・H27土地利用面積第13表](https://www.pref.kanagawa.jp/documents/98728/2_2_toshi_r4.pdf)
