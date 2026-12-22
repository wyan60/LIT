# DM02-5 Pilot B — Knowledge Core読み取り専用アダプタ v0.1
2026-12-22。前Pilot Aの地図選択Contextを既存SQLite Knowledge Coreの辞書と接続する最小試作。

## 既存実装の根拠
Phase2の`ENV-07c1`生成コードには`class_dictionary`・`indicator_dictionary`・`class_indicator_candidate`・`source_document`があり、30分類・85指標・1,275未検証候補が保存される。 `ENV-07c5`の`PROFILE_MEAN_V01`は許可リストの指標とZ00/Z03範囲内のみ利用する。本試作はその計算用照会に直接入り込まず、辞書メタデータのみ参照する。

## 実装
- [knowledge_lookup.py](knowledge_lookup.py)：Pilot A `lit.dialogue.context.v0.1`からFine15/Small10/Major5・Z03を取得。SQLiteを`mode=ro`で開き`query_only=ON`。固定SQLとバインド値のみ。辞書3階層・指標定義（既定8件、最大20件）・未検証関連候補・原典レコード件数を返す。未登録分類・別サイト・無効選択は拒否。
- [test_knowledge_lookup.py](test_knowledge_lookup.py)：一時SQLite fixtureで成功・失敗・未検証候補保持・非書込みを検査。原データは不要。
- 未検証関係を`approved`に昇格させず、景観分類を実土地利用・施設農業と同一視しない。
- 観測値検索、景観機能推定、実AI接続、Claim永続化は本試作に含まない。

## 接続
Existing Viewer `cellAt` → Pilot A `contextFromCell` → 本Pilot B `lookup` → （将来）対話結果の根拠欄。GEEや既存Geo Data Coreの再計算はしない。

## 検証状態
Python標準ライブラリのみを利用。テストを別ファイルに保存した。既存のMac SQLite正本への実接続、Viewer本体組込、AI回答生成、ブラウザ表示は未実施。テスト実行結果は別途記録する。

## 次
両Pilotを小さなAPIで連携し、「このセルはなぜこの景観型か」の説明に必要な追加根拠の検索設計を行う。人間判断を受けず知識更新しない。
