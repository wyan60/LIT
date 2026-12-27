# G1-c — Shadow mode導入前の独立来歴索引検証（2026-12-27）
**隔離環境22/22 PASS／Phase2正本の直接照合・正式運用・科学的承認HOLD**

G1-bでPhase2 Knowledge Core SQLite正本が未アクセスとなったため、既存DBへの接続・改変を伴わない小規模shadow modeの導入前検証を実施した。

## 入力と検証
- T4の既存PR-01実行レシートとT7の独立Formula Registryを参照。元T7 SHA256 `b26045cec791be46f431d5842e443b1086fde1f68122cd8ae37921cc926bd4e8` は前後一致。
- T4実証に使った森林面積45,600m²と2024年県平均の登録係数0.1059322033898305円/m²/年、および既存計算結果4,830.5084745762708円/年の整合性を確認。**新しい実評価Runは実行していない。**
- 別ファイルのSQLiteに来歴索引1件を作成。入力SHA・候補Formula・Value ID参照・T4 Run・結果・科学的判断を分離保持。既存Phase2/3 Knowledge Core、A03/A05、GIS、Viewerに一切書込みなし。
- **22/22 PASS**：レシートSHA・元DB SHAとSQLite/FK・Value Bridge・適用HOLD・結果一致・重複Run拒否・偽の科学承認/実行者認証/`ROW_VERIFIED`昇格拒否・元T7 SHA不変。
- Shadow索引の技術試験PASSを**本番shadow mode稼働開始**と読み替えない。実行者は`NOT_ATTESTED`、科学的判定は`HOLD`、Phase2正本直接照合も`HOLD`。
- G2-04 `NDVI=f(PC2,PC5,PC10)` はNDVI中間モデルであり、EN-02炭素フローに無検証で転用しない。

## 成果とゲート
公開可能な報告は本MDおよび図版入りHTML。完全な非公開SQLite・再現コード・22件のログ・manifest・PDFはGoogle Drive別保存。
**G1-cの隔離試験で停止。** Phase2正本のアクセスが可能となりSHA/スキーマ照合に合格し、信頼・承認方針を別途検収するまでは正式Knowledge Coreへ導入しない。