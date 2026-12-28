# LIT Phase3 到達点・残課題・Knowledge Core共有設計の整理

**2026-12-28｜研究責任者確認事項の集約｜管理上の判断記録（科学的正式採用や最終リリースではない）**

## 1. 今回の確定方針

1. **LIT-AEとLIT-ESは、独立した2つのViewerのままでよい。** ESはAEの景観認識・分類とその検証成果を利用する評価応用であり、最終的なトップ画面一本化をPhase3最小統合版の必須条件としない。
2. **Knowledge CoreはL2の単一の論理共有基盤**とする。AE固有の景観認識・GeoFM・PCA・分類解釈と、ES固有の評価指標・原単位・計算・検証判断を区別する。分類IDや景観変数の説明・出典・版・検証根拠などの共有知識は複製せず、共通IDと来歴で参照する。両Viewerで実体DBを強制的に単一化するという意味ではない。
3. **AE Knowledge Coreの本格整備は未着手・未完了である。** C8.1/C9のKnowledge ExplorerやD1fの76候補は、AE Knowledge Coreの完成を意味しない。将来のAE知識拡充は同じ論理Knowledge CoreのAE領域を充実させる計画とする。
4. **AE知識→ES知識への影響を構造的に追跡する。** AE区分・地形・土地利用・GeoFM/PCA・検証が、ES16の区分・適用条件・説明変数・原単位・結果解釈へどう影響するかを表現し、ESの結果でAE区分のfitness for purposeを再検証できるようにする。ES結果はAEだけで決まらない。
5. **AE15–ES16の対応ダイアグラムと15×16マトリックスは有用だが後日**。表には両区分の実名称、共通空間単位、セル/面積重なり、行列比率、未対応を付け、面積対応と意味・評価への因果影響を区別する。交差集計をまだ実測していない段階で、実線の1対1対応や係数的な関係を捏造しない。
6. 2026-12-28に提供された4ページのGUI修正意見（地域名、ES16実名称、選択候補/グラフ名称、M06 FAQ）およびAE/ESトップ画面の整理は、**後続UXバックログ**として保持し、現行RCの検収に影響しない限り後回しとする。
7. **次期研究開発は計画のみ**。景観別関数型原単位の新規推定、AE Knowledge Core本格整備、GeoFM意味解釈の高度化、Nexus、Agentic Spatial Intelligence、科学的精度拡張はPhase3最小統合版の完成条件にしない。

## 2. 実装と検証の現在位置

| 構成 | 現在の状態 | 証拠と境界 |
|---|---|---|
| LIT-AE Viewer | 既存の景観分類・5/10/15階層・2017研究成果を再利用 | AE原本の32地域JSON SHA照合済み。AE Knowledge Coreの整備とは別。 |
| LIT-ES Viewer M01〜M06 | 既存6モジュール・ES16・GH50と評価系列を維持 | C7/8.1のMac GUI検収と既往評価監査を再利用。新RC全モジュールの新規Mac一括検収は未確認。 |
| 原単位管理 | 12指標、基準登録45値（候補38・歴史参照7）、出典16を表示 | 旧値・候補値を科学的ADOPTEDとはしない。 |
| Knowledge Explorer | 36評価系列・Phase2景観参考76組・動的グラフを表示 | C8.1動的グラフはMacでユーザー確認。76組の実計算依存・正式Cross-DBリンクは0件認定。 |
| C9 SQLite Adapter | 指標→定義→登録値・Rule・適用条件→観測・出典を読取専用接続するコード | 合成DB/Chromium 9/9 PASS。**C9のMac正式原本での起動Receiptは未提示／実JOIN検収HOLD。** |
| AE–ES 統合RC | 同じZ03のAE分類とES診断・評価を並列参照する機能を実装 | 32/32 Z03 ID・セル数・面積整合、AE32ファイルSHA PASS。新しいAE×ES GUIのMac検収HOLD。**AE15→ES16の区分交差・意味的対応を認定したわけではない。** |
| 保存・系譜 | RC ZIP・図版入りPDF/HTMLと公開コードをGitHub/Drive保全 | RC実体SHA/CRCとDrive再取得回読PASS。正本Viewer・正式係数DBは変更していない。 |

## 3. 残課題の優先順位と終了条件

### Phase3最小統合版に必要な最終ゲート（順序付き）

