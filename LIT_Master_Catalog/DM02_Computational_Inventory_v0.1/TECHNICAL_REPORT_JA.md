# DM02-2 計算資産コード所在棚卸し v0.1
2026-12-22｜GitHub実ファイル所在確認。GEE / Mac実行検証ではない。

## 目的
DM02-1の3層構造に対し、Phase1のGEE / Python実体コードとPhase2のShell工程を最小限の探索で台帳化する。既存コードは上書きせず、元のScript/Run/Workflow台帳との統合候補として扱う。

## 今回の検出
- Phase1：64件（6 scriptディレクトリ）。内訳：LIT-P1-01_Inventory/scripts 1件、LIT-P1-02_Data_Schema/scripts 10件、LIT-P1-03_Integration/scripts 11件、LIT-P1-04_Profile/scripts 11件、LIT-P1-05_Modules/scripts 18件、LIT-P1-06_Explorer/scripts 13件。
- Phase2：36件（note repositoryのLIT-P2/scripts、主に環境移行・再現・監査・Viewer構築のシェル）。
- 計 **100ファイル**。GitHub Contents APIが返すパス・blob SHAを記録。SHAはGit blob識別子であり実データの独立SHA-256一致やGEE実行結果を証明しない。
- この件数は**選択したGitHubディレクトリのファイル数**であり、GEE Code Editorの全Script、Phase2 Mac operationsの全コード、外部ライブラリ依存や全Runを網羅しない。

## 発見した処理グループ
| 対象 | 既存コード | 今後の検証 |
|---|---|---|
| P1-01/02 | Baseline、Z01・Z03地域準備、GEE Viewer、穴埋め・Export | 資産名と実際のGEE Script/Asset・入力を照合 |
| P1-03 | GIS統合、AE4修正、孤立セル、最終Asset Export | 分類処理の由来・分類版・実行記録 |
| P1-04 | 85指標、Composition、Diversity、Adjacency、Patch、Card | 対象テーブル・出力行数との対応 |
| P1-05/06 | Data Access、Map、Analysis、Validation、Knowledge、Explorer | 単体機能とViewerの境界・採用版 |
| P2 scripts | Grid、Raw64、Knowledge、Raster、Vector、Profile、任意領域、MapLibre、環境保存 | Release / operationsにおける実体・実行環境・受入と照合 |

## 演算台帳統合ルール
1. 発見した各ファイルを直ちに検証済みComputationへ昇格しない。まずScript候補・出典所在として管理。
2. 実行環境、入力バージョン、出力、ログ、パラメータを確認した時点でRun候補を結び、対応するWorkflowを作成。
3. 機能的な入出力契約と再現性試験を満たす場合にのみComputational Assetへ昇格。
4. 既存ES-M02演算台帳を上書きしない。重複コード版と派生コードは別IDまたは適切な版関係で管理。
5. REUSE/REGISTER/UPDATE/HOLDは管理動作であり科学的承認を意味しない。

## 制限
GEEライブScript実行、GEE Asset存在・権限、Mac ~/LIT/LIT_Phase2_v1.0 とそのoperations/実環境、Google Drive原本、各コードの行単位動作、実行ログ、依存ライブラリは本工程では未検証。Phase2のMac releaseは既存Formal Acceptanceが存在するが、今回ローカル実体に接続していない。再実行なし。

## 次段階
P1の主要処理（03e分類・04b/c/d地域統計）とP2主要処理（07b/C / 07e / 07f）について選択的にコードと報告・manifestを照合し、Script→Run→Workflow→Computationのギャップを評価。既存のPhase3 ES専門台帳はREUSEし、新規の全数登録は急がない。

## 既存入口
[Master Catalog](../README.md) · [Architecture Matrix v0.1](../DM02_Architecture_v0.1/ARCHITECTURE_ASSET_MATRIX.csv) · [Phase1 Asset Catalog](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/LIT_Landscape_Intelligence_Toolkit/LIT-P1_GEE_Beta/LIT-P1-07_Reports/data/LIT-P1-07_Asset_Catalog_v01.json) · [Phase2 scripts](https://github.com/wyan60/note/tree/main/LIT_Landscape_Intelligence_Toolkit/LIT-P2/scripts)

原本パスとGit blobは [CODE_LOCATOR_REGISTER.csv](CODE_LOCATOR_REGISTER.csv) に記録。
