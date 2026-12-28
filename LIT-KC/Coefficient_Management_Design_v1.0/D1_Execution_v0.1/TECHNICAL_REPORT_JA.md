# D1 実行結果：Knowledge Core × 原単位Registryの読取専用接続監査
2026-12-28 ｜資産 `LIT-KC-D1-READONLY-AUDIT-001` ｜ **DETACHED_REAL_DB_PASS / FORMAL_ORIGINAL_HOLD / NO_WRITE**

## 現物検査
既存Libraryに保存された以下5本の既往証拠ZIPを直接取得・CRC確認し、T5/T7のSQLiteを展開して `mode=ro&immutable=1` と `PRAGMA query_only=ON` で検査した。T4/T6/T2の以前の監査報告は再利用したが、それをD1による正式原本の再検査と混同しない。

|直接検査した実体|SHA256|表数|SQLite quick_check|FK違反|
|---|---|---:|---|---:|
|T5 Provenance detached SQLite|`f5c7b24a37ee28c03b0012d1742d0ffbc32089df1ad2a7485c67de1d957ff36e`|10|ok|0|
|T7 Design03 detached SQLite|`b26045cec791be46f431d5842e443b1086fde1f68122cd8ae37921cc926bd4e8`|7|ok|0|

T7の7表はDesign03の提案SQL構造の表・カラムに一致。T5は3表が同名でも列定義は別版。T5/T7でformula_id+versionの共通キー2/2、variable_id 7/7、formula IOの基本キー7/7が一致した。式の文字列表現には注記差があり完全な計算意味同等性の検収ではない。

T7既存外部IDブリッジ5件の記録は保全。うちD1で**正式外部原本を直接再照合できなかった3参照**は、T7内に `LIVE_VERIFIED` と記されていても**現工程の外部原本真正性HOLD**として扱う。以前のT6の正式Phase3原単位DB17表・45登録値の読取検証を否定しないが、今回の原本バイト再取得は未達。Phase2正式Knowledge Coreも今回原本未アクセス。

## U01〜U03の参照契約（未実装）
- **U01一覧**：指標・系列・地域・時点・承認状態で既存係数/式を検索。取得不能や未承認を隠さない。
- **U02詳細**：値/式、分母、単位、観測年、土地利用年、係数年、評価年、観測空間単位、適用空間単位、原典、適用禁止条件を別フィールドで表示。
- **U03来歴**：既存stable IDで Value→Rule→Asset/Source→Run の検証範囲を明示。旧A05 392,877行の過去Value/Rule/Runは捏造せずNULL/HOLDを表示。
- 全返却はソース版/SHA付き参照専用Snapshotとし、未アクセス・ID不一致・複数候補・科学的承認HOLDは **fail-closed**。GETインターフェースは契約のみ。サービス実装や本番認証ではない。

NDVI–PC2/5/10の中間研究式はNDVI説明の候補、地形との相関は景観解釈用途に限定。EN01の炭素評価式、原単位、旧A05、正式Knowledge Core・Viewer・GIS、C2派生への変更はない。

## 成果物
- [図表入りPDF（3頁）](https://drive.google.com/file/d/1WteeaGuLyar9kqYykkhYjuZK3H4xqrQ8/view)。Drive側PDFバイトSHA `1b9b8a913d563ce7cff361d51519307f79996acebe1e47bf34724bc21e092e32` はローカル版SHAと異なる（変換あり）。レンダリングはローカルPDFを確認。
- [自己完結HTML・図2点](https://drive.google.com/file/d/1iC5xgDBiZSYWKQSLQu3oaia53j1wXY0t/view)、Drive SHA256 `2defe3cabe251b8da1f840d9f0d4dddcc470336a75838dafb0d56341b47d254d`。
- [公開用完全ZIP](https://drive.google.com/file/d/1enAbUJbaNJd9INjNjEdpThtHE0CLfAuB/view)、172,947 bytes SHA256 `f6040f37da1ebbb1d4364d41e84bd92a70aec62c23d36d5a319901ddfaab7015`。MD/HTML/PDF、比較CSV、GATES.csv、検査JSON、U01〜U03契約JSON、図原本、検査スクリプト、SHA256SUMSを格納。ZIP CRC PASS。原本SQLiteは重複同梱しない。
- [Private監査ZIP](https://drive.google.com/file/d/1ytlvp_CswTw_61wBu3DSWPEsFkQVtkr_/view)、3,035 bytes SHA256 `3a438de4a2a9cc7e6922adec8bf053d962eb5d7f1c262bfadd92c211cb0865a1`。Private外部ID Bridge詳細と直接SQLスキーマ監査JSONを格納。既存SQLite原本の重複コピーは含めない。
- [スキーマ差分CSV](https://drive.google.com/file/d/1UAEAHQ9SXOqV7QDqb6iMWwR9iPOEMEQ-/view)、[U01〜U03 API契約JSON](https://drive.google.com/file/d/1-siQv_oSQbAC-HBXR6bqg4Z3m5KnWlM0/view)。

## 研究責任者ゲート
- **PASS**：2実SQLiteのSHA/quick_check/FK、T5/T7既存キー照合、T7 Design03スキーマ照合、API候補、成果保存。
- **HOLD**：正式Phase2/Phase3正本のD1直接取得とPRAGMA、外部値IDの今回独立再検証、12指標36系列と正本の実行単位対応、旧A05 historical Value/Rule/Run、科学承認、本番影響・権限、D2実装。
- **停止**：新しい原単位登録・科学的ADOPTED・DB/Viewer書換・D2への自動進行は実施していない。
