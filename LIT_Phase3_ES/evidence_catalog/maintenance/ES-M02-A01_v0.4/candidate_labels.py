import json,csv,sys,collections
from pathlib import Path
s=Path(sys.argv[1]);l=Path(sys.argv[2]);o=Path(sys.argv[3]);rows=json.loads(s.read_text());labels=list(csv.DictReader(l.open()));valid={'route_stroke','non_route','ambiguous'}
assert len(rows)==len(labels)==36 and sorted(int(a['review_id']) for a in labels)==list(range(1,37))
assert all(a['visual_class'] in valid and a['reason'] for a in labels)
mapping={int(a['review_id']):a for a in labels};by=collections.defaultdict(collections.Counter);tot=collections.Counter()
for a in rows:
 b=mapping[a['review_id']]['visual_class'];by[a['color'],a['band']][b]+=1;tot[b]+=1
res={'reviewer':'AI visual review (not independently validated by human or road reference)','n':len(rows),'strata':[dict(color=k[0],band=k[1],n=sum(v.values()),**{x:v[x] for x in sorted(valid)}) for k,v in sorted(by.items())],'total':dict(tot),'note':'Descriptive stratified sample only; do not extrapolate, set length threshold, train model, or assign prices.'}
o.write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
