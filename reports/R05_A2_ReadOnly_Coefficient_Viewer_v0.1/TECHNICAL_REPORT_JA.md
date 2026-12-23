# R05-A2 v0.1 原単位・評価来歴の読取専用Viewer

2026-12-23｜**STATIC_AND_PRIVATE_ARCHIVE_PASS / MAC_BROWSER_HOLD / DIRECTOR_GATE**

## 目的とデータ契約
LIT-ES A05成功Viewerに「原単位・根拠（読取専用）」を追加。地図選択セル、Z03またはGH50/GH75同質ポリゴン、評価指標12・変種27をそのまま引き継ぐ。上流評価成果（A02/A03/PR03訂正/A04/K14）、原単位ID、基準登録件数、単位と分母、注意・科学的承認状態、元GitHub証拠リンクを表示する。A05実評価の数値、状態、シナリオを更新しない。

元のA05最終行には`value_id/rule_id/run_id`が埋め込まれていないため、**27変種すべてA05実使用原単位ID=UNVERIFIED**と表示する。A03に明示されたIDは「上流設定ID」であり最終値の実使用確証ではない。EN04 baseline登録0件とK18u研究候補249件、K19算術45件（41一致/1不一致/3保留）を区別する。係数DB書込・科学的承認・地域移転の自動採用は行わない。

## 構成と保全
- 元Mac成功版 `LIT-P3-UI-ES-001_v0.1_20261223_PRIVATE.zip` を派生元とし、正式Phase2 Releaseや既存R03実働版を不変更で保存。
- `lit-es-viewer/index.html` に表示領域、`src/provenance_core.mjs`（純粋な27変種契約）、`src/provenance_panel.mjs`（DOM表示）、`data/provenance_readonly_v0.1.json`（R05-A1確認済メタデータ）を追加。
- `src/evaluation_panel.mjs`の表示関数からread-onlyレンダーを呼び、A05選択と同期。元A05計算関数・元payloadは改変しない。
- 元成功版の非管理ファイルを除く36件のうち32件バイト同一、4件はREADME/HTML/evaluation_panel/CSSの派生変更。
- ローカルに表示する個別baseline値は**7つの登録例のみ**。45件全行はGitHub元CSVリンクで確認可能。表示している例の値を「A05実使用値」と呼ばない。

## 静的受入
| テスト | 結果 |
|---|---|
| R05 12指標と27変種のキー対応 | PASS |
| A05実使用value_idは全27変種UNVERIFIED | PASS |
| PR03訂正ID・EN04 baseline 0件・EC02感度仮説 | PASS |
| R03 A05 27変種・12default・81 totals | PASS |
| R02 108セル/GH50・GH75/Z03 | PASS |
| 元Gridの11座標/1716格子 | PASS |
| ESM JavaScript構文 | PASS |
| 元A05 JSON.gzのバイト一致 | PASS |
| ZIP内部44ファイルのSHA/サイズ・CRC、Library再取得byte一致 | PASS |
| **Mac Chrome表示・リンク操作・評価単位切替** | **未実施、HOLD** |

## 成果
- 非公開ZIP：`LIT-P3-R05-A2-001_v0.1_20261223_PRIVATE.zip`、**2,438,124 bytes**、SHA256 `1da9f7f6194e0b7a69eb52b492a4968ab45000d7b2c20aede5944d8e284e3e53`。
- ChatGPT Private Library `/LIT_R05_Private/Accepted_Prototypes/`へ保存後、raw再取得して完全byte一致、SHA・ZIP CRC PASS。
- ZIP内に実働派生Viewer、元A05評価payload、診断メタデータ、テスト、PACKAGE_MANIFEST、MD＋図版入りHTML＋SVGがある。元ファイルを書き換えない。

## Mac検収
ZIPを旧版と別フォルダに展開し、最上位フォルダへ移動：
```bash
cd lit-es-viewer
node tests/test_r05_provenance.mjs
node tests/test_r03_eval.mjs
node tests/test_r02_data.mjs
node tests/test_grid.mjs
cd ..
python3 -m http.server 8784 --bind 127.0.0.1
```
Chrome `http://127.0.0.1:8784/lit-es-viewer/`。地図の有効セルを選択→A05評価パネルでPR-03・EN-04・EC-02等を選ぶ→下の「原単位・根拠」の表示を確認。GH50/GH75、Z03/ポリゴン切替、候補係数の警告、GitHub原典リンクを確認し研究責任者が検収。

**この段階ではR05-A2はMacブラウザ検収待ち。R06は開始せず、独立Agent起動とも表現しない。**
