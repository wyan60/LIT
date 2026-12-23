#!/usr/bin/env python3
"""R00 final Mac release read-only verification. No service start, no changes to release."""
import argparse, datetime, hashlib, json, pathlib, re, sys
from collections import Counter

P=pathlib.Path
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
    return h.hexdigest()

def under(root, rel):
    p=P(rel)
    if p.is_absolute() or ".." in p.parts: raise ValueError("unsafe manifest path")
    t=root.joinpath(p)
    if any(q.is_symlink() for q in [root,*[root.joinpath(*p.parts[:i]) for i in range(1,len(p.parts)+1)]]):
        raise ValueError("symlink in release path")
    return t

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--release",default=str(P.home()/"LIT/LIT_Phase2_v1.0/release"))
    ap.add_argument("--out",required=True,help="A new directory OUTSIDE the release; script refuses existing.")
    args=ap.parse_args()
    root=P(args.release).expanduser().absolute()
    out=P(args.out).expanduser().absolute()
    if not root.is_dir() or root.is_symlink(): raise RuntimeError("release directory absent/not safe")
    if out==root or root in out.parents or out in root.parents or out.exists():
        raise RuntimeError("output must be a NEW separate directory, not release or its parent")
    manifest=root/"release_manifest.json"
    sums=root/"SHA256SUMS.txt"
    expected="13dfd3f1b70cf00e687cf815f4af683ba65fe291347bb7aa61fcd8b6b1126bb6"
    if not manifest.is_file() or not sums.is_file(): raise RuntimeError("official manifest missing")
    mfsha=sha(manifest)
    failures=[]; found=[]; tested=0; expected_lines=0
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():continue
        expected_lines+=1
        x=re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?(.+)",line)
        if not x:
            failures.append({"type":"manifest_format","line":expected_lines});continue
        digest,name=x.groups()
        try:
            file=under(root,name)
            ok=file.is_file() and sha(file)==digest.lower()
            found.append(name)
            tested+=1
            if not ok: failures.append({"type":"hash_or_missing","path":name})
        except Exception as exc:
            failures.append({"type":"unsafe_path","path":name,"error":str(exc)})
    source_files=list(root.rglob("*"))
    physical=[p for p in source_files if p.is_file()]
    unexpected_links=[p.relative_to(root).as_posix() for p in source_files if p.is_symlink()]
    source={"viewer":[],"api":[],"reports":[],"metadata":[]}
    for p in physical:
        rel=p.relative_to(root).as_posix()
        low=rel.lower()
        if p.suffix in (".js",".mjs",".ts",".html") and ("viewer" in low or "frontend" in low or "src/" in low):
            source["viewer"].append(rel)
        if "api" in low and p.suffix in (".py",".js",".json",".md"):
            source["api"].append(rel)
        if any(w in low for w in ("report","print","csv","export")) and p.suffix in (".py",".js",".html",".md"):
            source["reports"].append(rel)
        if p.name in ("runtime_config.json","CURRENT_API_CONTRACT.md","release_manifest.json","package.json"):
            source["metadata"].append(rel)
    api_routes=[]
    report_function_matches=[]
    # Search source without executing it; enforce per-file size limit.
    patterns=[r"/api/v1/[A-Za-z0-9_/{}/.-]+",r"/health"]
    for p in physical:
        if p.suffix not in (".py",".js",".mjs",".html") or p.stat().st_size>1000000:continue
        rel=p.relative_to(root).as_posix()
        s=p.read_text(encoding="utf-8",errors="replace")
        if p.suffix==".py":
            api_routes.extend({"file":rel,"path":v} for v in sorted(set(sum((re.findall(pat,s) for pat in patterns),[]))))
        if re.search(r"buildReportWorkspace|LIT_Z03_Report_v04|レポートを作成|window\.print\(",s):
            report_function_matches.append(rel)
    report={
       "stage":"R00","time_jst":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(),
       "release_identity":{"manifest_sha256":mfsha,"official_expected_sha256":expected,
           "manifest_identity_pass":mfsha==expected,
           "expected_ledger_entries":expected_lines,"verified_entries":tested,
           "all_ledger_entries_pass":not failures,
           "release_file_count":len(physical),"official_expected_file_count":630,
           "file_count_pass":len(physical)==630,"unexpected_symlinks":unexpected_links,
           "failures":failures},
       "source_inventory":{k:sorted(v) for k,v in source.items()},
       "api_route_candidates":api_routes,
       "report_implementation_candidates":sorted(set(report_function_matches)),
       "scope":"READ_ONLY_EXISTING_RELEASE; not a browser run or scientific evaluation",
       "overall":"PASS" if mfsha==expected and len(physical)==630 and expected_lines==629 and not failures and not unexpected_links else "REVIEW"
    }
    out.mkdir(parents=True)
    dst=out/"R00_MAC_RELEASE_READONLY.json"
    dst.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (out/"R00_MAC_RELEASE_READONLY.sha256").write_text(sha(dst)+"  R00_MAC_RELEASE_READONLY.json\n")
    print("R00 verdict:",report["overall"])
    print("manifest identity:",report["release_identity"]["manifest_identity_pass"])
    print("files:",len(physical),"hash ledger:",tested,"failures:",len(failures))
    print("viewer sources:",len(source["viewer"]),"api candidates:",len(source["api"]))
    print("report-function candidates:",len(report_function_matches))
    print("Evidence:",dst)
    return 0 if report["overall"]=="PASS" else 2

if __name__=="__main__":
    try:sys.exit(main())
    except Exception as exc: print("R00 preflight error:",str(exc),file=sys.stderr);sys.exit(2)
