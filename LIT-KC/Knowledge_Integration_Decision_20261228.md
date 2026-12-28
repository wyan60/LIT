# LIT Knowledge Core 接続アーキテクチャ 採用判断
2026-12-28 | DESIGN APPROVED / IMPLEMENTATION NOT STARTED

## 研究責任者の採用判断
- **Knowledge CoreはL2の単一論理共通基盤**とし、LIT-ES Viewer M01〜M06のすべてが同じ知識・来歴・根拠を読取参照できる構成を採用する。
- **既存M01〜M06、特にM04の42関係候補と3解釈事例をそのまま維持**する。既存のES計算・景観・原単位・地図の変更は本決定に含めない。
- 各モジュールには必要時に開ける共通の「根拠・解釈」導線を設ける。通常の閲覧・評価画面を不必要に複雑化しない。
- 知識自身の概念・関係・証拠・Run・科学判断をたどる**Knowledge Explorerを独立ワークスペース**として構築する。M07を増設する必要はない。
- **原単位管理は独立U01〜U06ワークスペース**を維持し、Knowledge Explorerと重複する原単位編集・承認UIを作らない。
- M06はKnowledge Coreの根拠付き検索・応答の入口とする。AI対話エンジンと永続Knowledge Coreは区別する。

## 実装の順番（自動的に本番導入を意味しない）
1. 既存Source/ID/Knowledge/Formula/ProvenanceをREUSEし、バージョン付き**読取専用参照Adapter / snapshot**から開始。原本DBを直接改変しない。
2. M02の原単位根拠表示とM06のQ&Aを最初の接続対象にする。実在根拠のみ引用し、科学的未承認/NULL/HOLDは維持。
3. 既存U01〜U03読取専用試作を再利用。Knowledge Explorerは共通参照の上に独立構築。
4. M01・M03・M04・M05へ段階的に参照導線を広げる。M04は研究証拠の参照追加のみとし、探索分析ロジックの改変を強制しない。
5. 自動検査、図版入り報告、実体SHA、GitHub/Drive保存、Master Catalog系譜登録。技術作業はAgentに連続委任し小承認を求めない。

## 境界・未承認
- Phase2の85景観指標とPhase3の36評価系列の76組は**コンテキスト候補**。正式Cross-DB計算依存0件を維持し、類似名称だけでブリッジを認定しない。
- 旧A05のValue/Rule/Run 108欄に未立証のIDを捏造しない。
- NDVI ~ PC2 + PC5 + PC10はNDVI中間研究モデルであり、EN01炭素密度の正式計算式ではない。
- 新しい科学的原単位採用、正式Viewer/DBのマージ・リリース、権限変更は研究責任者の別判断とする。
- 本ファイルは**設計方針の採用記録**。Knowledge Core接続の実装・実機検収・正式運用は未完了。

関連：Issue #62（原単位管理設計）、#64（Phase3最小統合版）、C4埋込地図GUI検収、既存DM02 Knowledge/Dialogue設計原則。
