# LIT Phase3 RC7 — AE–ES 実測サンキー（2026-12-29）

Phase3 RC6の非破壊派生。研究責任者提示のMac GUI指示により、AE地図の「全域表示準備完了」を正常完了時に隠す（エラーは残す）、AE×ES地域プルダウンに全域を追加、案内メッセージを短縮、長文注意枠を削除、AE/ES別2コラムを1つの10mセル実測サンキーへ変更。AE大5・中10・細15切替／ES16 GH50固定。ES評価系列は折り畳み参照として維持。

既存ソース base/LIT-AE/data/grid_attributes.i32 と base/lit-es-viewer/data/class16_GH50_utm54_u16.bin、z03_utm54_u16.bin。双方 EPSG:32654、431×402、10m、原点 (354260,3919300)。AE/ES有効マスク167245セルの不一致0、Z03有効セルでID不一致0。既存32小地域のAE各階層とES16のクラス別既存集計と完全一致。全域+32地域×3階層で2,901件の非ゼロ交差組合せ。Z03-3有効セル0で架空の流れを描かない。

**解釈**：サンキーは共通10mセルの空間的共起。景観区分の意味的同一性、因果影響、原単位係数・評価式の正式リンクを意味しない。分類・ES評価・SQLite・旧原本は不変更。変更4ファイルはAE HTML/表示JSとbridge HTML/JS、JSON・CSV・receipt等4ファイルを追加。

**RC7 Private ZIP** [Drive](https://drive.google.com/file/d/1cSOh-Lxv04bMLcYPwbA6nLJkq-1QYLqw/view) 12,693,377 bytes、349エントリCRC PASS、SHA256 f8a56182c6767d91339acbaea7077d80a7340eeb81ae00fb5c79f8342ab9372b。Drive SHA一致。

起動スクリプト [Mac .command](https://drive.google.com/file/d/11GlAgM1yANBuxEMj9Qw0Bppj2D3Fzf9X/view)、図版入り[PDF](https://drive.google.com/file/d/1BN7NdaYIXKAcSnMFA67Adfw9A0-lJ_f9/view)、[HTML](https://drive.google.com/file/d/1UH7ZtOLxpFn7iG_U3WPtkjCN2yz7jaIZ/view)、[MD](https://drive.google.com/file/d/154ERLGe5lprZRF8WdjC29-phpccYzfdm/view)、[PNG](https://drive.google.com/file/d/1jkK6vZ5uhOvXQoVFUiO5JVg3Uak91ZsP/view)及び検収JSONを同一フォルダに保存。

Node構文、ZIP CRC、32地域のAE/ES周辺集計確認PASS。Chromium localhost GUI実行は ERR_BLOCKED_BY_ADMINISTRATOR、Mac実機GUI HOLD。正式SQLiteのG1詳細レシート、科学的関係認定、G3正式凍結もHOLD。