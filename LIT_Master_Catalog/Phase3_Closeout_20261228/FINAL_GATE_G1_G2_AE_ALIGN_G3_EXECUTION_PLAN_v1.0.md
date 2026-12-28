# LIT Phase3 — G1・G2・AE位置ずれ修正・G3 一括検収計画 v1.0
2026-12-28｜研究責任者による工程委任｜**計画・Agent実行契約**｜最小統合RC未凍結

## 0. 方針と範囲
**最優先・一括工程**：G1 Mac正式SQLite接続→G2 AE–ES統合GUI横断検収→G4 AE画面の位置ずれの原因切分け・非破壊修正・検収→G3最小統合技術版の凍結判断。
G1とG4の探索・実装は可能な範囲で並行し、最後のMacでのユーザー実機確認は一回の検収パケットへ集約する。G3をG1/G2/G4より先に承認扱いにしない。
元のC9/Phase3最小統合RC、rc7、正式AE Viewer、正式DB、ES評価結果、GEE原本を上書きしない。すべて別版派生のrc2として成果ZIP/HTML/PDF/MD・コード・差分・SHA・試験ログを管理。
研究開発の実装／出力の技術的受入と、原単位・景観分類・科学的妥当性・独立Runの研究者承認を区別する。NULL/HOLDを保持。

