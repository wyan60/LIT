# LIT Knowledge Core — Design_11 v0.1
## Trusted Evidence Resolver：ID・証拠バイト・行対象の厳密照合
2026-12-26｜資産ID `LIT-KC-DESIGN-11-001`｜**技術検査21/21 PASS／実行適用・科学的採用HOLD**

### 1. 目的と既存資産
Design_07の独立SQLiteにはPhase2/Phase3の実原本に照合済みの547 IDが記録されている。Design_10は合成評価Runの結果と依存関係を同時保存できるが、`ROW_VERIFIED` を呼び出し元から受理してしまうため、文字列やSHA形式だけを根拠に信頼を昇格させかねない。Design_11では、その前段となる **read-only / fail-closed** の証拠Resolverを独立実装した。

### 2. 検証境界
- **実体照合**：Design_07 ZIP内部の `identity_bridge.sqlite` SHA `564be27d…224bf3dc` と整合性・監査問題0件を確認。検証は原本SQLiteそのものの再実行ではなく、独立ブリッジの二次検証。
- **証拠照合**：指定した証拠ルート配下の通常ファイルだけを読み、実際のバイト列からSHA256を計算。絶対パス、`..`、シンボリックリンク、欠落ファイル、ハッシュ偽装を拒否。
- **行対象一致**：証拠JSONが主張する `run_id`、`result_id`、`metric_key`、依存種別、原本SHA、IDキーが要求と一致することを検査。
- **既存ID**：表を許可リストに制限し、原本SHA／名前空間／キーの組がDesign_07に唯一存在することを確認。
- **承認境界**：検査がすべて通っても上限は `DOCUMENTED_ONLY`。証拠JSONの種別名は任意作成でき、真正性・実際の計算適用・科学的妥当性を示さない。`ROW_VERIFIED`、正式公開、係数採用は禁止。

### 3. 実証結果
標準Python `sqlite3` で **21/21 PASS**。実Design_07 IDブリッジを読み取り専用で開き、合成Run主張を含む証拠ファイルを検査した。実在IDと正しい証拠の組み合わせは DOCUMENTED_ONLY、不一致・対象変更・SHA偽装・パス逸脱・シンボリックリンク等はHOLD。

**試験が証明しないこと**：Mac上の原本Phase3 SQLiteの今回の新規再読、実A05の係数ID割当て、行単位の実行証拠、ソースライセンス・署名、式・単位・年次・適用条件の妥当性、実Viewerへの接続。

### 4. 今後の実装判断
Design_10 Runnerへ直接 `ROW_VERIFIED` を渡す設計は、本Resolverの `DOCUMENTED_ONLY` を理由に自動昇格させない。新しい信頼された評価Runには、版付き原本のバイト検証、既存レジストリの意味・適用規則、信頼できる計算エンジンが生成した行実行証拠と、その署名・権限検査が追加で必要。A05の旧結果に未証明IDを自動補完しない。

### 5. 既存資産と再現性
- `trusted_evidence_resolver.py`：証拠Resolver（新規独立実装）。
- `test_trusted_evidence_resolver.py`：実Design_07ブリッジと合成行証拠の安全試験。
- `TEST_RESULTS.json`：21検査の機械判定。
- `FIG01_RESOLVER_BOUNDARY.svg/png`：日本語を **Noto Sans CJK JP** として明示した概念図。

**総合ゲート：技術契約PASS。実A05・Phase3 DB・Viewer不変更。ROW_VERIFIED／科学的承認／本番接続HOLD。**