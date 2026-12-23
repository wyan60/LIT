# LIT成果物（ZIP・展開フォルダ）命名規程 v1.0
2026-12-23｜研究責任者指示による新規採用｜今後の新成果から適用

## 1. 基本形式
**ZIPと展開先ディレクトリには同じ成果識別名を用い、ZIPのみ `.zip` を付ける。**

```text
<ASSET_ID>_<VERSION>_<DATE>_<ACCESS>.zip
<ASSET_ID>_<VERSION>_<DATE>_<ACCESS>/
```

例：
```text
LIT-P3-UI-001_v0.2_20261223_PRIVATE.zip
LIT-P3-UI-001_v0.2_20261223_PRIVATE/
```

- **ASSET_ID**：Master Catalogの`ASSET_REGISTER.csv`に登録した**安定ID**を使う。新しい工程成果なら、作成前に新しいIDを割り当てて登録する。例：`LIT-P3-R04-REPORT-001`。既存IDを持つUI改訂は`LIT-P3-UI-001`の版更新で対応。名称だけの一時IDを勝手に増やさない。
- **VERSION**：`v0.1`, `v0.2`, `v1.0`等、当該資産の版。変更した出力は別版、既存ファイルを上書きしない。
- **DATE**：そのパッケージを作成した日付（JST、YYYYMMDD）。過去の測定年・出典年と混同しない。
- **ACCESS**：`PRIVATE` / `PUBLIC`。機微なデータや権利未確認素材が含まれる場合はPRIVATE。診断/承認状態をPUBLICと同義にしない。
- 詳細な`R04`、`ES`、`GH50`、説明タイトル、Run IDは同梱`PACKAGE_MANIFEST.json`およびカタログで管理する。略称乱立・長すぎるファイル名を避ける。

## 2. 工程・種類の対応（例）
| 工程・資産 | IDと今後の成果名の例 | 説明 |
|---|---|---|
| UIレイアウト改訂 | `LIT-P3-UI-001_v0.2_20261223_PRIVATE.zip` | 既存資産`LIT-P3-UI-001`の次版 |
| R04 LIT-AE小地域レポート | `LIT-P3-R04-REPORT-001_v0.1_20261223_PRIVATE.zip` | **新規登録した場合のみ**使う候補ID |
| R05係数来歴の読取 | `LIT-P3-R05-METHOD-001_v0.1_YYYYMMDD_PRIVATE.zip` | 事前台帳登録が必要な例 |
| 新規公開用技術報告 | `LIT-P3-R04-REPORT-001_v0.1_YYYYMMDD_PUBLIC.zip` | 公開可能な内容だけに分離した場合 |

## 3. 展開と運用
- 開発コピーの配置例：`~/LIT/LIT_Development/<ASSET_ID>_<VERSION>_<DATE>_<ACCESS>/`。この親ディレクトリは整理案であり、既存フォルダ移動を強制しない。
- パッケージ内部の最上位ディレクトリも原則同じ成果識別名にする。既存Viewerの必要内部相対パス（`lit-shell/`、`lit-es-viewer/`等）は**その下で維持**して、リンクを壊さない。
- 書き込み先が存在する場合は**停止して別版・別Run**。既存資産や正式Releaseを無条件に上書きしない。フォルダを単に複製するときも新名称と登録所在を明確にする。
- GitHubのソース格納先は既存の正式パス・規定を優先し、過去のパス変更はしない。Library/Mac/Driveの新しいZIPの所在は`LOCATION_REGISTER.csv`に登録する。
- 原則はZIPと展開ディレクトリの同一basename。作業中の`_WORK`など一時名は正式保存前に正規化し、成果受入ログに実際のファイル名とSHAを記録する。

## 4. PACKAGE_MANIFEST最小項目
`asset_id`, `version`, `stage_id`, `created_at_jst`, `archive_name`, `directory_name`, `origin_refs`, `dependencies`, `files`（相対path/bytes/sha256）, `validation`, `scientific_approval`, `access`, `acceptance_status`。
ZIP自身のsha256は外部`READBACK_RECEIPT.json`/台帳に保存し、自身のZIPの中へ含めない（循環を避ける）。

## 5. 旧資産との互換・禁止
- R02、R02N、R03、R03-UI等の**これまでのZIP/フォルダとSHAは歴史原本のまま残す**。今回の命名変更のみを理由に再圧縮・改名・ハッシュ変更をしない。
- Phase2正式Release`~/LIT/LIT_Phase2_v1.0/release`は今後も不変。LIT-AEブランド変更は派生版のみ。
- 名称に`PASS`や`FINAL`、`APPROVED`を安易に埋め込まない。技術PASSと科学承認は`manifest`の別属性。
- 日付と版が一致する複数runはRun IDまたは明示的なサブ版で区別して、既存ZIPへ上書きしない。

## 6. 適用時点
本規程は**次の新規生成・版更新から適用**。既存成果を再命名せず移行の連続性を守る。変更・例外はMaster CatalogとAUDIT_LOGに記録する。
