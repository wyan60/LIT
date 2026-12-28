# LIT D1d：Phase2／Phase3正式原本のID・適用条件照合キット v0.1

**2026-12-28｜設計・合成検証PASS／Mac正式DB実機照合は未実行／D2 HOLD**

## 目的
D1cでユーザーがMac実機の読取専用検査を実施し、Phase2 Knowledge Core（6表・212,992 bytes）とPhase3原単位DB（17表・528,384 bytes）の登録SHA一致、SQLite quick_check=ok、FK違反0、前後SHA一致を報告した。D1dでは追加のフルDBコピーを要求せず、両原本の**既存ID、メタデータ充足、表・FK構造**を読取専用で検査する。原単位値や個別行の計算結果はPUBLIC出力しない。

## 入力（Mac原本・今回未アクセス）
- Phase2：`~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite`、既知SHA `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`。
- Phase3：`~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite`、既知SHA `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。
- G1/T6・Design03/D1/D1b/C3の既存監査結果を再利用。12指標・36系列・45係数値という**異なる集合**を区別。

## 計算・検査
1. 正本の登録SHA一致と非空WAL有無を検査。不一致は変更を断定せず `HOLD_SHA_VERSION_MISMATCH`、非空WALは `HOLD_NONEMPTY_WAL` とし、開かずに停止する。
2. SQLiteを `mode=ro&immutable=1`、`PRAGMA query_only=ON` で開き、`quick_check`、`foreign_key_check`、テーブル・列・FK・インデックス数・行数を算出。検査後SHA不変を照合。
3. Phase2とPhase3の同名IDカラムを**完全一致文字列**で照合。一致数は候補診断だけであり `CANDIDATE_ONLY_NO_SEMANTIC_BRIDGE` とする。`LIVE_VERIFIED` または科学的採用への自動昇格禁止。
4. 観測年、係数年、土地利用年、評価年、適用地域、景観分類、分母、単位、承認関連列を名前で探索し、各列の非NULL件数を集計。列の意味は名称だけで決めず、個別の研究検収が必要。
5. PUBLIC集計（表・列・充足・候補照合）とPRIVATE実ID・原スキーマを分離。正式DBはコピーせず、元のValue/Rule/Run・EN01炭素評価・Viewerを変更しない。

## 実施済みの検証
Python構文検査PASS。**合成DB2本**で読取専用・SHA前後一致・列/行数・ID抽出・SHA不一致のFail-closed・非空WALのFail-closedがPASS。**正式Mac正本に対するD1d実行は未着手**。既往D1c PASSを新たなD1d PASSと混同しない。

## D2実装への停止条件
PHASE2/3のD1d_PUBLIC_RECEIPTで原本が両方PASSし、ID/列/意味的参照の欠落一覧を研究責任者が確認するまで、本番Read Adapter/U01〜U03接続、物理DB統合、原単位編集・ADOPTED昇格は行わない。12指標・36系列は既存台帳の安定キーを維持し、旧A05過去Value/Rule/Runを新たに付与しない。NDVI・AE-PCAの景観解釈をEN01炭素算定に反映しない。
