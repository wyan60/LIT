# LIT Phase3 — 開発凍結判断と保存先

LIT Phase3 Development Freeze v1.0 (2026-12-29)

研究責任者は12/20〜12/29の開発を一旦終了する判断を明示。凍結実体はRC8完全Viewer ZIPを無改変で包んだ保存パッケージであり、**G3正式技術受入PASSではない**。G1詳細原本receiptとGUI未観測操作をHOLDとして保存。

**Private package:** [Drive](https://drive.google.com/file/d/1XROYSIyUfZpSvJgm8CGNqtn35Ga_XTHR/view) 24,227,258 bytes SHA256 `7c0febea34e2cabc2d18033bb44d297c6ffd6568a6cca97fddcaac6eba0c422d` / ZIP CRC PASS。内部の改変していないRC8 ZIP SHA256 `097d6fc89b967e4a4558ff5d2ec1deb65d841fbd1ba2a8f2071f40b59e36fabc`、350メンバー、CRC PASS。

**図版・報告:** [7ページPDF](https://drive.google.com/file/d/1aCVc66dTpCYnuubVbrAEfEK89GIQnGU-/view)、[画像内包HTML](https://drive.google.com/file/d/18nrhfKPpdoVFCbVfYqqtrt82DWA3k7ui/view)、[Markdown](https://drive.google.com/file/d/1sVwZRspBC_YbZsLmE8vKZZNU8cjqQVz/view)、[検収JSON](https://drive.google.com/file/d/1Qado9LTSq7GIXrlw7L3UY7Z64Ji3L3uY/view)、[SHA一覧](https://drive.google.com/file/d/1AWURKU0ToOfInSx5c89Y3gtkI7UvK_Qw/view)、[再現手順](https://drive.google.com/file/d/1hPtsG3u8EQGXaGgAOXHAuAxlNTp7TMQt/view)。図版6点。正式DB/分類/評価値の変更はゼロ。

**検証:** AE–ES10m共通有効セル167,245、mask ID差0、Z03周辺集計32/32一致、全域＋32地域×3階層で2,901非ゼロ空間共起行。MacユーザーGUIでRC8 Z03-15 major / Z03-8 major+fineサンキー表示PASS。意味的対応・正式係数リンク・科学採用はHOLD。C9同梱古いreceiptは`physical_sqlite=HOLD`; Macで過去に報告されたC9物理PASSと混同しない。中分類10、全域、AE→トップの実クリック独立未検証。G3は要残検収。

**ラベル:** UI全体 Spatial Intelligence Workbench、LIT-AE Landscape Intelligence Explorer、LIT-ES Ecosystem Services Explorer。内部資産名称は不変。Urban Nexus Explorerは次期構想のみ。

**Freeze scope:** Development closure / immutable research snapshot. No production DB overwrite, no public viewer release, no change in science approval. Next investigations deliberately separated from this frozen baseline.


## 2026-12-29 追加検収：研究責任者の最終描画確認

研究責任者から「freeze版、最終描画確認しました」とのMac実機確認を受領。既存Phase3 Development Freeze v1.0（内包RC8）の最終画面描画を **USER_GUI_RENDER_PASS** として記録する。先行C9公開証拠ZIPでは正式Phase2/Phase3 SQLiteのread-only/登録SHA/before-after SHA/quick_check/FKおよびPhase3 Registry内部45/45連結を独立確認して **G1_PHYSICAL_AND_REGISTRY_CHAIN_PASS**。今回の描画確認は個別Explorer内で実Value–Rule–Observation–Sourceをクリック検証した証拠や全GUI項目の個別検収と同一視しない。該当項目は証拠範囲の限定として保留する。

**凍結版の開発終了・最終描画ユーザー受入は確認済み**。元の凍結ZIP／RC8原本は改変せず、科学的採用・原本書換え・外部リリースは含まない。記録：[Issue #65](https://github.com/wyan60/LIT/issues/65#issuecomment-8173768391)。


## 2026-12-29 最終追加検収：全Explorer操作の研究責任者受入

研究責任者より「個別Explorerの全操作検証、確認しました」との明示報告を受領。Freeze版（RC8内包）の**個別Explorer全操作をMac実機 USER_GUI_FULL_EXPLORER_PASS**として受入。先行の最終描画USER_PASS、Mac正式SQLite2本のSHA・物理整合とPhase3 Registry 45/45連結PASSと合わせて、Phase3 **開発技術凍結G3を研究責任者USER_ACCEPTED**とする。本受入は研究責任者の実機確認であり、クラウド上の独立GUI全操作試験の証拠を新たに生成したものではない。

元のFreeze v1.0 ZIPとRC8 ZIPは不変。ES係数・AE/ES意味的対応・旧A05実Runの科学的採否、S03/S06 ROI35セル原因の別研究、外部公開・本番置換は依然として対象外／HOLD。今後のMac中間資産整理は別工程。
