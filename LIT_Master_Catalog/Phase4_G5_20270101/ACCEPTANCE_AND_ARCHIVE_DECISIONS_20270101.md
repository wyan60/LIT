# LIT G5 正式研究版受入・Phase1〜4包含確認・旧資産整理の決定記録
2027-01-01｜研究責任者判断／追記型管理記録

## 1. 現行基準版と検収
- 現行の**Private研究用基準版**：`LIT-P4-G5-FORMAL_CANDIDATE_v1.0_20270101_PRIVATE.zip`（ファイル名に CANDIDATE が残るのは作成履歴であり改名・上書きしない）。
- **研究責任者検収：USER_ACCEPTED / PASS**。2027-01-01にMac実機で統合トップの新規アイキャッチ5点と、LIT-AE、LIT-ES、LIT-LI、Knowledge Dashboard、Knowledge Agentの表示確認後、明示的に受入。
- バイト数 **161,841,428**、SHA256 `e539ec86f9a795c213989bce92722e14b874594c0be20f1c708d52692ed58580`。ZIP CRC、内部manifest、F91/RC8起動検証、HTTP 15/15、意図的な画像改変の拒否、Private Drive分割5件の再取得と再結合SHA照合がPASS。
- Private Drive：https://drive.google.com/drive/folders/1pZCMWVWNflrywGKiD5wPA9EAwelbcQcl
- Issueの研究責任者判定・画面エビデンス：https://github.com/wyan60/LIT/issues/76
- **受入範囲**：Private研究版の統合画面・モジュール表示、既往の機械検証・保存検証。新Runtime全操作の独立試験、科学的採用・原単位/式の承認、Web/配布版公開は含めない。

## 2. Mac旧G4との差分確認の扱い
- 以前の `COMPARE_WITH_MAC_G4.py` 実行では共通1,073ファイル、差分・欠落23件。出力に示された23件はすべて `__pycache__/*.pyc` のバージョン別キャッシュ。
- **キャッシュ除外後の非キャッシュファイル全件SHA照合は未完了**。研究責任者はこれを独立の残留検証として扱い、G5研究版受入を妨げない判断。
- G4の `START_G4_SINGLE_PORT.command` は既存Runtimeを検知して `RUNTIME_PARTIAL_STATE` で停止したが、これをデータ破損と認定しない。既存G4 Runtimeと旧RC8/F91の原本を削除・移動・上書きしない。

## 3. Phase1〜4の包含に関する現状
- 研究責任者は「この最終フォルダにPhase1〜4が全て入っていると思う」と述べ、**G5を今後のLIT研究開発の基準版として採用**した。
- これは**Phase1〜4の全データ・全中間成果・全実験ログ・全図版・全独立原本のバイト包含確認済みを意味しない**。現時点では内部包含の厳密な全件照合は未実施であり、`INCLUSION_UNVERIFIED` と記録する。
- Master CatalogをPhase1〜4の複数保存先（GitHub公開/非公開、Private Google Drive、Macローカル、Library）と系譜を引く唯一の横断インデックスとして継続する。G5 ZIPだけに所在管理を移行しない。
- Phase1の図版入り総括、Phase2 I〜VIII、Phase3のRC8/検証、Phase4 Knowledge Boundary・G4/G5、工程別HTML/PDF/ZIP原本を保持。

## 4. 後日実施するPhase1・中間フォルダ整理（現時点未着手）
**現段階は保存のみ。削除・移動・重複統合・GitHub/Driveの上書きは禁止。**

次の独立工程で行う：
1. G5最終フォルダ、Phase1の既往フォルダ、関連するPhase2〜4中間フォルダの所在をMaster Catalogから確認。原本と展開コピー、作業用一時物、独自研究証拠の区別を行う。
2. SHA256、サイズ、相対パス・資産ID・参照リンク・保存先を使い、**バイト重複**と**固有研究成果**を分ける。古い版でも図表、原データ、計算過程、検証ログ、マニフェスト、パラメータ、スクリプト、再現手順の固有性を確認する。
3. `RETAIN`／`ARCHIVE`／`CANDIDATE_FOR_REORGANIZATION`／`UNVERIFIED` の非破壊分類表と依存関係の一覧を作る。整理案は現在の原本を動かさず提出する。
4. 研究責任者が内容・科学的価値・復元可能性・保全方針を検収した後に、必要であれば別工程として移動/整理を行い、ASSET/LOCATION/AUDIT・SHAを更新する。
5. 実体の削除・上書き・共有設定変更、公開、正本の置換は**別途明示的承認**まで実施しない。

## 5. 既存工程別報告の閲覧
- Technical Report Portal **v0.3 USER_ACCEPTED**（Phase2 Technical Reports I〜VIIIの独立入口）。
- Phase1〜4の報告書索引330件は「所在レコード数」であって、330本すべての図版やリンクが独立検収された意味ではない。
- 報告書閲覧ポータルの追加修正は当面行わない。今後の技術報告は図入り自己完結HTML、原図保全、SHA照合・台帳登録を継続。

## 6. 今後の研究開発
- G5研究版を不変のベースラインにして、次工程はAE/ES/LI Knowledge Core横断整備、Knowledge Agentの拡張へ移る。
- Phase1旧資産整理をKnowledge Core開発の阻害条件にしない。
- 未承認・NULL・216件の科学的HOLD、AE–ES意味対応、施設農業推計、景観別関数型原単位等の科学的採否は従来どおり別ゲートに保持。

## 7. 根拠・受入と残ゲート
- G5 v1.0公開安全な状況記録：[STATUS_AND_ACCEPTANCE.md](STATUS_AND_ACCEPTANCE.md)。
- 既往Phase3 RC8の研究責任者技術凍結：[`Development_Freeze_20261229/FREEZE_STATUS_AND_DECISIONS.md`](../Phase3_Closeout_20261228/Development_Freeze_20261229/FREEZE_STATUS_AND_DECISIONS.md)。
- 非キャッシュSHA全件照合は `FOLLOWUP_HOLD`、全Phase1〜4バイト包含照合は `INCLUSION_UNVERIFIED`、旧資産整理は `DEFERRED_NOT_STARTED`。
- この決定記録は**実体整理を実行した記録ではない**。今後の独立工程の入口として使う。
