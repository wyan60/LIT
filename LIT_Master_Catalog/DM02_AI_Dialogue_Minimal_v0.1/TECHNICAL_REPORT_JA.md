# DM02-5 最小AI対話アーキテクチャ v0.1
2026-12-22 | 設計案・未実装

## 決定方針
LITはプレゼンViewerだけでなく、人間とAIが問い・観測・分析・解読・検証・知識改訂を進める研究環境である。ただし**目的の複雑さをソフトウェア構造の複雑さへ直結させない**。既存MapLibre Viewer、Phase2 Data/Knowledge Core、Phase3 ES専門台帳・Computation・Toolを再利用し、一つの薄いDialogue Adapterで接続する。初期実装では複数Agent協調・専用グラフDB・全対話自動知識グラフ変換を要求しない。

## 既存機能確認
- Phase2 Technical Report II v1.0：SQLite Knowledge Core（30分類、85指標、85検証、1,275関係候補は未検証）、Data Core、実行履歴・Run。限定的照会と結合は検証済み。自由なAI生成SQLや因果推論は未検証。
- Phase2 ontology README：概念→表現→空間参照→知識形成→操作的知識の5層案、暫定K001–K015、知識グラフ独立成果は未完成。
- Phase2 MapLibre Viewer：正式Local Research Editionの受入記録あり。現在のUI API・実機は今回未調査。
- Phase3：原単位と科学承認を分離し、ES診断値は候補として扱う。基準シナリオと一時Overrideを別管理。
- 上位設計原則：ボトムアップ表現学習とトップダウン経験学習の相互媒介。知識は問題設定の入口にも、結果検証の出口にも関わる。

## 最小構成
**L3**：既存Viewer + 一つのAI対話パネル。地図選択・時点・シナリオを研究対話のContextとして渡す。
**薄いAdapter**：質問＋Contextの読取、既存カタログの選択検索、Methodの照合・Toolへの実行依頼、根拠付き結果の返却。AIが未登録の計算・係数を検証済みとして扱わない。
**L2**：Data Core（地物/格子）、Knowledge Core（概念/根拠/仮説/判断）、Coefficient DB（単位/適用/科学承認）、Computation（Method/Script/Run/Tool契約）。
**L1**：GEE、ローカルPython/GDAL等、Road Price Map Toolkit。GEEのクラウド認証や私的データを公開ブラウザに渡さない。

## 最小ユーザーワークフロー（3操作）
1. **場所を選び質問**：Viewerの選択箇所・表示レイヤー・空間単位を取り込む。位置だけで意味を推定しない。
2. **既存知識・分析を参照**：AIはKnowledgeとDataを検索し、計算が必要なら既存Methodを優先して提案・条件検査。根拠、制約、候補/承認の状態を結果とともに表示。
3. **知識を選択保存**：人間が意味のある仮説・説明・反例・判断のみ保存。対話全文の自動移入、知識の自動承認をしない。

## インターフェース契約
[MINIMAL_DIALOGUE_CONTRACT_v0.1.csv](MINIMAL_DIALOGUE_CONTRACT_v0.1.csv) の6契約。特にContextは `site_id`、選択地物/geometry、`crs`、時点、景観・Z03・表示状態、シナリオ、質問。最初は1地域・1つの選択点/地物・1応用で十分。既存DBの別名を一括変更しない。

## 承認/安全・再現性
- 人間は問い・採否・Knowledge登録に責任を持つ。AI提案はdraft。元のData/Knowledge/原単位DB/正式Runは上書きしない。
- 全ての観測、推定値、代理値、シナリオ値に provenance/適用条件/科学承認を添える。
- 未承認原単位は診断表示のみ。次の実装で権限、入力版、年度、CRS、分母、空間単位、費用/実行前検査を設ける。
- AIは全Toolを自動起動しない。既存結果で足りればREUSE。重い/書込/外部サービスの実行は明示的許可を設計対象とする。

## 最小受入試験
[ACCEPTANCE_PLAN_v0.1.csv](ACCEPTANCE_PLAN_v0.1.csv) の7項目。未実施。DM02-4の13インターフェース・10ゲートと重複部分は参照し、別実装を作らない。

## 非対象
Agent群、グラフDB移行、独立クラウドサーバー、広域リアルタイム共同編集、未知コードの自動生成・実行、GeoFMの追加学習、全チャットログの自動知識化は初期範囲外。必要性が実証された段階で拡張。

## 次段階
1. 既存Phase2 Viewerの選択状態/データアクセス/Knowledge SQLite参照の実コード確認。
2. **1つの縦断ユースケース**：「このセル・景観型はなぜ施設農業と区別されるのか」等で、質問→既存データ/知識→説明→人間による仮説保存を試作。
3. 利用体験と実コードを評価し、不足分だけ追加。

## 参照
- [上位設計原則](../DM02_Knowledge_Dialogue_Principles_v0.1/DESIGN_PRINCIPLE.md)
- [DM02-4 インターフェース](../DM02_Interface_Contracts_v0.1/TECHNICAL_REPORT_JA.md)
- [Phase2 Ontology README](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/04_ontology/README.md)
- [Phase2 Report II](https://github.com/wyan60/note/blob/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/evidence/20261217_ENV-07b-07d_Technical_Report_II_v1.0/LIT_Phase2_Technical_Report_II_v1.0.md)
