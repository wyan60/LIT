"""Verify existing receipts and actual bytes without running the model or statistics."""
import hashlib
import json
from datetime import datetime
from pathlib import Path
import numpy as np

report = Path(__file__).resolve().parent
root = report.parent
safe = root / "safe"
private = root / "restricted"
analysis = root / "qa/native_analysis"
native_path = private / "native_q3/NATIVE_INFERENCE_RESULT.json"
def read(path):
    return json.loads(path.read_text())
def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

plan = read(safe / "PRE_REGISTRATION.json")
receipt = read(safe / "PRE_REGISTRATION_RECEIPT.json")
lock = read(safe / "G18_2_EXECUTION_LOCK.json")
selection = read(safe / "G18_2_SELECTION_LOCK.json")
inputs = read(safe / "G18_2_INPUT_QA.json")
design = read(safe / "G18_2_DESIGN_QA.json")
native = read(native_path)
frozen = read(analysis / "FROZEN_NUMBERS.json")
q3 = root.parent.parent / "LIT_Phase5_G12_Runs" / plan["model"]["g12_run"] / "restricted/Q3"
checkpoint = q3 / "native_v1" / (native["arm"] + ".pt")
prepared = q3 / "prepared.npz"
claimed_csv = {"PRIMARY.csv", "TERRAIN_STRATA.csv", "CONTROLS.csv", "DIAGNOSTICS.csv", "DISTANCE_BINS.csv"}
assert set(frozen["num_csv_sha256"]) == claimed_csv
assert native["status"] == "MPS_GEO_PASS" and native["device"] == "mps" and native["fold"] == inputs["fold"] == "Q3"
assert native["arm"] == plan["model"]["arm"] == "TWO_GROUP_SIMULTANEOUS"
assert native["centers"] == design["selected_centers"] == 256
assert native["blocks"] == frozen["n_blocks"] == 4
assert native["inference_calls"] == 16 and native["optimizer_updates"] == 0
assert native["context"] == "TARGET_HIDDEN_GEO_CONTEXT" and not frozen["knowledge_core_read"]
assert datetime.fromisoformat(receipt["fixed_at"]) < datetime.fromisoformat(selection["frozen_at"]) < datetime.fromisoformat(lock["fixed_at"]) < datetime.fromisoformat(native["start"]) < datetime.fromisoformat(native["end"]) < datetime.fromisoformat(frozen["frozen_at"])
assert sha(safe/"PRE_REGISTRATION.json") == receipt["sha256"] == selection["protocol_sha256"] == design["protocol_sha256"]
assert sha(private/"TILE_SELECTION.json") == selection["selection_sha256"] == inputs["selection_sha256"] == native["selection_sha256"]
assert sha(private/"G18_2_PRIVATE_GEO_INPUT.npz") == inputs["input_sha256"] == native["input_sha256"]
assert sha(checkpoint) == inputs["checkpoint_sha256"] == design["checkpoint_sha256"] == native["checkpoint_sha256"]
assert sha(prepared) == design["q3_prepared_sha256"]
with np.load(prepared, allow_pickle=False) as v:
    norm = hashlib.sha256(b"".join(v[k].tobytes() for k in ("ymean","yscale","tmean","tscale"))).hexdigest()
assert norm == inputs["q3_normalizer_sha256"] == design["q3_normalizer_sha256"]
assert sha(private/"native_q3/GEO_PRIVATE_EMBEDDINGS.npz") == native["output_sha256"]
assert sha(native_path) == frozen["native_receipt_sha"]
for name, expected in lock["sha256"].items():
    assert sha(safe/name) == expected, name
for name, expected in plan["references"]["g12_archive_code_sha256"].items():
    assert sha(q3.parent.parent/"safe"/name) == expected, name
for name, expected in frozen["num_csv_sha256"].items():
    assert sha(analysis/name) == expected, name
manifest = {"run_id": design["run_id"],"release": "final_v1","verified_at": datetime.now().astimezone().isoformat(),
            "verification":"PASS_ACTUAL_BYTE_READBACK","preregistration":receipt,"native_inference":native,
            "frozen_analysis":frozen,"frozen_numbers_sha256":sha(analysis/"FROZEN_NUMBERS.json"),
            "q3_train_normalizer_sha256":norm,"execution_lock":lock,
            "prepared_q3_sha256":design["q3_prepared_sha256"],"input_shape":inputs["shape"],
            "science":"EXPLORATORY_DESCRIPTIVE","independent_boundary":"INDEPENDENT_REFERENCE_UNAVAILABLE",
            "landscape_accuracy":"NOT_TESTED","knowledge_core":"POSTHOC_INTERPRETATION_ONLY",
            "rerun_counts":{"training":0,"inference":0,"selection":0,"numerical_analysis":0},
            "archive_status":"SEE_REMOTE_READBACK_RECEIPT"}
with (report/"G18_2_FINAL_RUN_MANIFEST.json").open("x") as f:
    json.dump(manifest,f,indent=2,ensure_ascii=False)
    f.write("\n")
