# 統合原単位SQLite生成・実行受入記録（2026-12-21）

## 実行結果（Mac利用者の実行ログより）

- Source repository: `wyan60/LIT`
- Branch: `main` (user fast-forward pull to `e81eebe`)
- Builder: `LIT_Phase3_ES/evidence_catalog/tools/build_integrated_registry.py`
- Output: local-only `LIT_Phase3_ES/evidence_catalog/local_build/lit_es_coefficient_catalog.sqlite`
- Status: **PASS**
- Indicators: **12**
- Baseline coefficient values: **45**
- K18u research candidate rows: **249**
- Combined numeric rows: **294**
- Note: the database is generated locally, is deliberately gitignored, and does not modify the LIT-ES v1.0-rc1 reference DB.

## Input SHA-256 (user's command output)

| Input | SHA-256 |
|---|---|
| INDICATOR_CATALOG.csv | `3196e337c26ba41164025cadb1b062bf9009f9b6e63b2ac48d811feb47b8e29b` |
| COEFFICIENT_VALUE_REGISTER_BASELINE.csv | `e830b5b8f327fd62bf990e4ed9bf1c19b1c759323de40be869b94cd5ddc95462` |
| COEFFICIENT_REGISTRY_K18U_RESEARCH_CANDIDATES.csv | `61de4c235785bb07e15a6c675b46674950480bb847aab7187449370053d425a5` |
| SOURCE_REGISTER_BASELINE.csv | `0ae6e23e7a2bf75230692f0611507fa2fd7479a991ec16f4c06e6f3b4927ee2a` |

## Verification scope and limitations

This validates **generation and internal integrity/count assertions** for the integrated **catalog** SQLite from four published CSV inputs. It is not independent verification of the **scientific accuracy** of the 45 baseline values or 249 candidates. Nor does it prove that the SQLite lineage, calculation rules, source observations, source artifacts, or individual ES-K deliverables have been exhaustively copied or independently rerun.

The builder's original error was caused by an overly narrow sector enum; the actual K18u sectors are `nonresidential`, `residential_household`, and `residential_multiunit`. The correction was committed in `116e2f6` and the user then obtained PASS.

## Next acceptance gates

1. Reconcile each of the 12 indicator IDs to the original release DB's coefficient definitions and application rules, not only CSV rows.
2. Match all 45 baseline value IDs to reference DB values, status, units, applicability, rule IDs, and source lineage.
3. Separately audit 249 K18u research candidates, preserving non-approved and suppressed statuses.
4. Check that every cited input, formula, script version, and verification report is physically located in the Mac master or clearly marked **unverified**. Do not equate filename-pattern scans with complete evidence coverage.
5. Re-run representative evaluations and confirm outputs against the frozen v1.0-rc1 baseline. Changes to the reference DB require a separately approved migration.

**Conclusion:** integrated numeric catalog **BUILD PASS**. Full scientific/reproducibility acceptance **PENDING**.
