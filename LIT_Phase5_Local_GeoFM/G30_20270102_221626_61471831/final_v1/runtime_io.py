"""Dependency-free file helpers for the frozen native inference stage."""
import hashlib
import json
from pathlib import Path

RUN=Path(__file__).resolve().parents[1]
WS=RUN.parent.parent
S=RUN/'safe'
P=RUN/'restricted'
G28=WS/'LIT_Phase5_G28_Runs/G28_20270102_203203_16f87ef6'

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()

def read(path):
    return json.loads(path.read_text())

def write(path,data):
    with path.open('x') as stream:
        json.dump(data,stream,indent=2,allow_nan=False)
        stream.write('\n')

def check(value,message):
    if not value:
        raise ValueError(message)
