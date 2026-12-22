# DM02-3 共通Methodと実装の対応設計 v0.1
2026-12-22｜設計台帳。未承認Method候補。

## 結論
既存Master CatalogのSCRIPT_REGISTER（208行）、RUN_REGISTER（175行）、WORKFLOW_REGISTER（37行）、COMPUTATIONAL_ASSET_REGISTER（76行）を選択検索した範囲では、今回のPhase1/P2代表工程のIDは見つからなかった（行数は履歴版を含む）。**MethodをImplementation・Script・Run・Workflowから分離**し、Phase1 GEEとPhase2 localの同種演算を1つの方法定義から参照する。

| Method/Workflow candidate | 役割 | 実装工程 | 状態 |
|---|---|---|---|
| `LIT-METHOD-LANDSCAPE-AUDIT` | classification asset consistency audit | P1-03e | HOLD |
| `LIT-METHOD-DIVERSITY` | class proportions and Shannon/Simpson/Pielou | P1-04d1;ENV-07e1 | CANDIDATE |
| `LIT-METHOD-ADJACENCY4` | single-count shared 10m edge adjacency | P1-04d2;ENV-07e2 | CANDIDATE |
| `LIT-METHOD-ARBITRARY-REGION` | valid polygon intersection and class metrics | ENV-07e6 | CANDIDATE |
| `LIT-WORKFLOW-VIEWER-PACKAGING` | build and package local MapLibre display | ENV-07f1 | WORKFLOW_ONLY |

Viewer生成は科学的Methodとして数えずWorkflow候補として保持。登録するMethodの暫定IDを正式承認IDと混同しない。

## データモデルの推奨関係
`Method -> implemented_by -> Implementation -> uses -> Script(version, git_sha/source_sha256)`; `Run -> executes -> Implementation`; `Run -> reads -> Dataset(version+hash)`; `Run -> parameterized_by -> Config(version+hash)`; `Run -> produces -> Output(hash)`; `Workflow -> ordered_runs`; `Knowledge Claim -> supported_by -> Evidence and Method`; `Coefficient Value -> applied_by -> Method (when relevant)`.

GEE code editor source and repo copy can diverge; provenance and verified date must be distinct. Phase2 wrapper scripts emit Python/JS at execution: script bundle members should be indexed separately once Mac archived content is verified.

## Contract rules
1. Diversity: common expression does not imply same output if region, cell-valid mask, level/class coding, NULL handling or floating point tolerance differ. Historical 07e1 comparison only on frozen Fujisawa Z00/Z03 basis.
2. Adjacency: 4-neighbor undirected edges count once; Z00 counts crossing Z03, Z03 only internal. 8-neighbor patch connected components is a different method and must not share the same ID.
3. P1 classification audit is distinguishable from classification/training/generation, and GEE Export task creation is not completion.
4. Arbitrary polygon computations must preserve center inclusion versus intersected-area weighting and feature/landscape units. A full standalone method contract is still required.
5. Viewer build is a Tool/Workflow and L3 artifact, not a geographic scientific calculation.

## Verification stage
Confirmed: 6 original examples and 7 candidate implementation links, past P2 07e1–07e4 96,624 rows / 1,792,075 attributes / 0 mismatches; P2 07f1 user browser acceptance recorded. Not verified: GEE live, Mac fresh rerun, complete code/environment fingerprints or external scientific validity. **No upstream recalculation and no modification of frozen Phase1–3 assets or existing 4 computation registers.**

## Trace
[Method candidates](METHOD_CANDIDATES_v0.1.csv) · [implementation links](METHOD_IMPLEMENTATION_LINKS_v0.1.csv) · [Figure](DM02_3_METHOD_IMPLEMENTATION.svg). Sources: [DM02-2 v0.3](REPRODUCIBILITY_EVIDENCE_REPORT_v0.3.md), [cross phase specification v0.7](../../specifications/LIT_Cross_Phase_Specification_v0.7.md).

## Next design gates
- Confirm P2 07e2 script file path and stored run evidence before formal registration.
- Inspect actual P2 operations source and relevant configs/manifests without re-running.
- Assign method/implementation stable IDs only after input/output contract and dedup with later catalog additions.
- Design common query interface for Tool Layer, Knowledge Core, Coefficient DB, Viewer; keep candidate-vs-approved state visible.
