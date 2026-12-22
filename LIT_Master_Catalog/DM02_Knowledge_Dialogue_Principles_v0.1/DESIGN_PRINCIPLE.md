# DM02 上位設計原則：Knowledge-centered AI Dialogue v0.1
2026-12-22｜ユーザー承認の研究思想・アーキテクチャ判断

## 核心
**LITは研究結果をプレゼンするだけのViewerではない。** 人間とAIが地理的問いを形成し、観測・分析・解読・検証を繰り返し、知識を蓄積・改訂するインタラクティブなGeoAI研究プラットフォームである。

## 二つの学習
- **Bottom-up representation learning**：EO・GeoFM・空間統計が特徴・パターン・差異を検出。
- **Top-down experience learning**：地理的認知、地域経験、概念、理論、制度・歴史、研究目的から問い・仮説・解釈・方法選択を形成。
- 不一致を単純なモデル誤差と決めつけず、表現の限界・土地利用／機能の差・経験知の修正可能性を検討。AIのモデル重みの更新と知識・概念の改訂を区別する。

## Knowledge Core の責務
単なるRAG文献庫・検索DB・計算後の説明装置ではない。Ontology、Knowledge Graph、Evidence and Reasoning、Knowledge Lifecycleを論理機能として持ち、問題設定・方法選択・観測の解読・反例検証・知識更新を支える。AI Dialogue Engineは推論・検索・ツール選択の実行参加者であり、永続的なKnowledge Coreとは区別する。AI出力は自動的に承認済み知識とならない。

## インタラクションの流れ
研究者による問い・地図選択 → AIによる文脈理解 → Knowledge/Data/Method/係数候補の根拠付き検索 → 再利用Toolによる計算または既存結果参照 → 地図・表・説明の同時提示 → 代替解釈・不確実性・反例の検証 → 研究者の採否・修正 → Knowledge Coreへの状態付き登録 → 次の問いへ。

## DM02-4 への設計影響
既存のL1 Tool / L2 Core / L3 Applicationは維持する。ただしL3を「プレゼンテーションだけ」と定義しない。Viewerは地図上で問いを形成し、研究対話を進め、分析・検証・判断を支える操作環境。L2 Knowledge Coreは他Coreと双方向であり、問題設定時にもMethodとデータの探索を方向づける。原単位の候補・承認、科学的検証、人間判断は分離する。DM02-4の13インターフェース・10ゲートは初期設計案であり、この原則を踏まえて拡張審査する。

## 次の具体化
(1) Dialogue Context Contract（地点・選択地物・範囲・年次・シナリオ・研究目的）
(2) Research Interaction Workflow（問い／仮説／分析計画／実行／解釈／判断／更新）
(3) Evidence and Human Decision Gate
(4) Knowledge Lifecycle Schema
(5) ViewerとAIが同じ研究状態を参照するインターフェース

研究思想の正式記録であり、AI対話エンジン・知識グラフ・Viewer連携を実装済みと主張しない。既存Phase2/3計算・原単位・データは変更しない。
