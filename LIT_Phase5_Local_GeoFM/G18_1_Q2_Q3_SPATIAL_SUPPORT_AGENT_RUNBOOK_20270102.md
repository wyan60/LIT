# G18-1: Q2/Q3事前選定・空間支持の独立診断（Agent handoff）
2027-01-02 / RUNBOOK_READY / MAC_NOT_EXECUTED

## 背景と保存済みの陰性結果
G18-0 `G18_20270102_154306_770af4a0`: Q1 heldout内、G17の96中心から地形支持56セル分を除くと、地理境界のみの最大候補でも0中心・0窓。\
既存の科学的評価を変更しない。旧事前登録を緩和・上書き・後付けで解釈し直さない。

## 対象と目的
**G18-1は新たな独立した事前診断。** G12の既存Q2とQ3のheldout領域から、G17で使った96セルの地形支持範囲（Chebyshev距離56セル、560m）の外側に、完全な8×8セル窓を確保できるかを **推論前・モデル出力閲覧前** に診断する。C11/G7検証済み地形とS2の派生格子、およびQ2/Q3 foldマスクをREUSEする。

検査コードは会話成果`g18_1_site_preflight.py`。Macの`lit`環境でPython/NumPy/SciPyのみ、既存私的G16C `TILE_SELECTION.json` とG7 masks/validフラグを読取り専用で利用。学習0、推論0、Knowledge Core照合0、モデル重みロード0。結果と原選定指紋はプライベート保存し、公開時は集計のみ。

### 停止と次の動作
1. Q2/Q3の空間支持診断を実行し、地理境界上限・地形56セル・S2 4セル+近傍9セルの順で候補中心/8×8窓件数を出す。G17の56セルhalo外を維持。既存元画素・全履歴の再監査をしない。
2. いずれもゼロなら `HOLD_NO_SEPARATED_SUPPORT_IN_Q2_Q3`。再学習や別地域推論に進まず診断報告を作成。研究上の次の選択肢は領域拡張や別地域の新規実験として別設計。
3. 候補があれば `SUPPORT_POSSIBLE_PREREG_REQUIRED`。まだ評価/推論はしない。候補数と空間分離のみ確認し、**別の事前登録**でモデル、評価地点、被験ブロック、比較方法、排除基準、主要仮説、seed、QA、統計上の依存性を固定してからモデル出力を見る。
4. **Q2/Q3はQ1とは異なる学習済みモデル**。比較は「同一モデルQ1の別地点への転移」ではなく、「同一学習方式の別foldモデルでの再現性」。G17地点がQ2/Q3の学習領域に含まれる可能性とfold間訓練域の重複を記録し、完全独立外部検証とは呼ばない。
5. G17で得た農地筆ρ=.583を場所や閾値の選択に使わず、G17のA結果を探索的な固定結果として扱う。Knowledge Coreは学習に注入せず、結果固定後に事後解釈のみ。景観精度 `NOT_TESTED` を維持。
6. Agentは候補診断・コード検査・結果保存を非破壊で連続実行できる。実行時は実在するRun IDと出力を記録。私的座標を公開しない。詳細技術報告はMDと図版埋込HTMLとPDF、数表、SHA、ZIP、GitHub+Drive+Catalog+Issue実体回読で完了。再学習・一括全域推論・公式分類採用は禁止。

## Mac実行例（スクリプトをMacへ配置後）
```bash
"$HOME/miniforge3/envs/lit/bin/python" "$HOME/Downloads/g18_1_site_preflight.py" --out "$HOME/LIT/LIT_Phase5_G18_Runs/G18_1_SOURCE_PREFLIGHT_20270102"
```
このコードは `--out` を省略すれば読み取り専用で標準出力のみ。実行済みであると断言せず、先行するG18-0に新しい結果を追記しない。

## 上流
- `LIT_Phase5_Local_GeoFM/G18_20270102_154306_770af4a0/G18_RUN_MANIFEST.json`
- `LIT_Phase5_Local_GeoFM/G18_20270102_154306_770af4a0/g18_site_gate.py`
- `LIT_Phase5_Local_GeoFM/G12_20270102_113825_748f0c01/g12_common.py`
- `LIT_Phase5_Local_GeoFM/PHASE5_DATA_REUSE_AND_HOLD_DECISION_POLICY_20270102.md`
