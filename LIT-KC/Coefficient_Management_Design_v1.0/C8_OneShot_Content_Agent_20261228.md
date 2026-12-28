# LIT Phase3 C8 — Knowledge Explorer＋原単位管理・実内容統合（一括Agent実行）
2026-12-28 | research-owner scope APPROVED_TECHNICAL_NONDESTRUCTIVE | agent launch status NOT_STARTED

## 0. 実行目的
C7を正常GUI基準として、2つのExplorerを**既存の具体的な値・式・定義・適用条件・出典・検証の実情報**で充実させる。既存M01〜M06・地図・M04・評価結果・原単位DBは変更しない。設計図だけを増やすのでなく、既存Evidenceから読める内容を出す。各小工程で人間承認を求めず、実行できる作業を最後まで継続する。

## 1. 作業開始時の正本
- Master Catalog `README.md`, `MANAGEMENT_POLICY.md` 初回一回のみ。必要な ASSET/LOCATION/SCRIPT/RUN/REFERENCE レコードを選択参照。
- 技術基準：[C7 readonly_bridge.py](../Coefficient_Management_Design_v1.0/C7_Readonly_Adapter_v0.1/readonly_bridge.py), [adapter_ui.js](../Coefficient_Management_Design_v1.0/C7_Readonly_Adapter_v0.1/adapter_ui.js), [C7報告](../Coefficient_Management_Design_v1.0/C7_Readonly_Adapter_v0.1/TECHNICAL_REPORT_JA.md)。
- C7 Private Viewer：[Drive ZIP](https://drive.google.com/file/d/1EqMRuO85mr-GD4HFMPOsaT-amet9TsLm/view) SHA256 `eda13207610dcd51366a0c56a7a3d3a75a9d3eb86de503a9b8cef6babc394fed`。
- 実データ公開正本：`LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv`（12指標）、`COEFFICIENT_VALUE_REGISTER_BASELINE.csv`（45値）、`SOURCE_REGISTER_BASELINE.csv`（16出典）、既存Formula/適用/来歴の公開可能な専門台帳。
- K1/K2：19概念／11関係候補、12指標36系列、D1fの76 Phase2参考候補（正式Cross-DB認定0）、D1g 36系列コード経路、G2-04/K3-05のNDVI解釈証拠。既存出力をREUSE。
- Mac原本Phase2 `lit_fujisawa_knowledge.sqlite` 既往SHA256 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd`、Phase3 `lit_coefficient_registry_v02.sqlite` SHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85`。過去のMac Consoleでread-only確認あり、Agentが現物再取得できない場合「NOT_ACCESSED」と明示する。
- C7実機起動はユーザーが `bash START_LIT_VIEWER.sh` で正常と確認。**index.htmlのfile://起動を既定にしない**。地図空白は起動方式の是正で解消しており再開発しない。

## 2. 一括自律実装の順序（確認待ち不要）
### A. 原単位管理の中身
1. 既存12指標の定義、45係数値（candidate 38／legacy 7）、地域/年次、単位/分母、適用条件、出典・制約を**値の実表記付き**でU01/U02に表示。値の科学的認証を主張しない。登録値がない指標は空値を明示し、作り足さない。
2. C7の読取専用SQLite Adapterで実原本が直接取得できる場合、値・Formula・applicability・source_observation・artifact・data_sourceの内部FKを確認し、証拠付き関係グラフとして表示。個々のValue/Rule/Runと旧A05評価行を未立証のままリンクしない。複数原単位を単一の「採用値」に自動選択しない。
3. 正式原本にアクセス不能でも、公開CSV由来の45値をリサーチ用固定snapshotとして先に表示し、物理SQLiteの実体照合とは視覚的に区別する。科学採用は全件NOT_ESTABLISHED。

### B. Knowledge Explorerの中身
1. Phase2辞書の景観・85指標、Phase3 12指標・36系列、K1の既存概念/関係候補、G2-04/K3-05、ESの検証・限界・科学判断を証拠URL付きで探索可能にする。実体がない概念や式は生成しない。
2. M01〜M06、Z03、指標・系列でフィルタし、Concept→Evidence→Dataset/Formula/Run等の**実証リンク**を表示。D1fの76は「意味的参考候補」と明記、実計算入力とは区別。
3. 地図・Z03選択との画面Context連動は、**選択の引継ぎ**と**地域別データ実抽出**を区別する。Z03別観測値が実際に存在しない場合、選択値だけを強調し、地域別推定・再計算を偽装しない。

### C. 共通基盤と検証
1. 原単位管理／Knowledge Explorerの両方が**同一versioned read adapter**の情報を読む。公開/Privateの区別を維持。名称一致だけのID結合を禁止。
2. NULL≠0、stock/flow別、観測年/土地利用年/係数年/評価年、統計観測空間/適用空間、原単位の分母・単位の一致を検証。エラー時 fail-closed。
3. Negative tests：ID欠落、重複、曖昧な適用、異版SHA、無権限、偽ADOPTED、捏造Run、誤Cross-DBリンク、NDVI中間式のEN01正式算式転用を拒否。
4. Viewer本体と分析6モジュール・既存GIS・M04のHTML/JS/data SHAを親C7と突き合わせ、変更なし。両Explorerで検索/フィルタ/ノードクリック/戻る/Context/図表のChromiumテスト、できればMac GUI。地図はローカルHTTP経由で確認。

### D. 保存・監査・引き渡し
1. 成果は**一つのC8統合派生版**：新規コード・原本出典台帳/ID、JSON/CSV、テスト、run manifest、図版SVG/画面キャプチャ、図内包HTML、previewable PDF、ZIP+SHA。細分バージョン乱造を避ける。
2. GitHubには公開可能なコード・資料のみ。Private原典/Viewer完全ZIPはGoogle Driveの正確な `GeoAI Platform` 内へ別版保存、再取得して実バイトSHA/CRCを検査。Master Catalog ASSET/LOCATION/AUDIT_LOGとIssue #64を更新し、登録レコードの回読まで完了する。
3. 最終報告は「完成した実画面と実データ」「実測試験結果」「残るアクセス/HOLD」「研究責任者の実質判断」の4項目だけを簡潔に提出する。

## 3. 停止条件
正式DB・元C7/rc7・GIS・M04・原単位値・科学的採否を変更しない。新係数/関数の採用、本番公開、Viewer正式merge、原本移動/削除/上書き、共有権限変更は研究責任者の明示判断を求める。ただし、調査・技術修正・実装・合成/実データテスト・別版保存・台帳追記は止めない。

## 4. 証拠ゲートと現状態
GitHub公開基礎台帳の選択回読済み：12指標、45値（candidate 38／legacy 7；値ID45一意）、16出典、11種の係数IDが実登録値に出現。12指標の科学採否欄は全件 `not_established`。これは公開CSVの構造検査であり、Mac SQLite現物や科学精度を検証したわけではない。

**Runbook登録とIssueコメントは独立Agentを起動した証拠にならない。** Agentによる実行開始時はRun ID・実際の取得先・生成物・検証を記録する。実体なしのPASS禁止。
