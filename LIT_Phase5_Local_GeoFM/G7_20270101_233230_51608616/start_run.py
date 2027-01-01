"""Record frozen configuration and execute independent G7 local intake steps."""
import csv
from datetime import datetime
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from prepare import BLUEPRINT, H27, PLATEAU, FUDE, RIGHTS, digest, write_csv, write_json

root = Path(sys.argv[1]).resolve()
code_commit = sys.argv[2]
here = root / "safe"
home = Path.home()
conda = home / "miniforge3/envs"
p5 = conda / "lit_p5_mps/bin/python"
geo = conda / "lit/bin/python"
backup = home / "LIT_Environment_Backup"
raster = backup / "ENV-07c2_20261217_201812_4gFHjO/rasters"
vectors = backup / "ENV-07d2_20261217_210910_CVNCUo/geoparquet"
g4 = home / "LIT_P5_04_G4_REUSE_AUDIT/SOURCE_BYTE_QA.csv"
with g4.open() as f:
    rows = {Path(row["file"]).name: row for row in csv.DictReader(f)}
expected_files = [name+suffix+".tif" for name in BLUEPRINT for suffix in ("","__mask_weights")]
expected_files.extend(name+".geoparquet" for name in (H27, PLATEAU, FUDE))
assert all(rows[f]["status"] == "BYTE_SHA_PASS" and rows[f]["expected_sha256"] == rows[f]["actual_sha256"] for f in expected_files)
sources = {f: dict(source_id=rows[f]["asset"], existing_g4_sha256=rows[f]["expected_sha256"],
                   bytes=int(rows[f]["expected_bytes"])) for f in expected_files}
started = datetime.now().astimezone().isoformat(timespec="seconds")
stages = [
    ("G7-1", [str(p5), str(here/"prepare.py"), "natural", str(root), str(raster)]),
    ("G7-2", [str(geo), str(here/"prepare.py"), "composite", str(root), str(vectors)]),
]
config = dict(run_id=root.name, start_jst=started, runner="local Codex Mac subprocess", pid=os.getpid(),
              os=platform.platform(), code_git_commit=code_commit,
              runbook_blob="1a65e335d4c365b27d0a32bba6afb8ea4f0bc263",
              g4_record="LIT_P5_04_G4_REUSE_AUDIT/SOURCE_BYTE_QA.csv",
              g4_record_sha256=digest(g4.read_bytes()), sources=sources,
              folds=["Q0","Q1","Q2","Q3"], purge_cells=32,
              seed=42, batch=16, device="CPU for source intake",
              learning_plan="64D synthetic fixture only; at most 60 steps/arm; real pilot disabled",
              training_admission=RIGHTS,
              output_path_choice="Sandbox denied creation of the prescribed home-level directory. Private 0700 isolated workspace instead.",
              dependencies={"natural":"lit_p5_mps","composite":"lit (Shapely/pyproj present)"},
              command_templates={
                  "G7-1":"lit_p5_mps/bin/python prepare.py natural RUN_DIR REGISTERED_RASTER_DIR",
                  "G7-2":"lit/bin/python prepare.py composite RUN_DIR REGISTERED_VECTOR_DIR"},
              evidence_reused=["P5-04 G6-D C11/C12 evidence reuse", "C11 T4 / S2 / LST reports",
                               "C12 H27–PLATEAU 2026-12-12 correction","P5-03 contiguous CV","P5-01 director research-material admission; model admission separate"])
write_json(here / "RUN_CONFIG.json", config)
write_json(root / "restricted/COMMANDS.json", {stage: cmd for stage, cmd in stages})
results = []
for stage, cmd in stages:
    start = datetime.now().astimezone().isoformat(timespec="seconds")
    clock = time.perf_counter()
    with (root / "qa" / (stage+".log")).open("wb") as log:
        result = subprocess.run(cmd, stderr=subprocess.STDOUT, stdout=log, env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"})
    results.append(dict(stage=stage, start_jst=start, end_jst=datetime.now().astimezone().isoformat(timespec="seconds"),
                        seconds=round(time.perf_counter()-clock,4), exit_code=result.returncode))
    write_csv(here / "G7_RUNTIME_METRICS.csv", results)
