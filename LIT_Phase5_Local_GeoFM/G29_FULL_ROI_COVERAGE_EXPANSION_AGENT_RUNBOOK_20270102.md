# G29｜全域10m格子への固定Local GeoFM適用拡大とS2/AE比較
研究責任者 GO / 2027-01-02 / EXECUTION_SPEC_CREATED; AGENT_NOT_STARTED

## 研究目標
G28で完成したQ1・342アンカー学習済み64D Transformerを変更せず、ROI候補167245セル（10m）へ可能な範囲で適用する。既存G28の28494適格中心・MPS 480 calls・アーカイブ検収は継承し再計算しない。約138751セルの未推論原因を解くことが先決。全域完全カバレッジを先に断言しない。

## G29-0 coverage diagnosis と事前固定
1. Master Catalog README/POLICY、G7/G12/G15/G16D、G28 final、C11/C12の既存台帳・原資料を選択回読。再取得、監査や元PCA計算を繰り返さない。
2. 167245候補全セルの欠落理由（重複フラグと排他的な主因）を集計し、terrain 56セル halo・13band欠損・S2元観測・H27建物・2021農地筆・train/heldout/purge・ROI境界・normalizer/token/shape supportを別々に図示。欠損地物と実在0件を混同しない。
3. モデル入力成立条件と独立性能評価の空間purgeを分離。独立性がない領域は探索的な地域内推論としてフラグを付けるが、heldout-safeと呼ばない。学習時の13×36 slot・mask・fold-specific train-only normalizerは変更しない。
4. terrain haloが不足する場合、既存G7/C11/C12登録元データにROI外の適切な同一定義・同一格子・観測支持が存在するか確認。原本にないデータをゼロ埋め・境界複写・外挿して有効にしない。境界の新しいmaskモードを試すなら互換性を別試験として事前登録しG28 strictと混合しない。
5. strict (G28) / expanded-input-compatible / unsupported を別IDで数値化し、セル数、カバー率、未推論の内訳、想定処理負荷、QA許容値、保留域範囲を固定したdiagnostic reportを保存。

## G29-A native inference
既存G28の28494推論済み64DをSHA・UID付きで再利用し、追加適格セルだけMac通常ターミナルMPSで推論。G16D/G28共通セルとタイル重複によるパリティ/入力同一性を先に確認。Mac Codex sandboxでXbyak Error11ならただちに単一のnative runnerを作る。モデル再学習0。欠測は欠測のまま。全候補の適用成功を偽装しない。

## G29-B common-support S2 AE Local GeoFM
追加セルで三者同一地点・同一前処理PCA（中心化のみ、軸z-score両方）、PC1-10累積/effective rank、各PC地図と独立スケールPCA-RGBを作る。G28の同一28,494標本結果と新しい拡張標本値は別母集団としてラベル付けする。旧C11/C12解析は参照して再実行しない。
新たな科学的論点：GEO（入力時の近傍S2遮断）とS2のPCA分散率が近い理由。実際に同じ空間構造か、PC scoresの同地点相関・CCA/RV等の部分空間対応、保留ブロック上の予測、地形/地物条件付き感度を別途定量化する。軸名や累積寄与率だけで一致とは判定しない。モデルがS2目標で学習したことと、推論時のS2遮断を明確に区別。

## G29-C reproducibility, reporting, archiving
新規図・集計・検査コード、自己完結HTML・MD・PDF、非公開フル解像度Viewerと公開粗集計、SHA256・ZIP CRC・run manifestsを作り、GitHub新規版、所有者限定Drive、Master Catalogへ登録して実体回読。G28/G27-E/正式Workbenchの旧版を改造しない。正確な座標・個別64D・重みを公開しない。科学的境界精度NOT_TESTED、正式採用HOLD。ブラウザ検収はGUI_NOT_VERIFIEDのまま実機だけ別。

AgentはG29-0→G29-A→G29-B→G29-Cを形式的な中間承認なく連続実行。Mac操作が不可避な時のみrunnerを提出し、ほかの処理を継続。全域達成不能なら欠落根拠と今後必要な原本を示し、可能な範囲の結果を正式保存。破壊的な変更/実験的な新学習は別承認。