## 1. 最初に照合する正本と再利用
- Master Catalog [README](../README.md)、[MANAGEMENT_POLICY](../MANAGEMENT_POLICY.md)（初回のみ）。必要ASSET、LOCATION、OPEN_ISSUES、RUN/REFERENCE等を選択取得。
- 最小統合親RC：`LIT-P3-MINIMUM-AEES-RC-001`、[Private ZIP](https://drive.google.com/file/d/1Iv5_eZDbRapwHKKilfK8k7upUbGtGp5q/view)、親のSHA/manifest、C9 read-only adapter と既存Mac起動 `viewer/START_LIT_VIEWER.sh`。
- AE既存R04検収済Viewer・2017景観分類/ROI/5-10-15階層とZ03 32地区、ES既存GH50地図・Z03登録表。AE32地域ファイルSHAとZ03 ID/面積/セル一致既往検査はREUSE。
- G2-04 S03の経緯度矩形ROI（167210セル）とS06のUTM矩形/基準AE（167245セル）の**35セル差**は要検討の既存検証コンテキストであり、画面の位置ずれ原因とまだ認定しない。ROIの境界、投影、グリッド原点、表示変換を別々に調べる。
- 既存C4地図iframe修正・C7以降のMacでHTTP起動が必要だった事実を再利用。file://起動を使わない。

## 2. 自律実行の工程と検収基準
### G1 — Mac正式原本の物理読取・ES Knowledge/原単位の接続
1. 利用可能な接続先から元DB実体を探索。Mac上にしかない場合、既存C9の原本SHA検査を使い、必要なMacテストだけ**一括実機検収**にまとめる。原本の移動・アップロードを安易に求めない。
2. Phase3 `~/LIT/LIT_Phase3_ES/knowledge/lit_coefficient_registry_v02.sqlite` SHA256 `a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85` とPhase2 `~/LIT/LIT_Phase2_v1.0/release/02_knowledge/sites/fujisawa/lit_fujisawa_knowledge.sqlite` SHA256 `6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd` をread-only/immutable、事前事後SHA、quick_check/FK、WAL/SHM無しで確認。
3. C9 local receiptを回収し、指標→定義→候補Value→Rule→applicability→lineage→observation→artifact/sourceについて**実在IDだけ**を両Explorerで点検。値候補≠当時の実計算採用値。Phase2/3意味的リンク、旧A05の行別Run IDは未証明を保つ。
4. 原本未アクセス/異版SHAならfail-closedで公開C8台帳画面を維持し、理由をACCESS_HOLD/REVISION_HOLDとして記録。合成PASSを実原本PASSと偽らない。
**G1 PASS基準**：実機レシート・原本2種の照合状態・少数のValue/Rule/Observation/Sourceの実レコードの存在確認・非変更SHA。Phase2任意参照の欠落は別HOLDを明記する。

### G2 — Mac統合ViewerとAE–ES画面の機能検収
1. 親RCのGH50地図とM01〜M06動作、原単位管理、動的Knowledge Graph、Z03境界ON/OFF、全域↔Z03のContext引継ぎを既往検収結果と差分照合。
2. 新AE×ES画面：全域ではZ03を自動選定しない、Z03-7打戻の選択引継ぎ、AE大5/中10/細15の既存面積・構成比、ES16と既存27評価系列、NULL・NOT_APPROVEDの保全、Z03-3空区分で捏造しない。
3. バグがある場合だけ派生別版の対象ファイルを修正。修正箇所のテストと地図/ES結果/既存分類への非回帰試験を実施。
**G2 PASS基準**：ルートHTTP起動・地図・各Viewer/Explorer・AE×ES選択連動の実機証拠。旧画面を別途一から総再試験しない。

### G4 — AE画面の微小な位置ずれ（追加優先必須工程）
1. **位置ずれの性質を先に確定**。AE表示画像、ROI外枠、Z03境界、ES GH50グリッドを同じ位置で重畳し、表示上の回転・せん断・平行移動・スケール・境界のクリップ差を測定。少なくとも四隅と複数の内部ランドマークのスクリーン↔地理座標を比較。
2. CRS/軸順、EPSG:32654対WGS84、ピクセル中心/角、10m格子原点、bboxの幅・高さ、CSS image scaling/object-fit、MapLibre画像オーバーレイbounds、地図子iframeのサイズ/変換を分離検査。S03とS06の35セル差について**別件の感度試験**を実施し、画像ずれと因果的同一視しない。
3. ROIが同じ対象でないなら画像ピクセルを無理に押し合わせない。視覚的微修正のみでよい場合、**画面描画・ジオリファレンス**の派生版修正に限定。実際の10m分類セル再計算、景観区分の科学的改訂、原画像移動はしない。
4. 画像/ベクター/境界の前後重ね合わせ図、残差（pixel/m）、四隅・中心の誤差表と出力SHAを保存。補正によってR04既往検収済みAE原本とES評価結果が変わらないことを証明。
**G4 PASS基準**：原因の記録、具体的な定量差、派生版の実機表示・ユーザーの目視一回、地理座標/原分類の非変更。差が未再現なら無修正と記録してよい。

### G3 — 最小統合版の技術凍結
1. G1/G2/G4各判定、残る科学HOLD、Viewer/AE/ES/DBの依存・版・起動/配布手順・SHAとZIP manifest・図版を付した最終技術報告をまとめる。
2. 公開可能なコード/報告をGitHub、Private RCは既定のGoogle Drive GeoAI Platformへ版を分けて保存。再取得・実バイトSHA/CRC・HTML/PDF画面検査、Master Catalog ASSET/LOCATION/AUDIT/OPEN_ISSUESの追記・回読。
3. 研究責任者には**G1–G4一括ゲート結果と「最小統合技術版を凍結するか」だけ**を提出。正式DB書込み、係数採用、科学的精度承認、外部公開は行わない。
**G3 PASS基準**：G1/G2/G4技術検収結果、保存検収、研究責任者の凍結承認。未通過ならRCのまま明確にHOLD。

## 3. Agent任務分担・一括引継ぎ
- Agent A（Data/KC）：G1原本探索、C9実原本read-only検査ツール/receipt、個別ID来歴の検証、fail-closed試験。
- Agent B（Viewer/QA）：G2のAE×ES/地図/Module/Explorerの回帰・操作試験、スクリーンキャプチャと不具合最小修正。
- Agent C（Geo/AE）：G4位置ずれ検証、ROI/CRS/格子・CSS/地図画像boundsの重畳分析、修正版派生のみ。
- Agent D（Integration/Archive）：A/B/Cの成果実体・SHA/Logを回収し、全機能/差分を統合し、PDF/HTML/MD/ZIP、Drive・GitHub保存、Catalogの更新・回読。G3に集約。
**原則**：Agent任務は独立実行の証拠ではない。実行を委ねられる環境で、Run ID・開始終了・成果物・検査・保存先を記録する。ツール権限のないMac実機・人間の科学判断のみHOLDとして残す。新しいチャットで全工程の重複走査をしない。

## 4. 人間への要求を最小化
- 通常のコード/テスト/保存について逐次「次へ」「はい」を求めない。
- Mac固有検収は**一回のチェックパケット**：標準 `bash viewer/START_LIT_VIEWER.sh` 起動＋C9接続レシート（公開してよい範囲の情報だけ）＋AE×ES/Z03とAE補正前後のスクリーンショット。必要時だけユーザーの短い最終目視確認。
- **唯一の正式判断**：研究責任者による技術版凍結可否。ただし科学的係数・分類改変など新しい判断が生じたら別ゲートで停止する。

## 5. 今回は対象外
AE Knowledge Coreの本格整備、AE15×ES16の実測交差マトリックス（必要ならG4補正の診断のみに利用）、統合トップ・GUI文言/FAQ、関数型原単位の推定、Nexus、Agentic研究、正式DB書込み、科学的正式採用。これらは次期計画のまま保持。

## 6. 現在状態（計画策定時）
G1 HOLD / G2 HOLD / G4 NEW_UNTESTED / G3 HOLD。現行親RCの既存ZIP/AE32・ES32照合のPASSを再利用。**この計画を登録してもAgentが自動起動したことにはならない**。独立Agent稼働はRun実体でのみ受入。
