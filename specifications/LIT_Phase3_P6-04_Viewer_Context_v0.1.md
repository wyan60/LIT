# LIT Phase3-6 P6-04 Viewer統合 — 分類体系・研究Context契約 v0.1
2026-12-23｜設計草案・未実装・実Viewer未試験

## 1. 上位決定
DM02の「地図・図表・知識グラフ・解釈・根拠履歴」の5連動表現を維持。既存MapLibre Viewerを本体とし、選択Inspectorと単一AI対話を段階的に接続する。P6-03 K1実Mac検証は診断Contextを使ったread-only結合PASS、実Viewer選択との連動はHOLD。

**分類体系は二つの独立資産**。
- LIT 1：AE景観区分15区分（景観の表現・解釈）。
- LIT-ES：土地利用景観区分16区分（土地利用・施設・ES機能評価）。
同じ分類の旧版／新版ではない。単なるコード一致・名称一致でjoinしない。必要なときだけ根拠と適用範囲付きのCrosswalkを使う。

## 2. 共通研究Contextの設計
最小構造は site / selection / active_classification / layers / temporal / question / scenario / evidence_refs。追加の区分体系は selections または classification_refs に配列として付加し、既存Pilot Aの属性を上書きしない。
| Field | 意味 | 必須条件 |
|---|---|---|
| site_id | 対象研究地域 | 非空・既存Site ID |
| selection.kind | cell, polygon, facility, conceptなど | 地物と概念を区別 |
| selection.feature_ref | 選択された実地物ID・座標・格子 | 実Viewer由来であることを記録 |
| selection.clicked_point / grid_center | クリック座標とセル中心 | 同一視しない |
| selection.spatial_unit_id / crs | 10m、125m、Z03等 | 単位・座標系を記録 |
| classification_refs[] | system_id + version + class_code + evidence_status | 別分類を配列で保持 |
| active_classification_ref | Viewer主表示に使用する参照 | 明示的切替 |
| temporal | 観測年・係数年・評価年 | 同じ年とは仮定しない |
| indicator_id / coefficient_set_ref | 原単位に関わる選択状態 | 不存在はNULL |
| scenario_id / run_id | 基準・変更シナリオの根拠 | 正本を書き換えない |
| evidence_visibility | approved, candidate, unknownを表示する | 未承認を隠さない |

実装対象のスキーマフィールド名は提案であり、既存JS Pilot Aフィールド名と機械的に置換しない。互換アダプタで追加する。

## 3. 画面上の動作
1. 地図でセル/地物をクリック→LIT 1のAE景観分類を取得。必要ならES別レイヤの土地利用景観分類を別の属性として照会。
2. 選択Inspectorは「LIT 1: AE景観15」「LIT-ES: 土地利用景観16」の体系・版・分類値・出典・未対応を分けて表示。
3. Knowledge Coreは選択した体系の辞書・関係候補を読み取り専用取得。AE15の既存1,275候補を承認済み扱いしない。
4. ESを選択時はComputationの対象分母・評価年・原単位Mission・適用ゲートを別経路から取得。未確認Crosswalkを利用しない。
5. 地図・図表・部分KG・解釈・根拠履歴を同じContextで更新しつつ、根拠のない関係は `not_established`。
6. Viewerが受け取ったデータを正本DBへ直接書き込まない。人間判断がある場合のみ別の審査フローに送る。

## 4. Pilot最小受入
P6-V01 実クリックと中心座標を区別したContext出力、実セル/Z03/分類版の一致。
P6-V02 LIT 1 AE15とLIT-ES土地利用景観16を別system_idで同時保持、分類コードの自動変換なし。
P6-V03 Knowledge CoreのAE細分類とES原単位の関係が未確立ならnot_establishedのまま表示。
P6-V04 5連動表現で共通site/selection/時点/シナリオを保持。
P6-V05 既存Viewerレイヤ・Z03・セルInspectorの退行なし。
P6-V06 125m世帯原資料のHOLDと科学的未承認を継承し、EN03正式結果への自動置換なし。
P6-V07 原単位変更はScenarioOverrideに隔離し、既存原単位DB・GISに書込みなし。

## 5. 技術方針
初期は既存MapLibre/JSの選択Contextを薄いAdapter経由でDM02 Pilot B/CとP6-03 K1 v0.5へ渡す。未検証機能を新規DBや大型Agent群で補わない。静的配布とローカルPython APIで契約を共通化し、公開時の権限は別gate。独立したES16空間分類の実ファイル所在・版・Crosswalk正本は実Viewer結合前に選択照合する。

## 6. 完了状態・保留
本v0.1は仕様と図版のみ。実クリックイベント、分類二系統の同時表示、ブラウザ連動、独立科学的検証は未実施。LIT 1、LIT-ES、Knowledge SQLite、原単位DB、既存結果を不変に保持。
