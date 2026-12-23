# R02 v0.2 — MapLibre v6ローカル依存対応・検収報告

2026-12-23｜**BOOTSTRAP_SOURCE_PASS / MAPLIBRE_VENDOR_NOT_YET_INCLUDED / MAC_BROWSER_HOLD**

## 1. 今回判明した不具合

R02 v0.1 は `https://unpkg.com/maplibre-gl@6.22.0/dist/maplibre-gl.js` を通常のscriptとして読み込んでいた。**MapLibre GL JS v6はES Modules専用**で、v5までのUMDファイル `maplibre-gl.js` は廃止された。ユーザー提示スクリーンショットの「静的地図モード」は、このAPI/配布形式不一致を含む依存初期化失敗によるものであり、ネットワーク障害だけに帰属させない。

確認した原典：MapLibre公式v5→v6 Migration Guide（https://maplibre.org/maplibre-gl-js/docs/guides/v5-to-v6-migration-guide/）、公式ESM/Worker説明（https://maplibre.org/maplibre-gl-js/docs/）。固定版 6.22.0 を維持する。

## 2. 変更内容（旧Release・旧R02 v0.1は保全）

| 要素 | v0.1 | v0.2 |
|---|---|---|
| MapLibre JS | 廃止済UMD URL `dist/maplibre-gl.js` | `import('../vendor/maplibre-gl.mjs')` |
| Worker | 暗黙 | `setWorkerUrl(new URL('../vendor/maplibre-gl-worker.mjs', import.meta.url).href)` |
| CSS | CDN | `./vendor/maplibre-gl.css` |
| Runtime版の検証 | なし | `getVersion()==='6.22.0'` |
| Runtime取得 | 毎回CDN | 初回だけMacで `npm pack maplibre-gl@6.22.0 --ignore-scripts` |
| Runtime SHA | なし | インストーラがtarball・mjs・worker・css SHAを `vendor/RUNTIME_SHA256.json` に記録 |
| Inspector長いsystem_id | 折返しが不十分 | long IDをword-break/overflow-wrapで表示 |
| MapLibre不可 | 静的地図に切替 | 静的地図に切替（実動作と誤認しない） |

## 3. 実際に作成・検査した成果

- **非公開ZIP**：`LIT_ES_R02_Viewer_v0.2_BOOTSTRAP_PRIVATE.zip`
- **保管先**：ChatGPT Library `/LIT_R02_Private/LIT_ES_R02_Viewer_v0.2_BOOTSTRAP_PRIVATE.zip`
- **バイト数**：382,168
- **SHA-256**：`d7217b4b817fd33788e1c7cc426c1fe54d972e7be52e0d3c8c55e9cca3c87f45`
- **保存後回読**：Library再取得のバイト一致／SHA一致、ZIP CRC全件合格、内部20ファイルのSHA256一致。
- **静的回帰試験**：`node --check src/app.mjs`、座標11地点/格子1,716、GH50/75・Z03の108地点、GH50 code160=2,121、GH75=1,502、差619すべてPASS。
- **未検証**：MapLibre 6.22.0 実コードの動的import、Worker/WebGL描画、Chromeズーム・パン・クリック（この環境ではnpm registryにアクセス不可）。

**重要**：今回のBOOTSTRAP ZIPにはMapLibreのJS・Worker・CSS本体は含まれていない。インストーラによるMacでの**一度だけの取得**が必要。したがって「オフライン完備版」「MapLibre実ブラウザPASS」とは扱わない。元のR02 v0.1とは異なる正しいESM形式を実装済み。

## 4. Macでの実行・検収

1. ダウンロードしたZIPを**既存Releaseの外**へ展開し、`lit-es-viewer`へ移動。
2. Node/npmが利用可能なMacで、以下を**一度だけ**実行（npm registryへのネット接続が必要）。

```bash
python3 install_local_maplibre.py
node tests/test_grid.mjs
node tests/test_r02_data.mjs
python3 -m http.server 8766 --bind 127.0.0.1
```

3. Chromeで `http://127.0.0.1:8766/` にアクセス。表示状態が **「MapLibre GL JS 6.22.0・ローカル同梱・地図操作有効」** であることを確認。
4. パン・ズーム・fit、GH50/GH75切替、16型凡例、Z03 ON/OFF、透明度、選択地点/セル中心、Inspector、ブラウザコンソールを確認。静的地図モードの場合はHOLD。
5. `vendor/RUNTIME_SHA256.json` と実ブラウザ結果・スクリーンショットを保存して検収。

初回依存取得後はlocalhost上で**ネット接続せず**実行可能な設計（背景地図・外部タイル使用なし）。ただし真のオフライン動作はMacで実際にネットワークを切った試験後にのみPASSとする。

## 5. 検収の境界

- R02 v0.2 **SOURCE_AND_DATA_PASS / MAC_NPM_SETUP_PENDING / MAPLIBRE_BROWSER_HOLD**。
- 旧R02 v0.1、LIT-AE正式Release、A02/A05原本を変更していない。
- 分類体系16、表示色、GH50/GH75は科学的に未承認の診断表示。
- R02を完了扱いにせず、R02N/R03へは自動進行しない。

## 6. 出典・関連成果

- R02 v0.1 技術報告 `reports/R02_LIT_ES_MapLibre_Prototype_v0.1/`
- R01地図データ契約 `reports/R01_ES16_Map_Delivery_v0.1/`
- 横断仕様 `specifications/LIT_Cross_Phase_Specification_v0.8.md`
- MapLibre公式移行ガイド https://maplibre.org/maplibre-gl-js/docs/guides/v5-to-v6-migration-guide/
