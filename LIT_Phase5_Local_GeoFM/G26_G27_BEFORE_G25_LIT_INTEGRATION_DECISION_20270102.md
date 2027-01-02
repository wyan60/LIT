# Phase5研究順序更新：G26→G27を先行、G25はLIT全体の地域展開へ
2027-01-02 / 計画更新 / 実行未開始

## 基本方針
Local GeoFMはLITを構成する独立学習モジュールであり、単独の地域展開事業ではない。Phase5 G24までの基盤をLITの既存Data/Knowledge/Computation/Viewerに接続し、研究版を凍結する作業が先。G25の他地域データ整備・実証はLIT全体の次期展開ミッションとして後ろへ移す。番号G25は歴史的な計画番号として維持するが、現状態はDEFERRED_TO_LIT_WIDE_CROSS_REGION_MISSION。G24の実験・科学判断・検収は変更しない。

## G26：独立Local GeoFMとKnowledge Coreの事後接続
- G23の局所5窓352中心・3区分はPROVISIONALのまま使用。区分IDは窓ごとに独立し、地理的意味ラベルを自動的に付けない。
- 地理位置と観測時点、S2/Physical13/建物/農地筆、source lineage、クラス/latent生成版から、既存Knowledge Core/Regional Ontology・LIT-LI/AE/ESの知識・表現との対応候補を構築する。
- Knowledge Core、既存AE/Global GeoFM分類・意味分類は、学習入力・教師・埋め込み生成・クラスタ数選択に決して使用しない。Posthocにのみ参照し、観測共有と独立外部証拠、地理・時間支持の違い、推論/原典を明確に表示。
- 既存Knowledge Graph / Knowledge Agentの研究コンセプトに沿い、知識と根拠の接続をread-onlyの新規アダプタ／テーブル／説明グラフとして試作。根拠不足・時間不一致・意味の競合を顕示するが、未検証の景観の意味的同一性を認定しない。
- 現行Phase1〜4の既存DB・Runtime・Viewer、G5凍結版、正式モデルには書き込まない。

## G27：Phase5研究版のLIT統合・技術凍結
- モジュール境界を明示：LIT-AE (Landscape Intelligence)、LIT-ES (Ecosystem Services)、LIT-LI (Local Intelligence) と Local GeoFM独立表現エンジン。Knowledge Graph/Knowledge Agent、Data/Knowledge/Computation Coreを介して研究成果を表示・対照する。
- Data→入力許可/時点/空間支持→Transformer 64Dモデル/学習→保存済みlatent→G23無教師局所区分→G26事後Knowledge Core対応→説明・研究Viewer、の系譜を固定し、元資料・SHA・検収・科学状態・保護範囲を辿れるようにする。
- GUIの正式統合は既存凍結プログラムを変更せず、read-only研究Viewer/設計書または安全な別版プロトタイプから検証。既存の正式ワークベンチやAE/ES/LIを上書きしない。実機ブラウザ検収は未実施なら記録し別ゲートへ。
- 収録成果：独立GeoFMの理論・利用条件、設計仕様、モデル/データ互換表、限定的実行例、説明グラフ、画像内包HTML/PDF/Markdown、原図、数表、ソース、再現ランナー、研究版パッケージ、SHA台帳、Mac/Drive/GitHub/Master Catalogの所在・回読記録。
- 局所352中心の区分は全域景観図ではない。独立参照不足のため景観分類精度NOT_TESTED、モデル正式採用HOLD。文字情報学習、128D、10m全域推論、他地域実証はG27完了を阻害しないが未完了項目として残す。
- G26→G27はAgentに非破壊の範囲で連続委任可能。既往の計算・監査を重複させず、実際のRun ID/試験・保存と科学判断のゲートを区別する。

## G25：LIT全体の次期ミッション
- 他地域の最小データセットから始めるMethod Generalization（その地域で新規学習する方法の一般性）とModel Transfer（既存学習済みモデルをそのまま適用）を別設計にする。
- 詳細な地物・地域文字情報・独立参照の整備はLIT全体のData Core・Knowledge Core・Viewerと調整して進める。
- この地域展開をPhase5研究版の凍結要件にしない。地域データ取得や同等詳細度の整備を今すぐ要求しない。

## 実行ゲート
Master Catalog README/Management Policyを入口に既存資産を選択的に再利用。新規設計・実装は別版、入力・モデル・原本と既存凍結資産は非破壊。Agentは形式確認で止まらず、研究目的の実質変更、秘密/権利違反、強い科学的無効性、破壊的正本変更、正式採用/公開のときのみ研究責任者に判断を求める。正式報告/保存はGitHub、所有者限定Drive、Master Catalogへの登録と実体回読で完了。

状態：G26/G27 PLAN_READY・NOT_EXECUTED、G25 DEFERRED。