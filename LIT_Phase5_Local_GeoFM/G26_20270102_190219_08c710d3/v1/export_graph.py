"""Export a directed documentary graph from the validated read-only adapter."""
from pathlib import Path
import json
from adapter import validate

p=Path(__file__).resolve().parent
a=validate(json.loads((p/"G26_ADAPTER.json").read_text()))
nodes=[{"id":"SNAPSHOT","kind":"RESEARCH_SNAPSHOT","ref":a["source_run_id"]}]
nodes += [{"id":"cluster:"+r["id"],"kind":"LOCAL_COHORT","ref":r["id"]} for r in a["clusters"]]
nodes += [{"id":"source:"+r["id"],"kind":"DOCUMENT","ref":r["id"]} for r in a["sources"]]
edges=[{"from":("cluster:"+r["local_cluster_id"]) if r["local_cluster_id"] else "SNAPSHOT",
        "to":"source:"+r["source_asset_id"],"kind":r["relation_kind"],"relation_index":j}
       for j,r in enumerate(a["relations"])]
ids={v["id"] for v in nodes}
assert len(ids)==len(nodes)==24 and all(e["from"] in ids and e["to"] in ids for e in edges)
assert not any(e["from"].startswith("source:") for e in edges)
with (p/"G26_GRAPH.json").open("x") as f:json.dump({"nodes":nodes,"edges":edges,"version":"1.0"},f,indent=2);f.write("\n")
