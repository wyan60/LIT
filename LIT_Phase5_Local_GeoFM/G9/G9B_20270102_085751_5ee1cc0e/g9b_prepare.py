"""Build G9-B governance and evaluation contracts. No model import or real-source I/O."""
import csv
from datetime import datetime
import hashlib
import json
import math
from pathlib import Path
import statistics
import sys
import time

ROOT=Path(sys.argv[1]).resolve()
MPS=Path(sys.argv[2]).resolve()
SAFE=ROOT/"safe"
QA=ROOT/"qa"
START=datetime.now().astimezone().isoformat(timespec="milliseconds")
CLOCK=time.monotonic()
GATE="GATE_D_HOLD"


def digest(b):
    return hashlib.sha256(b).hexdigest()


def js(path):
    return json.loads(path.read_text())


def write_json(name,data):
    (SAFE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")


def write_csv(name,rows):
    with (SAFE/name).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def check(ok):
    if not ok:
        raise ValueError("contract check failed")


pins=js(SAFE/"G9B_EVIDENCE_INDEX.json")
by_name={e["path"].split("/")[-1]:e for e in pins["documents"]}
for name in ("SOURCE_ADMISSION_MATRIX.csv","G8_EXPERIMENT_CONTRACT.json","G7_NATURAL_INPUT_CONTRACT.json",
             "G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json","G7_TEXT_SUPPORT_CONTRACT.json","G7_SYNTHETIC_COMPARISON.csv","g9_mps_transformer_smoke.py"):
    raw=(QA/name).read_bytes()
    sha=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
    check(sha==by_name[name]["blob"])

mps_bytes=(MPS/"G9_MPS_SMOKE_RESULT.json").read_bytes()
mps= json.loads(mps_bytes)
check(digest(mps_bytes)==(MPS/"G9_MPS_SMOKE_SHA256.txt").read_text().split()[0])
check(mps["status"]=="MPS_64D_SYNTHETIC_SMOKE_PASS" and mps["real_data_optimizer_updates"]==0)
check((mps["dim"],mps["layers"],mps["heads"],mps["synthetic_optimizer_updates"])==(64,2,4,3))
check(len(mps["losses"])==3 and all(math.isfinite(x) for x in mps["losses"]))
download=Path("/tmp/lit_g9_mps_smoke.py")
same=download.is_file() and download.read_bytes()==(QA/"g9_mps_transformer_smoke.py").read_bytes()
write_json("G9A_INHERITED_MPS_RECEIPT.json",dict(observed=mps,json_sha256=digest(mps_bytes),
    downloaded_script_matches_pinned_github=same,script_sha256=digest((QA/"g9_mps_transformer_smoke.py").read_bytes()),
    script_git_blob=by_name["g9_mps_transformer_smoke.py"]["blob"],
    catalog_audit="LIT-P5-G9-MPS-SMOKE-001",scope="User normal Mac Terminal, inherited evidence readback. G9-B did not execute MPS or test capacity."))

with (QA/"SOURCE_ADMISSION_MATRIX.csv").open() as f:
    source=list(csv.DictReader(f))
n=js(QA/"G7_NATURAL_INPUT_CONTRACT.json")
obj=js(QA/"G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json")
text_sources=js(QA/"G7_TEXT_SUPPORT_CONTRACT.json")
g8=js(QA/"G8_EXPERIMENT_CONTRACT.json")
check(len(source)==9 and all(x["SCIENTIFIC_ADMISSION_APPROVED"]=="HOLD" for x in source))
folds={f["fold"]:f["sha256"] for f in n["folds"]}
check(folds==g8["shared"]["folds"])
check(obj["overlap"]["pairs"]==13313 and text_sources["status"]=="ARCHITECTURE_ONLY")

# Four fields per source: science choice, partition effect, outstanding decision and evidence to accept.
DETAILS={
"N-01":("基礎23項目の13候補。DEM5A継続承認は既存基盤の維持に限定。ENV版のb1〜b13の対応と尺度を承認後に使う。",
         "地形の各派生量は元窓全体で分割。窓の来歴が未確定の項目は保留。",
         "現行13項目と実データでの役割を採用するか。年代不明を許容するか。",
         "ENV版のバンド順・元窓対応表、DEM版と観測時点の記録、保管派生物に適用される利用条件。原TIFFの第13バンド確認記録は再利用。"),
"N-02":("基礎23項目の観測10候補。L1C TOAとして採用可否を判断。上流利用条件があるが、派生物への対応・記載方法は未記録。",
         "元10m/20m観測と再標本化の依存元を同じ分割へ。共有する元観測を学習・評価に二重計上しない。",
         "2017 TOAと季節偏りを研究目的に許容するか。10/20m支持を区別した評価を採用するか。",
         "C11の保存版・由来とCopernicus/Cloud Score+条件の対応、帰属と加工表記、年差と欠損の扱い。"),
"N-03":("基礎23項目から除外した任意感度枠。採用する場合は夏冬相対2項目を別群として両方式に追加。",
         "100mセル全体で分割。10m錨が異なっても同じ100m観測を異なる分割に配らない。",
         "100m相対LSTを別の感度分析として追加するか。2016–17年の時間・観測日支持を承認するか。",
         "USGS元データと保存派生物の対応、用途・加工帰属・尺度・時点、感度分析の承認。"),
"O-01":("H27形状のみを初回候補とする提案。代替は同一比較条件でPLATEAU単独。高さ・階数・用途は別審査、未対応を実体同定に用いない。",
         "建物ポリゴンと参照文脈全体で分割。重複はQAの多対多候補として保存し、両製品のトークンを混在させない。",
         "H27形状かPLATEAU形状の片方を選ぶか。属性を許可する場合は項目と対象範囲を指定する。",
         "選択版の原資料許諾と加工物の対応。PLATEAUの場合は藤沢部分・LOD0と元測量年の扱い。13,313組は暫定照合。"),
"O-02":("形状のみの複合群候補。作付け・地目ラベルやMorphology24を特徴へ加えない。",
         "筆全体と文脈支持を一単位として割り当て。横断する筆は除外。",
         "2020調製・2021公表の形状を後年文脈として使うか。",
         "保管した2021版の取得元と利用規約・加工帰属の対応、後年情報の利用範囲。"),
"T-01":("TXT点記録の最小項目のみ候補。2006-06-30は付与日。観測年・再同定リスクの判断が先。",
         "点と付随する記録・同一調査/系列の支持を合わせる。境界越えや重複記録を同時に配らない。",
         "1,748件から使う列・除外値・時間上の意味を選び、閉域での処理を認めるか。",
         "原資料利用権、個人情報・匿名化、目的別対象列と処理環境の承認。"),
"T-02":("XLS 1,661件はTXTと87件差。無条件の統合・補完なし。初回は同時投入を保留。",
         "対応が根拠付きで判明した場合だけ同系列としてまとめる。未知の対応は片方を外す。",
         "XLSを別候補とするか、監査参照だけにするか。対応の根拠と保留件を指定する。",
         "用途別利用権、個人情報・重複を扱う規則、列・件数差と時点の確定記録。"),
"T-03":("49語・16系列。分母と空間支持が不明の間は台帳参照のみ。",
         "系列をまたぐ分割・頻度集計を禁止。支持が確定できない系列は学習・評価対象外。",
         "分母・系列・収録範囲を説明できるか。語彙が教師情報の代理にならないか。",
         "原資料権利、分母・系列・時空間支持の出典、学習に許す項目と用途。"),
"T-04":("2015年の2イベント・12主張。経路/地域の候補。Web公開時点と当時観測の関係は未確定。",
         "文書、同一イベント、経路・地域の全支持を拘束。境界を跨げば保留し、10m教師へ転写しない。",
         "当時観測・計画・後年解釈を区分した上で、どの主張をどの支持で使うか。",
         "原文権利の範囲、公開日・イベント時点の根拠、採用主張・経路/地域支持・文書束ねの承認。")
}
matrix=[]
for row in source:
    sid=row["source_id"]
    scientific, spatial, decision, acceptance=DETAILS[sid]
    matrix.append(dict(SOURCE_ID=sid,SOURCE_AND_PROVENANCE=row["source"]+" | "+row["PROVENANCE_CONFIRMED"]+" | "+row["support_and_epoch"],
        RIGHTS_FOR_LOCAL_TRAINING=row["RIGHTS_CONFIRMED_FOR_LOCAL_TRAINING"],RIGHTS_EVIDENCE_SCOPE=row["verified_scope_and_limits"],
        SCIENTIFIC_INPUT_FITNESS="HOLD | "+scientific,
        TEXT_ENCODER="HOLD｜候補・処理場所・固定版・漏洩範囲の選択が必要" if sid.startswith("T-") else "N/A",
        SPATIAL_HOLDOUT_SUPPORT=spatial,
        RESTRICTED_CHECKPOINT_DESTINATION="HOLD｜承認先未指定。候補は閉域Macのアクセス制限付きrun領域。",
        PUBLIC_RELEASE="HOLD｜公開範囲の別承認。出典・集計・合成仕様は本報告の範囲。",
        DIRECTOR_DECISION=decision,REQUIRED_EVIDENCE=acceptance,EVIDENCE_URLS=row["evidence_urls"]))
write_csv("G9B_SOURCE_DECISION_MATRIX.csv",matrix)
write_json("G9B_DIRECTOR_DECISION_FORM.json",dict(status=GATE,
    sources=[dict(id=x["SOURCE_ID"],required_evidence=x["REQUIRED_EVIDENCE"],decision_options=["APPROVE_DOCUMENTED_SCOPE","EXCLUDE_FROM_THIS_PLAN","HOLD"],
                  decision=None,edition_or_asset_sha=None,allowed_fields_and_roles=None,rights_record=None,scientific_decision_record=None) for x in matrix],
    cross_cutting=[
      dict(id="D-TIME",decision="複合時点の表現を承認するか。2015as-ofが必須なら後年入力を外して別計画とする。",record=None),
      dict(id="D-TEXT",decision="原文・閉域処理・許容エンコーダ・固定版・外部通信の可否・テキストを持つ有効fold数を承認。",record=None),
      dict(id="D-FOLD",decision="支持漏洩がない範囲、対象集団、評価指標・実用最小改善幅・停止規則を固定。",record=None),
      dict(id="D-STORE",decision="モデル・ログ・重みの閉域保存先、アクセス、保存期間、削除・再開手順を承認。",record=None),
      dict(id="D-RELEASE",decision="公開を検討する場合は原資料・派生データ・モデルの公開範囲をそれぞれ別承認。",record=None)
    ],precondition="Full paired trial stays on HOLD pending written rights + scientific approval for each active source and the shared prerequisites. Any scope revision is documented before trial."))

plan=dict(status=GATE,updates_performed=0,stage="design_only",
    arms=[
     {"id":"REF_T0","status":"REUSE_ARCHIVED_ONLY","definition":"既報Physical13-only。17モデル2720更新の先行結果を参照。基準条件の違いは注記し、今回の2方式との差分へ直接算入しない。"},
     {"id":"STAGED","status":"HOLD","definition":"自然→自然＋複合→自然＋複合＋文字。三等分の更新計画を事前固定する案。"},
     {"id":"SIMULTANEOUS","status":"HOLD","definition":"全承認群を初回から同時入力。段階方式と同じfold・seed・標本列・バッチ・固定形状・更新予算。"}],
    core_fields={"natural_features":23,"physical":13,"sentinel_2":10,"lst_optional_separate":2,
                 "building_variant":"one global chosen variant per paired pilot","parcel":"shape only","text":"support-aware approved subset only"},
    comparison=dict(folds=folds,purge_cells=32,seed_proposed=42,budget_proposed=60,
       effective_support_rule="Whole union of native footprint, smoothing/interpolation contributors, object context, text document/event group and model receptive field. Exclude ambiguous or cross-partition supports. Enlarge guard if needed and register derived split before optimizer.",
       parity="Hash source/split/normalizer/init/sample-order and target masks; identical paired evaluation eligibility; preallocate modality slots with equal sequence/batch lengths, mask inactive slots; same optimizer/warmup/budget; log true elapsed time, effective tokens and max memory separately. No wall-time parity claim.",
       no_go="No minimum sample/count threshold chosen by agent. If leakage, missing approvals, missing text in sufficient blocks or unsupported temporal scope appear, stop before training."),
    preserves="Never treat DEM file date, PLATEAU product year or assigned survey date as observation. Distinguish observation, edit, product and publication timestamps.",
    prohibited=["AlphaEarth","Global GeoFM","H27 land-use classes","KC/Regional Ontology","2020 population","AE-selected samples","S2 PC1–3","duplicate Morphology24 input"])
write_json("G9B_PAIRED_EXPERIMENT_PLAN.json",plan)

contract=dict(status=GATE,frame="G7 registered 10m anchor, with native per-token support",
    required_fields=["source_id","asset_sha256","approved_role","native_support_id","native_support_kind","native_resolution_m",
                      "support_coverage_state","receptive_support","observation_interval","preparation_date","product_date",
                      "publication_date","epoch_certainty","partition","document_or_entity_group_id","feature_validity_mask",
                      "missing_reason","rights_record_id","scientific_approval_id"],
    role_contract={"N-01/N-02":"input and self-supervised targets only within approved train; test target values masked",
                   "N-03":"optional support-level sensitivity only","O-01/O-02":"context, no land-use or farm labels",
                   "T-01–T-04":"closed support-scoped context only; no raw student IDs or 10m targets"},
    unknown_support="Exclude; boundary-crossing attached tokens removed as units. Unknown values use masks, not observed zeros.",
    shared_transform="Train-only fitted and frozen per fold; no normalization/selection/vocabulary fit/evaluation tuning on holdout or buffer. No absolute position signal or repeated interpolation proxy that reveals target.",
    technical_model_scope="This contract validates synthetic metadata. No real loaders/optimizer or publisher included.")
write_json("G9B_INPUT_CONTRACT.json",contract)

evaluation=dict(status=GATE,primary_target="Masked, source-approved natural observables. Score each native-support unit once or use explicit inverse multiplicity weights; report 10m and 20m by support. If admitted, LST evaluated separately at 100m.",
   protocols=[
    {"id":"V","label":"保留地域内の可視窓復元","available":"Only authorized local visible observations; withhold all target/support siblings and interpolation ancestors",
     "baseline":"Matched visible-neighbor mean by field and native support","metrics":"Paired per-field MSE/MAE in native units and train-scaled metrics, paired coverage and missingness."},
    {"id":"B","label":"空間盲検地域への転移","available":"No held-out natural target values, regional text carrying targets, or derived targets. Preregister allowlisted independent predictors used equally per arm.",
     "baseline":"Training-fold field mean. Optional train-only spatial interpolator registered separately on the same inputs.",
     "metrics":"Held-out block MSE/MAE and coverage per modality/scale. Use no holdout labels or stats for fitted steps."}],
   decisions=["Predeclare practically meaningful improvement, bands/weights, seed handling and minimum eligible supports.",
              "Report each fold and worst fold with paired effect sizes. Four geographic folds are not enough to claim broad significance from pixel-level tests.",
              "If robust uncertainty is justified, resample geography blocks rather than pixels; otherwise report descriptive variation.",
              "If neither wins over both relevant baselines, report negative result; do not infer a more meaningful embedding from loss alone."],
   history="G7 synthetic: both modes lost to no-learning in both regimes. Reuse only. No new evaluation metrics measured.")
write_json("G9B_EVALUATION_PROTOCOL.json",evaluation)


# All QA cases below use small synthetic metadata and signals; no model/device imports.
results=[]
def test(name,category,function,reject=False):
    tick=time.monotonic()
    try:
        function()
        ok=not reject
    except ValueError:
        ok=reject
    results.append(dict(test=name,category=category,origin="SIMULATED",expected="REJECT" if reject else "ACCEPT",
                        result="PASS" if ok else "FAIL",seconds=round(time.monotonic()-tick,7)))


def admission_gate(rows,checkpoint,text_encoder,holdout):
    check(rows and all(r.get("rights") and r.get("science") for r in rows))
    check(checkpoint and text_encoder and holdout)


def partition_support(support,train,heldout):
    check(support and train.isdisjoint(heldout))
    if support<=train:
        return "train"
    if support<=heldout:
        return "heldout"
    raise ValueError("support touches buffer or both folds")


def context_rules(*, kind, exact_cell=False, support_known=True):
    check(kind in {"POINT","AREA","REGION","ROUTE"} and support_known)
    check(not exact_cell or kind=="POINT")


def one_building_group(variants, provisional_used_as_identity=False):
    check(len(set(variants))==1 and not provisional_used_as_identity)


def group_partition(pairs):
    seen={}
    for identity,part in pairs:
        check(part in {"train","heldout"})
        check(seen.setdefault(identity,part)==part)
    return seen


def assert_paired(a,b):
    protected=("fold","seed","sources","mask","sample_order","budget","shape","optimizer","initial_weights","normalizer")
    check(all(k in a and k in b and a[k]==b[k] for k in protected))


def train_normalizer(items):
    selected=[v for partition,valid,v in items if partition=="train" and valid and math.isfinite(v)]
    check(len(selected)>=2 and statistics.pstdev(selected)>0)
    return statistics.mean(selected),statistics.pstdev(selected)


def matched_targets(y,baseline,staged,simultaneous):
    check(len(y)==len(baseline)==len(staged)==len(simultaneous) and len(y)>0)
    check(all(math.isfinite(v) for xs in (y,baseline,staged,simultaneous) for v in xs))
    return tuple(sum((p-t)**2 for p,t in zip(x,y))/len(y) for x in (baseline,staged,simultaneous))


def blinded_predictors(features):
    check(all(available and not derived_from_target and provenance_approved for available,derived_from_target,provenance_approved in features))


approved=[{"rights":True,"science":True}]
test("approval_positive_control","approval",lambda:admission_gate(approved,True,True,True))
test("missing_rights","approval",lambda:admission_gate([{"science":True}],True,True,True),True)
test("missing_science","approval",lambda:admission_gate([{"rights":True}],True,True,True),True)
test("missing_restricted_destination","approval",lambda:admission_gate(approved,False,True,True),True)
test("missing_text_encoder","approval",lambda:admission_gate(approved,True,False,True),True)
test("missing_fold_signoff","approval",lambda:admission_gate(approved,True,True,False),True)
test("current_manifest_blocks_training","approval",lambda:admission_gate(
    [{"rights":x["RIGHTS_FOR_LOCAL_TRAINING"]=="CONFIRMED","science":False} for x in matrix],False,False,False),True)
train=frozenset(range(0,64))
held=frozenset(range(96,160))
test("native_support_whole_train","spatial",lambda:check(partition_support({8,9},train,held)=="train"))
test("native_support_whole_holdout","spatial",lambda:check(partition_support({97,98},train,held)=="heldout"))
test("shared_coarse_observation_crosses","spatial",lambda:partition_support({9,98},train,held),True)
test("interpolation_ancestor_touches_purge","spatial",lambda:partition_support({63,64},train,held),True)
test("empty_support","spatial",lambda:partition_support(set(),train,held),True)
test("region_not_cell","text",lambda:context_rules(kind="REGION",exact_cell=True),True)
test("route_not_cell","text",lambda:context_rules(kind="ROUTE",exact_cell=True),True)
test("unknown_text_support","text",lambda:context_rules(kind="AREA",support_known=False),True)
test("known_route_context","text",lambda:context_rules(kind="ROUTE"))
test("shared_document_cannot_cross","text",lambda:group_partition([("event","train"),("event","heldout")]),True)
test("same_event_same_partition","text",lambda:group_partition([("event","train"),("event","train")]))
test("single_building_variant","objects",lambda:one_building_group(["H27","H27"]))
test("building_variants_cannot_mix","objects",lambda:one_building_group(["H27","PLATEAU"]),True)
test("provisional_pairs_not_ids","objects",lambda:one_building_group(["H27"],True),True)
good=dict(fold="Q0",seed=42,sources="X",mask="Y",sample_order="A",budget=60,shape=(8,12,64),optimizer="Z",initial_weights="W",normalizer="B")
test("pair_same_inputs","parity",lambda:assert_paired(good,good))
for field,value in (("fold","Q1"),("seed",99),("mask","other"),("sample_order","other"),("budget",61),("shape",(8,13,64))):
    test("pair_mismatch_"+field,"parity",lambda k=field,v=value:assert_paired(good,dict(good,**{k:v})),True)
test("train_only_statistics_no_holdout_or_buffer_leak","evaluation",lambda:check(
    train_normalizer([("train",True,2),("train",True,4),("heldout",True,999),("buffer",True,777),("train",False,50)])==(3,1)))
test("same_targets_metric","evaluation",lambda:check(matched_targets([1,2],[0,0],[1,2],[1,1])==(2.5,0.0,0.5)))
test("different_evaluation_counts","evaluation",lambda:matched_targets([1,2],[0],[1,2],[1,1]),True)
test("blind_proxy_rejected","evaluation",lambda:blinded_predictors([(True,True,True)]),True)
test("independent_blind_covariate_valid","evaluation",lambda:blinded_predictors([(True,False,True)]))
write_csv("G9B_CONTRACT_QA.csv",results)
check(all(r["result"]=="PASS" for r in results))
write_json("G9B_EXECUTION.json",dict(run_id=ROOT.name,start_jst=START,
       computation_end_jst=datetime.now().astimezone().isoformat(timespec="milliseconds"),
       total_seconds=round(time.monotonic()-CLOCK,5),python=sys.version.split()[0],runner_pid=__import__("os").getpid(),
       prepared_source_count=len(matrix),scientific_approvals=0,rights_confirmed=0,executed_contract_tests=len(results),
       expected_rejections=sum(r["expected"]=="REJECT" for r in results),all_pass=True,
       original_datasets_opened=0,new_model_runs=0,real_optimizer_steps=0,synthetic_optimizer_steps=0,
       command_template="python3 -B g9b_prepare.py RUN_DIR NORMAL_MAC_G9A_RECEIPT_DIR",
       outcomes={"G9-A":"MPS_64D_SYNTHETIC_SMOKE_PASS_INHERITED","G9-B":"DECISION_PACK_AND_CONTRACT_QA_PASS","future_real_training":GATE,
                 "checkpoint_destination":"HOLD","research_public_release":"HOLD"}))
print(f"{len(results)} QA PASS; {len(matrix)} sources; 0 new optimizer updates")
