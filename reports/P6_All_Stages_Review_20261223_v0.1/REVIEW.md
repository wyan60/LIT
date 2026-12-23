# LIT Phase3-6 全13工程レビュー v0.1
2026-12-23｜工程と検収状態の棚卸し｜**実装・動作・科学採用を分離**

## 1. 総括
GitHub Master Catalog README・MANAGEMENT_POLICY・工程正本STAGE_REGISTER.csv・ロードマップv1.0・R00〜R04技術報告を選択照合した。13工程（R00〜R11の12工程＋R02N）。R00/R01は研究責任者の工程移行承認、R02・R02Nの独立Viewer主要画面表示、R03のA05地図選択→評価表示まで到達。R04はGEE原典・6CSV・85指標の回収設計済だが、LIT-AEローカルViewerへの実装はまだ未開始。R05〜R10未着手、R11将来HOLD。

## 2. 工程別現状
| 工程 | 状態 | 証拠と未了 |
|---|---|---|
| R00 | 研究責任者の承認で次へ移行 | Mac Release630ファイル・629ハッシュPASS、Private A02/A05回収。Mac JSON全文の別途回読は未了 |
| R01 | 技術検収後に次へ移行 | ES16 10m元格子・GH50/GH75・Z03・表示PNGを固定。科学的閾値は未承認 |
| R02 | MapLibre実画面PASS、最終回帰保留 | ローカルMapLibre6.22・地図/Inspector/Z03確認。ズーム・パン・fit等の操作回帰はR10候補 |
| R02N | 共通入口とAE/ES独立接続PASS、履歴回帰保留 | AE8765/派生8774、ES8766/派生8771、入口8767。旧工程台帳「AE branding pending」は後続成功記録と不一致 |
| R03 | 技術主要機能を受け入れ、GH75ブラウザ切替は保留 | A05 27変種・12基準・Z03/GHポリゴン・状態。GH75原値はA05と一致、実UI GH75切替の証拠は別 |
| R04 | 原典・仕様回収PASS、実装未着手 | GEE Explorer βv13 Z03/5-10-15/85指標/6CSV、独立Print HTMLを確認。正式Releaseを変更せず移植予定 |
| R05 | 未着手 | 原単位・Method・Mission・来歴のread-only接続 |
| R06 | 未着手 | ScenarioOverrideと計算Run、正式DB非変更 |
| R07 | 未着手 | 地域/同質景観/任意領域空間プロフィール |
| R08 | 未着手 | ES評価レポートと出力統合。R04のLIT-AEレポートとは重複させない。PDFは独立HOLD |
| R09 | 未着手 | Knowledge Graph・AI対話、根拠付き、未承認値は自動昇格不可 |
| R10 | 未着手 | 統合ブラウザ回帰・数値・運用・Run・保存復元・R02N履歴検証 |
| R11 | HOLD | 他地域/外部公開/別ホスト・許諾等 |

## 3. 成果の保全
- LIT-AE UI v0.3 実働版47ファイル：MacとPrivate LibraryのZIP SHA `cd2d9441a3e7e1fcf9c59dea0215a67e74e57eed3c5d8c0a3dbeb8c923647bbe`、二拠点SHA一致PASS。
- LIT-ES UI v0.1 実働版37ファイル：MacとPrivate LibraryのZIP SHA `5c475f9744526236136050c8d73d4a79a08415d07cace7ee9b6297c954a095be`、二拠点SHA一致PASS。
- これは動作確認済みソース状態の保全であり、正式科学承認またはあらゆるブラウザ機能の完了ではない。
- 旧Phase2 v1.0 Local Research Editionは別正本として維持。GH50/GH75正式採否、係数・地価代理、PDF、一般公開はHOLD。

## 4. 工程設計上の整合性と修正案
1. **R02N台帳更新**：台帳に残る`HISTORY_AND_AE_BRANDING_PENDING`は最新証拠と齟齬。正しくは`AE_ES_ROUTE_AND_BRANDING_VISUAL_PASS__HISTORY_REGRESSION_PENDING`とし、正式Releaseの左上表示は変えず、派生版のみLIT-AE。
2. **R02**：実MapLibre画面PASSだがクリック操作/ズーム/パン/fitを全件PASSとしない。基本実用M1を条件付き成立とする。
3. **R03**：GH75保存原値の照合PASSとGH75ブラウザ切替未実施を別記。12指標全状態・81組合せのUI試験と元数値照合をR10で要求。
4. **R04/R08の分担**：R04はLIT-AE Z03地域の旧GEE報告/CSVの機能回復、R08はLIT-ESの評価報告・両Viewerからの出力統合とPDF別ゲート。既存ソースと原価値を再利用し、二重実装しない。
5. **R10依存**：工程台帳のR10 depends_onに**R02N**と**R04**が明記されておらず、総合受入で欠落を招く。依存関係の修正版を別版で提案（本レビューでは既存の工程IDと台帳を黙って書き換えない）。
6. **データ解釈**：AE15/ES16は別system、Z03有効31と全区分32の違い、GH50/GH75診断、係数未承認を保持。
7. **保管**：MacとLibraryの二拠点保存済みだが第三拠点Drive・別ホスト復旧は別の長期運用受入であり現在のPASSへ混ぜない。

## 5. 以降の推奨順序
- 次の実装は**R04のLIT-AE Z03レポート・CSV**。Phase2正式Releaseからの派生作業版にのみ変更し、GEE v13の出力契約を保持。
- R04検収後に**R05 原単位・適用条件・来歴のread-only接続**と**R07 空間プロフィール**を優先。この2つは科学的レビューの価値が高く、再計算や承認を必要としない範囲から始められる。
- R06 ScenarioOverride、R08出力、R09知識/AIへ進み、最後にR10総合受入。R11は別判断。
- 各工程はAgent実行→成果回収/検証→研究責任者判断・検収→次工程の明示承認で止める。

## 6. 判定
**ロードマップ変更を即実行せず、上記の台帳状態・依存修正案を検討材料として保存。** R04までの最新状態レビューを完了。新規実装はこの報告では実施しない。
