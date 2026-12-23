# P6-04 二Viewer・選択的共通Coreアーキテクチャ v0.2
2026-12-23｜ユーザー明示決定｜設計記録・実装未実施

## 1. 上位判断
**LIT 1のViewerは既存のAE景観15区分ベースのまま継承し、LIT-ESには土地利用景観16区分ベースの独立Viewerを追加する。両Viewerを一画面に統合する必要はない。**
バックエンドには共通部分と固有部分がある。共通化は必要性と既存実装に従って段階的に行い、双方の仕様・データ・IDを無理に一本化しない。以前のP6-04 Viewer Context v0.1にある「双方を同じ画面に表示する」前提は本決定で上書きする。v0.1自体は履歴として残す。

## 2. 各Viewerの責務
| 観点 | LIT 1 Viewer | LIT-ES Viewer |
|---|---|---|
| 主題 | AE景観区分15区分、GeoFM表現、分類解釈 | 土地利用景観区分16区分、エコシステムサービス評価 |
| 状態 | 既存MapLibre Viewerを継承し不変を原則 | 追加開発。既存ES-A05診断Viewer等を再利用候補として所在・実機受入を確認 |
| 主操作 | AEセル・景観型・Z03選択、景観・知識の閲覧 | 評価指標・対象区域・機能分母・シナリオ・原単位の操作 |
| 専門情報 | GeoFM/AE・分類階層・空間解釈 | ES原単位DB・評価規則・土地利用/施設・診断結果 |
| 機能境界 | AE分類からES16を自動推定しない | ES16をAE15と同一分類として扱わない |
| 非破壊 | 既存Viewer JSや受入済みデータを保全 | ES版の新しいアプリ・設定を別版管理 |

## 3. 共通化できるもの
- Spatial/Data access：ROI、格子参照、CRS、時系列データ、Z03、Dataset/Asset Catalogと権限。
- Knowledge Coreの共通インターフェース、出典・Claim・検証・履歴。ただし各応用固有の語彙・辞書・関係を保持。
- P6-02 Agentic Coefficient Intelligence：特にES Viewerから利用。将来Nexusや他応用でも再利用するが、LIT 1へ不要な係数機能を強制しない。
- Computation/Run/Workflow・Tool Layerの実行契約、fingerprint、再利用・承認・provenance。
- Viewer ↔ Core 共通Contextの最小構造：site、selection kind、spatial unit、time、data/classification system+version、question、evidence refs等。ただしアプリ固有Extensionを許す。

**共通Context ≠ 両Viewerの同時表示・状態常時同期。** 各Viewer独立。必要時のみ選択/結果の受渡しを行う。

## 4. 分離を保つもの
- LIT 1のAE景観15区分とLIT-ES土地利用景観16区分は別Classification Systemで、旧版／新版ではない。
- LIT 1のMapLibre既存画面・分類辞書とLIT-ES独自の評価画面・機能面積・原単位変更UI。
- AE15とES16のCrosswalkは専門データとして明示し、根拠・一対多/部分対応・検証状態を管理する。不要な機能では生成しない。
- LIT-ESの経済性/生産性/環境性の計算規則・診断・人間承認はES専門台帳が正本。
- Viewerごとの配布、テスト、実機受入、版管理を独立させる。

## 5. 接続と工程の改訂
1. **V1 保全**：LIT 1 ViewerにおけるAE15、クリック・10m、Z03、Inspectorの既存受入を維持。P6-04 Selection Adapter v0.1は任意の互換部品であり、既存Viewerへの組込を必須工程としない。
2. **ES資産確認**：A05等の診断Viewer、ES-M02 16区分、Z03/同質ポリゴン、原単位/Run成果の所在・品質・再利用条件を選択照合。
3. **ES独立Viewer最小構成**：MapLibreを共通UI技術として再利用してもよいが、専用の画面・レイヤー・Inspector・評価パネルで構築。基準シナリオ表示を先に実証。
4. **P6-02連携**：原単位のMission・適用警告・選択と変更（Scenario Override）を接続。未承認正式採用禁止。
5. **知識グラフ/対話連携**：5連動表現は各Viewerの必要な機能として任意・段階的に採用。両Viewerの常時双方向同期を受入条件にしない。
6. **必要時のクロスアプリ連携**：AE分類→ES分類の意味的・空間的な対応は独立Crosswalkに依存。未検証はnot_establishedと表示。

## 6. 受入試験の再定義
- P6-V01 LIT 1 Viewerの従来機能・画面・AE15表示に退行なし。
- P6-V02 ES ViewerはES16分類ベースで独立起動・選択・表示できる。
- P6-V03 両Viewerは共通Context形式を使用可能だが常時同期を要求しない。
- P6-V04 ES Viewerの評価値が原単位/Method/Run/入力版に逆引きできる。
- P6-V05 ES Viewerで基準シナリオを保持したまま、許可された原単位overrideと差分比較が可能。
- P6-V06 未承認の係数・価格・125m派生データを正式値へ自動昇格しない。
- P6-V07 共有Data/Knowledge/Computationの参照権限と適用条件を各Viewerが守る。
- P6-V08 CrosswalkなしにAE15とES16をコード値で結合しない。

## 7. 技術境界と未解決
この文書は設計決定の記録であり、LIT 1 Viewer・ES Viewerの実装、配備、ブラウザ試験、AI対話、15/16 Crosswalkを完了したものではない。ES Viewerの既存コード・表示資産は必要な専門台帳を選択照合してから実装方針を確定する。既存成果は上書きしない。

## 8. 参照
- LIT_Master_Catalog/README.md、MANAGEMENT_POLICY.md
- specifications/LIT_Phase3_P6-04_Viewer_Context_v0.1.md（履歴）
- specifications/LIT_Phase3_P6-04_Selection_Adapter_v0.1/TECHNICAL_REPORT_JA.md（任意互換部品）
- specifications/LIT_Phase3_Classification_System_Decision_v1.0.md
- LIT_Master_Catalog/DM02_Linked_Representation_v0.1/DESIGN_DECISION_JA.md
- LIT_Master_Catalog/DM02_Conversational_Viewer_UX_v0.1/UX_SPEC_JA.md
