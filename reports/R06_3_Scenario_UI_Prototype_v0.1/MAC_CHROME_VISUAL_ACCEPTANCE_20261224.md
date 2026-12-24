# R06-3 Mac Chrome画面確認受領（2026-12-24）

## 証拠
研究責任者が Mac Chrome `127.0.0.1:8790/lit-es-viewer/#evaluate` のスクリーンショットを提示して「ok」と回答。これは**研究責任者が操作した画面の提示・了承**であり、このAIがMacを直接操作したものではない。

## スクリーンショットから確認可能な事実
- `R06-3 シナリオ操作試作［TEST］`がA05評価・原単位根拠パネルの下側に表示される。
- 架空世帯数 `1000`、基準係数 `2.38`、変更係数 `2.60`、表示結果 **2380 / 2600 / 差220 t-CO₂/year** を視認。
- パネルは「地図セル未選択」と明示し、固定の架空データを用いることを表示。A05の実評価・実原単位・GISと接続しないこと、R06-2 Python Runner未接続・正式Run未生成を注意書きで開示。
- R05読取専用表示のA05実使用value_id未確認、科学的承認未確立を維持。

## 判定と未確認
**MAC_CHROME_VISUAL_AND_DEFAULT_SYNTHETIC_CALC_PASS**（画像と研究責任者回答に基づく限定技術受入）。
画像だけでは係数を`2.80`へ変更した場合の再計算、負数拒否、リセット、セル/GH50/GH75切替回帰を検証できない。それらは**MAC_INTERACTIVE_REGRESSION_HOLD**として残す。
R06-2 Python Runner、実A05評価値、係数DB、GIS、Run保存への接続は未実装。科学的採用・公開許諾には一切影響しない。

元Viewer・原GIS/DB・A05結果は変更しない。R06-4の自動着手を承認した記録ではない。

状態：`R06-3_MAC_VISUAL_PASS__INTERACTIVE_REGRESSION_HOLD__REAL_RUNNER_INTEGRATION_HOLD__DIRECTOR_GATE`。
