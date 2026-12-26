# LIT Knowledge Core Design_05 v0.1 — Pre-Mac Integration Contract and Stop Gate
**2026-12-26｜資産ID LIT-KC-DESIGN-05-001｜設計用合成検証のみ｜Mac原本検収HOLD**

## 1. 要旨と判断
Design_01（増分再計算）、Design_02（外界・Owner・Systemトリガー）、Design_03（Variable/Formula Registry）、Design_04（読取専用原本監査）の接続を、原本に依存しない契約として検証する。**Macの正式SQLite、A05実評価データ、本番Viewerに触れていない。** 検証したのは既存システムそのものではなく、新しい検収規則を実装した独立Python契約テストである。

既存原単位DB、景観Knowledge Core、Master Catalog、R06合成依存契約を保全。新しいDBへの一括移行はしない。次回Mac検収の対象・出力・判定を明示し、ここで開発を停止する。

## 2. アーキテクチャと実行上の境界

図1：3系統の変更検知→Evidence Review→Impact Plan→承認済み診断Run→研究責任者の採否→正式結果の反映。依存先の別式・地域・セルには波及させず、現行評価値は不変とする。

| 層 | 責務 | 自動実行の範囲 |
|---|---|---|
| Data Core + Master Catalog | 資産ID・版・SHA・CRS/格子・所在・実体検収 | 確認・警告。原本上書きしない |
| Knowledge Core | 変数・式・適用条件・原典・モデル依存・権限・決定 | 差分・影響分析と候補提示 |
| Computation Core | 影響ノードと空間範囲、REUSE/REAGGREGATE/DIAGNOSTIC/HOLD | 明示した診断契約だけ。正式採用は別 |
| Viewer | 一時シナリオ、既存正式Runとの比較 | Viewerから原単位正本を改変しない |

## 3. 今回実装した独立検査器（Design_05新規・本番外）
`pre_mac_contract.py` は既存DBを開かず、次の純粋関数を提供する。
- `check_bridge`：既存IDのDOCUMENTEDとLIVE_VERIFIEDを区別。既存キーが検査済み集合に存在するか確認。
- `topological_order`：計算依存の有向閉路、未知の依存先を拒否。研究の改善循環は別履歴。
- `choose_formula`：同一指標・景観・単位・分母に正式採用式が1つだけであることを検査。
- `plan`：発生源・外部revision検証・変更の種類・モデル依存・対象セルから再利用／再集計／限定診断／HOLDを決定。
- `authorize_formal`：ADOPT、権限者、plan ID、式版、対象範囲、Bridge、回帰テスト合格の一致を要求。
- `fingerprint`：資産版・SHA・格子・時点・式版・対象領域・コード版によって再利用判定用キーを生成。

注意：`authorize_formal`は**契約上の一致検査**であり、実際の研究責任者の本人認証・電子署名・権限登録を実装したものではない。実験で使用した`authority_verified=True`も合成フラグである。生体・権限の実証には昇格しない。

## 4. 合成契約テストの結果
**27/27 PASS（合成fixtureのみ）**。内訳：
- 計算依存グラフ：正常な非循環・閉路拒否・未知ノード拒否。
- 既存IDのBridge：DOCUMENTEDだけでは不足・存在しないキー拒否・LIVE_VERIFIED試験。
- 式の適用：一意採用・重複・単位違い・分母違いを検出。
- トリガーと影響範囲：未確認外部出典をHOLD、書誌更新REUSE、Z03境界のみなら再集計、マスク変更時の再判定、変更したモデルだけ伝播、不明空間範囲HOLD、許可のない全面再計算HOLD。
- 正式採用：正しい契約一致・誤った採用状態／権限／式版／適用範囲／回帰検査欠落／未検証Bridgeの拒否。
- Fingerprint：同一条件再利用可能、入力版・領域変更で別キー。

**この試験は科学的係数の精度、実データとの接続、本番Viewerの動作を一切証明しない。**

## 5. 用途別再計算ポリシー
| 例 | トリガー | 契約上の処理 | 未承認の扱い |
|---|---|---|---|
| EN01炭素 | NID新版検知（EXTERNAL） | 原典版の比較、適用地域・年次・分母審査。必要時だけ診断計画 | 現行EN01不変。M2aはNDVI説明式で炭素式ではない |
| EC01地価 | Z03境界変更（OWNER等） | 路線価代理面の既存セルをREUSE、該当地域のみ再集計 | 新規地価回帰は作らない |
| NDVI・PC | 空間入力更新（EXTERNAL/OWNER） | 依存式と影響セルのみ再計算を計画 | 有効な関数型炭素式がなければ炭素計算HOLD |
| Viewer | ユーザーシナリオ（OWNER） | 仮Run・対象指標だけの差分 | 正式DBは更新しない |

## 6. 次回Mac検収の最小入出力（実行は後日）
1. Master Catalogで登録された各正式DBの**実体を確定**する。Macの原本・バックアップ・公開検索用のDBを混同しない。
2. Design_04 `read_only_schema_audit.py` を指定原本へread-only実行し、SHA256、サイズ、quick_check、table_info、foreign_key_list、件数を取得。ログは独立ファイルとして保存。原本は不変。
3. Phase2 景観Knowledge CoreとSpatial Rules、Phase3 ES原単位DBの各ID群を読み取り、Design_03 BridgeのDOCUMENTED→LIVE_VERIFIEDの昇格候補を照合する。
4. A05評価結果の`value_id/rule_id/run_id`が原係数・原規則・Runに紐づくか、欠損・同名異版を監査。
5. 欠損、未確認、権限不明ならHOLD。科学的採用と本番計算への進行は**別の研究責任者ゲート**。

Macがない間も外部原典・式・依存グラフの設計は完成可能だが、実原本のKEY検査を模擬データで代替しない。

## 7. 停止条件
- **完了**：Design_01〜04を受けた統合契約、テスト27/27、図版付きHTML/PDF、GitHub・Drive・Catalog保存。
- **Mac待ち**：元SQLite実体SHAとスキーマ、ID接続、A05行単位系譜、必要時Mac Viewer回帰検収。
- **非実施**：原本上書き、外部監視Agent起動、正式再計算、科学的原単位承認、Viewer公開値置換。

参考：`LIT-KC/Design_01`〜`Design_04`、`LIT_Phase3_ES/evidence_catalog/README.md`、`LIT_Master_Catalog/README.md`、`MANAGEMENT_POLICY.md`、`OPEN_ISSUES.csv`。
