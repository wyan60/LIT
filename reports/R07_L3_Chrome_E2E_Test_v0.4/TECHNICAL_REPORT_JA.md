# R07-L3 v0.4 Chrome E2E試験キット（2026-12-24）
**静的・Node試験PASS / 実Mac ChromeはHOLD / 後続工程未着手**

R07 v0.3のPrivate正本を変更せず別派生版を作成し、テスト専用ラスタ・ベクトルの登録／除外を確認する。図版入りHTMLとSVGは派生ZIPにも収録した。これは実データを追加した研究成果ではなく、独立テスト用に既存表示バイトを複製したもので、画面ラベルには「【TEST】」を表示する。GitHub本体のLayer Registryを変更しない。

- 追加TEST projectionは既存45行＋テスト2行の**合成**であり、正式台帳の47行ではない。
- `tools/toggle_e2e_test.py off|on|off` により16→18→16件のmanifest生成がPASS。再読込するとTESTラスタのSelectとTESTベクトルcheckboxが追加・除去される設計。**実Chromeの視認・操作はまだ未検収**。
- SHAはテスト用複製の元v0.3表示資産の値を独立照合。元Viewerファイルは全てbyte一致。既存NodeテストPASS。追加アセットは現行Viewerへ書き込まない。
- Private ZIP: `LIT-P6-MAP-AUTO-001_v0.4_20261224_PRIVATE.zip` (6,767,459 bytes)、SHA-256 `185fd0712808b8a8343513e9be95fc7f180ddec369b9098a83661a8512fe446d`。ZIP CRCと内部141ファイルSHA、Private Library回読byte一致PASS。
- Library所在: `/LIT_R07_Private/Prototypes/`。

## Mac操作
1. v0.4をDownloadsへ展開、ターミナルで展開フォルダに移動。
2. `python3 tools/toggle_e2e_test.py off` → `python3 -m http.server 8789 --bind 127.0.0.1`。
3. Chromeで `http://127.0.0.1:8789/lit-es-viewer/`。追加TEST表示がないことを確認。
4. **別ターミナルで**同じ展開フォルダから `python3 tools/toggle_e2e_test.py on` → Chrome強制再読込。追加TESTラスタ・ベクトルが表示できることを確認。
5. 同様に `off` → Chrome強制再読込で双方消えることを確認。

既存のA05値、GH50/GH75、Z03、AE画面・レポートの機能を変更しない。AE汎用overlayはHOLD。道路価格のクリック、科学的妥当性・公開権限もHOLD。 **R07-L3の検収結果報告までR07-L4/R08に進まない。**

![検証フロー](E2E_FLOW.svg)
