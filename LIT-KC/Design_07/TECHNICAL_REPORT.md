# LIT Knowledge Core Design_07 v0.1 — 実原本ID参照の読み取り専用照合契約
2026-12-26｜研究責任者の「次へ」に基づく次段階準備｜**本番原本への実行はMac Codexで未着手**

## 目的
Design_06の独立版付きIDブリッジを、Phase2の景観Knowledge CoreとPhase3原単位DBの**実体を読み取り専用で照合する段階**へ進める。式の意味的対応とA05評価Runの検証は別工程として維持する。

## 対象原本と既往SHA
- Phase2: `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite` / `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`
- Phase3: `~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite` / `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`
- 以上は2026-12-26のMac監査報告の基準値であり、今回の実体を確認したものではない。

## 設計内容
`verify_real_bridge.py` は `mode=ro&immutable=1`・`query_only=ON`で原本を開き、前後SHA、quick_check、foreign_key_checkを調べる。想定主キーが実在する表のみを対象とし、各キーに原本namespaceとSHAを含む一意な参照URIを割り当てる。出力は**独立した新規ディレクトリ**の `identity_bridge.sqlite`、`AUDIT_RESULT.json`、`SHA256SUMS.txt` に限る。

### 系譜・権限の境界
`source_identity` の `IDENTITY_ONLY` は**その原本にそのキーが存在すること**のみを意味する。`calculation_rules`の式と別モデルの同等性、係数の科学的正当性、A05の評価Run、Viewerの正式使用権限は認証しない。原本SHA差、WAL/SHM、外部キー不正、重複キー、列名未確認などはHOLDにする。

## 合成テスト
別環境の2つの合成SQLiteで、原本ハッシュ不変、出力専用DB、実在キー数、A05保留、意味的未承認、未確認スキーマのHOLD、既存出力上書き拒否、SHA違反拒否、WAL存在時の停止など **11/11 PASS**。初期テストのフィクスチャ配置・WALファイル配置の設定不備を修正したうえで再テストPASS。正式Mac DBに対する実体試験は未実施。

## Mac Codex委任範囲
`AGENT_TASK.md` を参照して、指定した2つの原本のみを読み取り、別の新規出力フォルダに実体検査結果を保存する。原本・原単位・Viewer・GitHubを変更せず、**研究責任者検収ゲートで停止**する。

## 次の判定
1. 実原本2件のSHAと件数：**実行待ち**
2. 実在IDのIdentity Bridge：**実行待ち**
3. 異なるKnowledge系列のモデル間意味的対応：**HOLD**
4. A05の `value_id/rule_id/run_id/set_id` 行単位検証：**HOLD**
5. 正式なデータ更新・原単位式採用・Viewer連結：**禁止／未実施**