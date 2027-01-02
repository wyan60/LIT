# LIT Phase5 G10 実行・学習準備報告

`G10_20270102_095657_2c1bd9eb`

実入力準備・無学習基準 実行済み / Transformer学習 NOT_RUN

## 実行条件と実入力

包括許可を適用し、G9-Bの研究責任者承認待ちは引き継がない。第三者権利と閉域管理を維持。G9-Aの通常Mac MPS検収を継承し、制限付きCodexからの学習起動は行っていない。

G7派生資産を読取専用で再利用。Q0の32セル除外帯に加え、地形56セル、S2 4セルの支持包絡を区画内に拘束した。G7の分割指紋と一致。地形13とS2観測10は入力、予測対象は中心のS2観測10。地形の元観測時点とENV版の全バンド意味対応は未確定。

10セル間隔で訓練345点、保留86点を固定。G10の実支持検査11件とランナー等の検査12件は合格。H27建物と農地筆の形状・面積配分・30m文脈を追加。PLATEAU属性・100m LSTは別感度枠で未実行。

閉域の実入力一式はMacのアクセス制限付き領域に格納。公開向けZIP・Driveには原本、学習テンソル、座標、学生識別子、重みを含めていない。

![G10_REAL_INPUT_FIGURE](G10_REAL_INPUT_FIGURE.png)

## G10-3 文字資料の実処理

既存歴史TXTの原本SHAが一致し、1,748件をMac内で処理。元の調査日が不明なため付与日を観測日とみなさない。XLSとの87件差は補完せず、原本文や識別子を出力しなかった。

100mの支持単位で最低3寄与者をまとめ、同一寄与者・同一正規化文のfold越境を排除。文字長等と学習済み語彙を持たない文字n-gramの2表現を閉域で構築し、集計値だけを保存した。

支持条件を満たす文字アンカーはQ0〜Q3の訓練側に22、20、31、19点、保留側は全て0点。モデル性能でfoldを選んでいない。文字を欠損スロットで代用して三群比較を実行することは保留。

Y06は地域・経路の支持を拘束できる実体が未確認。語彙の分母・支持も未確定。現状のランナーは自然と複合の二群比較に縮約する。文字モデルの実行はNOT_RUN。

![G10_TEXT_SUPPORT_FIGURE](G10_TEXT_SUPPORT_FIGURE.png)

## 基準値と通常Macランナー

実S2の86保留点で可視近傍平均の反射率MSE 0.0006107、MAE 0.0183134。完全盲検の訓練平均はMSE 0.0006298、MAE 0.0186483。二つの値は利用できる情報が異なる課題の基準。

通常Mac用の非対話ランナーは、自然のみ、複合の同時投入、自然から複合への段階投入を同一Q0・seed・初期値・標本列・各60更新で実行する。可視窓と完全盲検を分離し、64D表現の近距離・遠距離診断も保存する。

ランナーの制限環境ガードを確認。現在の状態はWAITING_FOR_NATIVE_TERMINAL_EXECUTION。G10の最適化更新は0回。学習曲線、モデル比較、MPSメモリ、チェックポイントは未取得。

G10-1/2/4の学習は通常Macターミナルでrunnerを起動して収録する。G10-3を含む三群比較は、保留側に文書・寄与者の支持が残る分割設計が整うまでHOLD。

![G10_BASELINE_FIGURE](G10_BASELINE_FIGURE.png)

## 通常Macターミナルでの起動

実データとSHA付き入力は既存Macランフォルダにある。通常ターミナルでローカルのランナーを一度実行する。別の環境でGitHubから取得した公開ZIPに原本は含まれない。

```bash
bash "$HOME/LIT/LIT_Phase5_G10_Runs/G10_20270102_095657_2c1bd9eb/safe/run_g10_native.sh"
```

起動ログは端末に出力し、学習ログ・比較・SHAとモデルは権限700の restricted/native_* に格納する。事前検証は --check。制限コンテキストでは起動前に終了する。

## 参照

- [G10正式指示](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G10_REAL_LOCAL_GEOFM_AGENT_RUNBOOK_20270102.md)
- [包括実験許可](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/G10_DIRECTOR_RESEARCH_EXPERIMENT_BLANKET_AUTHORIZATION_20270102.md)
- [C11/C12既存検証](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-04_G6D_C11_C12_EVIDENCE_REUSE_REVIEW_20270101.md)
- [歴史資料の既存来歴](https://github.com/wyan60/LIT/blob/main/LIT_Phase5_Local_GeoFM/P5-03_G1_T1T2_REAL_SOURCE_AND_GEO_AUDIT_20270101.md)
