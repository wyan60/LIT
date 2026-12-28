# LIT Phase3 Issue #65 — Final Integrated Viewer v1.0-rc2

2026-12-28 | Run ID **LIT-P3-ISSUE65-RC2-20261228** | 技術RC・未凍結

## 新しい実体
- 唯一の親: `LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip`、SHA256 `af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b`。親版から直接展開し、Preflight v0.1やRC1を親として**使わなかった**。
- 親304ファイルのうち**3件だけ修正**、301件不変、削除0。改変はAE–ES表示JSとlocalhost起動/検収スクリプトだけ。修正理由はES16表示12件打切り解除、全域復帰URL更新、Mac C9独立照合の任意実行。
- 新規追加はG1・G2検査ヘルパー、既往Run2証拠、Macガイド、図版・差分・テスト・manifest。G4-Aの格子由来Z03境界、AE/ES画像、32地域、M01–M06、Coefficient Manager、Knowledge Explorer、C9元接続コード・公開台帳、評価資料は**不変**。

## 今回の実行試験
- Node/Bash/Python syntax、実際のAE–ES manifestを使った隔離DOMテスト、C9合成フィクスチャ、ES9スイート、Shell同期、Z03地名・欠測ルールを直接実行。**23/23 PASS**。テスト詳細は `RUN_RESULTS.json`（失敗の場合は別途FAILとして扱う）。
- 否定試験や隔離DOMのPASSをMac実機・科学的承認には転用しない。
- C9正式Mac原本のValue/Rule/Observation/Source内部JOINと署名は未アクセス。ユーザーのC9 PASS_PHYSICAL_READONLYコンソールは既往の報告として維持。
- G2 Mac GUIは既往7項目中6 PASS。ただしAE–ES地域引継ぎ（Z03-7打戻、大5/中10/細15）は未確認。既存Mac検収がPreflight v0.1だった点を区別する。
- G4-A AE地図Z03表示は研究責任者USER_PASS。G4-B元AEのUTM/ROI35セル原因は別研究HOLD、Phase3の凍結非阻害。

## ゲート
| ゲート | 判定 |
|---|---|
| G1 Mac正式SQLiteと実連結 | HOLD（Consoleの物理PASSは既往） |
| G2 AE–ES GUI Z03引継ぎ | HOLD（静的テストは今回PASS） |
| G4-A 表示 | USER_PASS（既往Mac） |
| G4-B 元原因 | 科学的研究HOLD／Phase3非阻害 |
| G3 技術版正式凍結 | HOLD・研究責任者判断 |

## Mac手順・保全
`cd viewer && bash diagnostics/G1_G2_G4_MAC_GATE.sh`。公開可能なPUBLIC_G1_RECEIPT.jsonだけ共有可能、PRIVATE実ID/原本DBはMacに残す。Z03-7→AE×ES→大/中/細の各表示、全域へ復帰、Z03-3空を確認。G3判断は別ゲート。

技術報告・コード・Run2テストログはGitHubに公開可能な範囲のみ、PRIVATE完全ViewerはGoogle Drive GeoAI Platformに保存。正式AE/ES分類、DB、A05原本の上書きは一切しない。
