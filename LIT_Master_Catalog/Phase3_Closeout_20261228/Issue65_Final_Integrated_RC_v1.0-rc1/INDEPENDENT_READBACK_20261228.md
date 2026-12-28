# RC1 independent readback — I65-RC1-READBACK-20261228-R03
2026-12-28 19:49 JST. 本実行でDriveから親v0.3および新RC1の実バイトを取得。親SHA af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b、新RC1 SHA d516c74c0465dd5b0b6a8838c7c0ba86cc47ecbad906df8cf1878059977cc796、12,596,199 bytes。両ZIP CRC PASS。親304件全件SHA一致、変更0、削除0、追加11、総315。先行報告の「追加9」は証拠本体9件であり、差分manifestと再実行ログを含む実追加総数は11件。旧RC1は上書きしない。
新RC1実データに対し契約試験19/19 PASS（元試験の入力パス・期待SHA・出力場所・再取得SHA確認だけを変更）、欠測301維持。ES既存9 suiteを抽出実体から再実行9/9 PASS。ブラウザ3 URL再試行はERR_BLOCKED_BY_ADMINISTRATOR。正式Mac SQLite原本未アクセス、G1詳細receipt HOLD、G2 AE×ES Mac操作HOLD、G4-A既往Mac表示PASS継承、G4-B非阻害研究HOLD、G3未承認HOLD。GUI実装変更なし。Run2は新機能実装ではない。既存同梱試験コードは旧実行環境の固定パスを含む点を記録。
独立証拠6件を既存Drive RC1フォルダへ追加保存し実体回読6/6 byte equal:
- [独立照合receipt](https://drive.google.com/file/d/1GguoMXMV2Rk86Wxl_BxyHCAxBjzlhrfg/view)
- [追加11ファイルSHA](https://drive.google.com/file/d/10krzNaZLomgzay8l8T2mgUBPjb2Od3Zy/view)
- [全315ファイルSHA](https://drive.google.com/file/d/129S-7Tgd7AR9G3s5QcqVq0F5fn9GU6Fx/view)
- [19契約再実行結果](https://drive.google.com/file/d/1J5OWswZLoUJN05nPnRiqbaf5bL3AOJ5O/view)
- [ブラウザ試行](https://drive.google.com/file/d/14WIQZosApMetOObZn7qYv_a9kd6pk3To/view)
- [再実行コード](https://drive.google.com/file/d/1ct5QHQx4fBfT64phhWtYuev6Q1jaGMMY/view)
[現物RC1 ZIP](https://drive.google.com/file/d/1X0NTZ4OwOnwcIrYpg4yj2SAzFEV4lJjV/view) は既に生成保存されていたため重複版生成せず。技術報告PDFは2ページ・HTMLは埋込図版1点、現物取得済。正式凍結前のMac検収対象をRC1に統一する。