**G1 — Mac正式SQLiteの実原本照合（最優先）**：最小統合RCの `viewer/START_LIT_VIEWER.sh` からC9接続レシートを確認。原本2種の登録SHA、before/after一致、quick_check/FK、WAL/SHM拒否、正式Phase3 DB内Value–Rule–Observation–Source関係を少数の実レコードで画面と突合する。接続できなければACCESS_HOLDのまま。旧A05歴史的行別RunやPhase2→Phase3の意味的DBリンクを推測しない。

**G2 — MacのAE–ES横断GUI確認**：Z03選択・空地区・AE5/10/15構成・ES16診断・評価結果・原単位/Knowledge Explorer導線を実画面で確認。既存M01〜M06や地図はC8.1/C9と同等であることを必要箇所だけ回帰検査。AE分類とES16区分の実際の15×16重なり行列の構築は現段階の必須ゲートではない。

**G3 — 最小統合版の凍結判断**：G1・G2検収記録、出典・公開区分、起動・配布マニュアル、SHA/CRC、登録台帳をまとめ、研究責任者が「技術的最小統合版」の正式凍結を別途判断する。研究成果や係数の科学的正式採用とは別ゲート。

### 後続バックログ（Phase3完了を妨げない）

**B1：AE Knowledge領域の本格整備**：C11/C12/G2、GeoFM、PC2/5/10、NDVI、地形、土地利用、制度、分類根拠、科学的説明と検証の接続を共通Knowledge Coreに追加。重複登録を避ける。

**B2：AE15–ES16対応の実測マトリックス／ダイアグラム**：同一10mグリッドまたは妥当性を確認した空間交差に基づく15×16セル・面積共起、正規化方法・対象時点・区域/欠測の明示。「重なり」と「科学的機能影響」を区別。AE区分が原単位とES評価へ影響する経路は個別に検証。

**B3：GUI/UX整理**：別Viewer維持を既定とし、トップ画面は必要時に改善。地域名、ES分類名称、原単位の実名、Knowledge Graphの実名・説明、M06 FAQ。

**B4：研究拡張**：関数型原単位、新しい推定/校正、外部データ精度検証、Nexus、Agentic Spatial Intelligence。計画のみ。

## 4. 不変とする科学的・管理上の境界

- AEの景観区分がESの評価区分・適用条件・結果に影響し得ることを前提にするが、AEだけでESを一意決定すると主張しない。区分の面積重なりと科学的解釈を区別する。
- G2-04 `NDVI ~ PC2 + PC5 + PC10` はNDVIの中間説明モデルであり、EN01炭素密度の正式原単位・評価式ではない。
- 旧A05（27系列）を含む36評価系列の歴史的Value/Rule/Runの真性認定、76のPhase2関連候補の正式Cross-DB計算依存、科学的係数採用は未承認/HOLD。欠測/NULLを0に置換しない。
- 既存正式DB・rc7/C9/AE/ES原本・評価結果を変更・削除しない。新規成果は派生版で保全する。

## 5. 資産・参照入口

- [Master Catalog](https://github.com/wyan60/LIT/tree/main/LIT_Master_Catalog) — 所在・版・承認・検証・依存の横断索引。
- [Phase3最小統合RC](https://drive.google.com/file/d/1Iv5_eZDbRapwHKKilfK8k7upUbGtGp5q/view) — Private 派生 ZIP、既存検査記録を再利用。
- [AE–ES統合RC技術報告](https://github.com/wyan60/LIT/blob/main/LIT-KC/Phase3_Minimum_AE_ES_Integrated_RC_v0.1/PHASE3_MINIMUM_TECHNICAL_REPORT.md)。
- [Knowledge Core共有設計判断](https://github.com/wyan60/LIT/blob/main/LIT-KC/Knowledge_Integration_Decision_20261228.md)。
- [C9原本接続技術報告](https://github.com/wyan60/LIT/blob/main/LIT-KC/Coefficient_Management_Design_v1.0/C9_Physical_SQLite_Readonly_v0.1/TECHNICAL_REPORT_JA.md)。
- [Phase3 Issue #64](https://github.com/wyan60/LIT/issues/64)。

**結論：Phase3最小統合版の機能構成・資産保存は成立。最終完成（formal freeze）はG1–G3ゲート未通過のためHOLD。AE Knowledge領域の本格構築とAE15–ES16科学的対応の新規推定は次期計画へ分離する。**
