# P5-02 研究責任者決定：Transformerの採用 v1.0

Decision date: 2027-01-01
Status: DIRECTOR_APPROVED_ARCHITECTURE_FAMILY / DETAILED_DESIGN_PENDING

## 確定事項
P5-02独立Local GeoFMの地理空間表現学習アーキテクチャとしてTransformerを採用する。10mセルを埋め込みのアンカー／出力単位とし、64D/128Dの地域埋め込み、景観的・意味的同質性の自己教師あり学習、後続のテキスト誘導検索を研究目標とする。入力の地理空間情報には空間的配置があり、地域文字情報は場所の意味的文脈を持つ。局所10mセルのみでなく多尺度の文脈を学習で獲得する。

## 独立性
既存LIT-AE・Global GeoFMの教師ラベル、学習済み重み、埋め込み、既存Knowledge Coreの景観解釈・答えを新規Local GeoFMの訓練教師として与えない。Knowledge Coreは学習後の照合・説明に用いる。2015 H27土地利用ラベルはheld-out評価側へ隔離。歴史土地利用図はT0/T1/T2入力から原則除外。

## Transformer採用が意味しないこと
Transformerの採用は、トークン化、Attentionのスコープ、相対位置符号化、多尺度構造、テキストEncoderと地理Encoderの統合方法、自己教師あり学習の損失関数、入力の権利と科学的適合、具体的な学習の実行をまだ確定しない。10m出力単位は学習の参照空間を10mに限定しない。文字が曖昧に指す場所をセル真値に強制割当てしない。Transformerにより自動的に空間相関・意味が獲得されると主張せず、学習後のPCAや意味検索によって検証する。

## 次の設計順序
1. 10mセルを基本anchorとする空間tokenと、多尺度の文脈参照方法。
2. 時点・位置支持・曖昧さを持つ地域文章tokenの設計。
3. Spatial TransformerとText Encoderの統合方法（共有潜在空間／cross-attentionなど）と自己教師あり損失。
4. 空間のみ・空間＋文字のablationと、谷戸などの自由語句検索。既存8活動コアは学習後の照合対象。
5. 科学的設計検収後に学習実装。P5-01で凍結した素材選別成果、DEM5A/Physical13、Phase3/4凍結成果は変更しない。
