# ES-M02-A03 v0.1 生産性診断：公開方法・検証

## 1. 再利用と評価方法

既存A02の面積とポリゴンID、C11 H27土地利用10m参照を再利用。H27市町所属の一意判定を新規実行。167,245有効格子中167,114でH27参照あり、131欠測。H27既知の市町重複12格子は市町係数を付与せず。

![図1 同一格子からの用途別分母と並列評価。](PR_workflow.svg)

図1 同一格子からの用途別分母と並列評価。

## 2. 暫定係数ゲート

PR-01/02は県・市町別の既存候補。PR-03/05/06は藤沢のみ旧係数による条件付き診断、他市町は欠測。PR-04はK19の保留を維持し、AB施設面積に対する3仮説を別試算。GH-Cは保留。実測収益・付加価値と解釈せず、異なる年度・指標の金額を合算しない。

## 3. 検証と保留

9シナリオの6集計経路で面積・係数カバー面積・条件付き値が一致。入力SHA不変、GISラスタ回読一致。正式採用なし。非公開図版・数値・GISはLibraryへ保管。既存地価・景観区分を変更しない。価格原単位の新承認なし。

## 4. 原典

- [H27凡例](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C08_fujisawa_landuse/research/C08_H27_Display_Legend.md)
- [既存H27監査](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/ae/AE4d/AE4d0/README.md)
- [係数台帳](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv)
- [K19監査](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-K19_BASELINE_AUDIT_CLOSEOUT_20261221.md)
- [A02既存manifest](https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A02_eval_base_v0.1/RUN_MANIFEST.json)
