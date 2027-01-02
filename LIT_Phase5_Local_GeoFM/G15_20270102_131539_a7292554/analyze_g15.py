"""G15 exploratory diagnostics on saved heldout arrays. No checkpoint loads."""
import csv
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
import scipy
from scipy.cluster.hierarchy import cut_tree, linkage
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import pdist, squareform
from scipy.stats import spearmanr


def read(path):
    return json.loads(path.read_text())


def csv_read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    fields = list(dict.fromkeys(k for item in rows for k in item))
    with path.open("x") as out:
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def put(path, value):
    with path.open("x") as out:
        json.dump(value, out, ensure_ascii=False, indent=2)
        out.write("\n")


def rank_corr(a, b):
    if len(a) >= 12 and np.ptp(a) and np.ptp(b):
        return float(spearmanr(a, b).statistic)
    return None


def quartiles(a):
    return {f"p{int(q * 100)}": float(np.quantile(a, q)) for q in (.1, .5, .9)} if len(a) else {}


def group_labels(z, k_values):
    return cut_tree(linkage(z, method="ward"), n_clusters=k_values).T


def ari(a, b):
    a = np.unique(a, return_inverse=True)[1]
    b = np.unique(b, return_inverse=True)[1]
    contingency = np.bincount(a * (b.max()+1) + b,
                              minlength=(a.max()+1)*(b.max()+1)).reshape(a.max()+1,b.max()+1)
    pair_count = lambda counts: (counts*(counts-1)).sum()/2
    obs = pair_count(contingency)
    rows = pair_count(contingency.sum(1))
    cols = pair_count(contingency.sum(0))
    expected = rows * cols / (len(a)*(len(a)-1)/2)
    upper = (rows + cols)/2
    return float((obs-expected)/(upper-expected)) if upper != expected else 1.0


def neighbors(dist):
    mat = dist.copy()
    np.fill_diagonal(mat, np.inf)
    return np.argsort(mat, axis=1, kind="stable")[:,:4]


def neighbor_jaccard(a, b):
    intersection = np.sum(np.any(a[:,:,None] == b[:,None,:], axis=2), axis=1)
    return float(np.mean(intersection/(8-intersection)))


def bins(dist):
    return [
        ("100", dist == 100), ("100_200", (dist > 100)&(dist <=200)),
        ("200_350", (dist > 200)&(dist <=350)), ("350_500",(dist >350)&(dist <=500)),
        ("over_500", dist > 500)
    ]


def sources(x, used):
    def objects(low, high):
        n = used[:,low:high].sum(1)
        shape = np.where(used[:,low:high,None], x[:,low:high,:7], 0).sum(1)/np.maximum(n,1)[:,None]
        return shape, n > 0
    return x[:,0,:13], {"H27":objects(5,8), "FUDE":objects(8,11)}


def conditional(out, tag, distance_bins, dist_latent, cosine, terrain, objs, a, b):
    for band, band_mask in distance_bins:
        if not band_mask.any():
            continue
        med = np.median(terrain[band_mask])
        contrasts = [("NONE", "DISTANCE_ONLY", "ALL", band_mask, None),
                     ("TERRAIN", "ALL", "LOW", band_mask & (terrain < med), terrain),
                     ("TERRAIN", "ALL", "HIGH", band_mask & (terrain > med), terrain)]
        for key, (shape, present) in objs.items():
            shape_distance = np.linalg.norm(shape[a]-shape[b], axis=1)
            for level, tm in (("TERRAIN_LOW", terrain < med), ("TERRAIN_HIGH", terrain > med)):
                flags = band_mask & tm
                contrasts += [(key,level,"BOTH_PRESENT",flags & present[a] & present[b],shape_distance),
                              (key,level,"DISCORDANT",flags & (present[a] != present[b]),None),
                              (key,level,"CONCORDANT",flags & (present[a] == present[b]),None)]
        for factor, control, state, mask, field in contrasts:
            count = int(mask.sum())
            if count < 12:
                out.append(dict(**tag, distance_band_m=band,factor=factor,control=control,stratum=state,
                                status="INSUFFICIENT_12"))
                continue
            vals = dist_latent[mask]
            cv = cosine[mask & np.isfinite(cosine)]
            out.append(dict(**tag,distance_band_m=band,factor=factor,control=control,stratum=state,
                            status="MEASURED",pair_n=count,**quartiles(vals),
                            cosine_distance_median=float(np.median(cv)) if len(cv) >= 12 else None,
                            within_stratum_field_rho=rank_corr(vals,field[mask]) if field is not None else None))


def stability(out, tag, z, pca, graph, a, b, links, index_sets, blocks, k_values, rules):
    base_labels = group_labels(z,k_values)
    trial_labels = [group_labels(z[ids],k_values) for ids in index_sets]
    block_labels = [group_labels(z[ids],k_values) for ids in blocks]
    p2, p3 = [group_labels(pca[:,:d], k_values) for d in (2,3)]
    for j, (k, labels) in enumerate(zip(k_values, base_labels)):
        count = np.bincount(labels, minlength=k)
        rand = np.array([ari(labels[ix], trial[j]) for ix,trial in zip(index_sets,trial_labels)])
        block = np.array([ari(labels[ix], trial[j]) for ix,trial in zip(blocks,block_labels)])
        components = sum(connected_components(graph[np.ix_(labels == lab,labels == lab)])[0]
                         for lab in range(k))
        disagreement = np.mean(labels[a[links]] != labels[b[links]])
        expected = 1 - (count*(count-1)).sum()/(len(z)*(len(z)-1))
        out.append(dict(**tag,k=k,status="MEASURED",group_size_min=int(count.min()),
                        group_size_max=int(count.max()),unassigned_fraction=0,
                        random_repeats=len(rand),random_ari_p10=float(np.quantile(rand,.1)),
                        random_ari_median=float(np.median(rand)),eligible_block_deletions=len(block),
                        block_ari_min=float(np.min(block)),block_ari_median=float(np.median(block)),
                        stable_under_both=bool(np.median(rand)>=rules[0] and np.min(block)>=rules[1]),
                        label_connected_components=int(components),
                        cross_group_100m_edge_fraction=float(disagreement),
                        fixed_count_random_cross_edge_fraction=float(expected),
                        observed_over_random_cross_edges=float(disagreement/expected),
                        pca2_vs_64d_ari=ari(labels,p2[j]),pca3_vs_64d_ari=ari(labels,p3[j])))


def main(root, g12, g13, g14):
    started = perf_counter()
    stamp = datetime.now().astimezone().isoformat()
    safe = root/"safe"
    protocol_path = safe/"G15_ANALYSIS_PROTOCOL.json"
    protocol = read(protocol_path)
    receipt = read(safe/"G15_PROTOCOL_RECEIPT.json")
    assert receipt["sha256"] == sha256(protocol_path.read_bytes()).hexdigest()
    assert read(g14/"safe/G14_RUN_MANIFEST.json")["state"] == "INDEPENDENT_REFERENCE_UNAVAILABLE"
    g13_safe = g13/"safe"
    keys = ("fold","arm","context")
    rank = {tuple(row[k] for k in keys):row for row in csv_read(g13_safe/"G13_LATENT_RANK_CROSS_FOLD.csv")}
    baseline = {tuple(row[k] for k in keys):row for row in csv_read(g13_safe/"G13_SCIENCE_SUMMARY.csv")}
    ablation = csv_read(g13_safe/"G13_SOURCE_ABLATION_METRICS.csv")
    g13_manifest = read(g13_safe/"G13_RUN_MANIFEST.json")
    validated = {(item["fold"],item["arm"]):item for item in g13_manifest["analysis"]["checkpoint_provenance"]}
    pair_rows, spatial_rows, groups, cross, dimensions = [], [], [], [], []
    cluster = protocol["clusters"]
    k_values = [2, 3, 4]  # Fixed in the protocol's Ward method description.
    contexts, arms = protocol["scope"]["contexts"], protocol["scope"]["arms"]
    minimum = protocol["scope"]["no_context_collapse_floor_total_variance"]
    for fold_id, (fold,n) in enumerate(protocol["scope"]["folds"].items()):
        original = g12/"restricted"/fold
        with np.load(original/"prepared.npz",allow_pickle=False) as token:
            heldout = token["phase"]
            xy = token["xy"][heldout]
            x, use = token["x"][heldout],token["use"][heldout]
        assert xy.shape == (n,2) and len(set(map(tuple,xy))) == n and (xy%10==0).all()
        a,b = np.triu_indices(n,k=1)
        distance = pdist(xy*10)
        bins_geo = bins(distance)
        links = distance == 100
        graph = squareform(links)
        degree = graph.sum(1)
        terrain, objects = sources(x,use)
        terrain_dist = pdist(terrain)
        rng = np.random.default_rng(cluster["random_seed"]+fold_id)
        index_sets = [np.sort(rng.choice(n,size=int(n*cluster["point_fraction"]),replace=False))
                      for _ in range(cluster["point_repeats"])]
        block_id = np.unique((xy-xy.min(0))//30,axis=0,return_inverse=True)[1]
        blocks = [np.flatnonzero(block_id!=code) for code in np.unique(block_id)]
        blocks = [block for block in blocks if len(block)>=max(k_values)+1]
        distances, nearest, structures = {},{},{}
        for arm in arms:
            assert (fold,arm) in validated
            with np.load(original/"native_v1"/(arm+"_restricted_predictions.npz"),allow_pickle=False) as saved:
                assert np.array_equal(saved["xy"],xy)
                for context in contexts:
                    key = (fold,arm,context)
                    tag = dict(zip(keys,key))
                    latent = saved[context+"_latent"].astype("float64")
                    assert latent.shape==(n,64) and np.isfinite(latent).all()
                    centered = latent-latent.mean(0)
                    row = rank[key]
                    dimension = dict(**tag,n=n,g13_effective_rank=row["effective_rank"],
                                     g13_pc1_variance=row["pc1_variance"],g13_pc3_cumulative=row["pc3_cumulative"],
                                     g13_pc10_cumulative=row["pc10_cumulative"])
                    collapse = np.square(centered).sum() < minimum
                    if collapse:
                        dimensions.append(dict(**dimension,status="COLLAPSED"))
                        pair_rows.append(dict(**tag,status="COLLAPSED"))
                        spatial_rows.append(dict(**tag,n=n,edge_n=int(links.sum()),status="COLLAPSED"))
                        groups.extend(dict(**tag,k=k,status="NOT_RUN_COLLAPSED") for k in k_values)
                        continue
                    d = pdist(centered)
                    d /= np.sqrt(np.mean(d**2))
                    zcos = pdist(centered,metric="cosine")
                    nn = neighbors(squareform(d))
                    distances[arm,context], nearest[arm,context] = d, nn
                    conditional(pair_rows,tag,bins_geo,d,zcos,terrain_dist,objects,a,b)
                    _,_,vectors = np.linalg.svd(centered,full_matrices=False)
                    pca = centered@vectors[:3].T
                    dg = [pdist(pca[:,:dim]) for dim in (2,3)]
                    dimensions.append(dict(**dimension,status="MEASURED",
                        pca2_distance_rank_rho=rank_corr(d,dg[0]),pca3_distance_rank_rho=rank_corr(d,dg[1]),
                        pca2_knn4_jaccard=neighbor_jaccard(nn,neighbors(squareform(dg[0]))),
                        pca3_knn4_jaccard=neighbor_jaccard(nn,neighbors(squareform(dg[1])))))
                    numerator = np.bincount(np.r_[a[links],b[links]],weights=np.tile(d[links],2),minlength=n)
                    hit = float(graph[np.arange(n)[:,None],nn].mean())
                    structures[arm,context] = hit
                    local = degree>=2
                    vals = quartiles(numerator[local]/degree[local])
                    spatial_rows.append(dict(**tag,status="MEASURED",n=n,edge_n=int(links.sum()),
                        physical_components=int(connected_components(graph)[0]),isolated_nodes=int((degree==0).sum()),
                        nodes_degree2_or_more=int(local.sum()),**vals,
                        latent_knn4_geographic_hit=hit,uniform_geo_hit=float(degree.mean()/(n-1)),
                        exact100m_median=float(np.median(d[links])),over500m_median=float(np.median(d[distance>500]))))
                    stability(groups,tag,centered,pca,graph,a,b,links,index_sets,blocks,k_values,(.75,.5))
        for arm in arms[1:]:
            for context in contexts:
                tag = dict(fold=fold,arm=arm,context=context,reference=arms[0])
                if (arm,context) not in distances:
                    cross.append(dict(**tag,status="COLLAPSED"))
                    continue
                d,d_ref = distances[arm,context],distances[arms[0],context]
                row = baseline[fold,arm,context]
                cross.append(dict(**tag,status="MEASURED",
                    rho_all=rank_corr(d,d_ref),**{f"rho_{key}":rank_corr(d[msk],d_ref[msk]) for key,msk in bins_geo},
                    knn4_jaccard=neighbor_jaccard(nearest[arm,context],nearest[arms[0],context]),
                    delta_geo_hit=structures[arm,context]-structures[arms[0],context],
                    archive_k8_raw_gain=row["gain_vs_k8_raw"],archive_k8_scaled_gain=row["gain_vs_k8_scaled"]))
        print(fold, "9 saved arrays available; conditional and stability checks complete",flush=True)
    assert len(spatial_rows)==27 and len(dimensions)==27 and len(cross)==18 and len(groups)==81
    assert all(0 <= r["latent_knn4_geographic_hit"] <= 1 for r in spatial_rows if r["status"]=="MEASURED")
    assert sum(r["status"]=="NOT_RUN_COLLAPSED" for r in groups)==27
    write_csv(safe/"G15_LATENT_PAIR_CONDITIONAL.csv",pair_rows)
    write_csv(safe/"G15_SPATIAL_HETEROGENEITY.csv",spatial_rows)
    write_csv(safe/"G15_CLUSTER_STABILITY.csv",groups)
    write_csv(safe/"G15_CROSS_ARM_COMPARISON.csv",cross)
    write_csv(safe/"G15_PCA_PRESERVATION.csv",dimensions)
    write_csv(safe/"G15_G13_ABLATION_REUSED.csv",ablation)
    put(safe/"G15_RUN_MANIFEST.json",dict(run_id=protocol["run_id"],protocol_sha256=receipt["sha256"],
        protocol_fixed_at=receipt["fixed_at"],start=stamp,end=datetime.now().astimezone().isoformat(),
        analysis_seconds=round(perf_counter()-started,6),numpy=np.__version__,scipy=scipy.__version__,
        g13_provenance_receipt=g13_manifest["run_id"],inherited_checkpoint_provenance=list(validated.values()),
        independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",fold_heldouts=protocol["scope"]["folds"],
        model_records=9,archived_model_updates=540,archived_latent_arrays=27,checkpoint_bytes_read=0,
        new_optimizer_updates=0,new_checkpoint_inferences=0,full_grid_inference="NOT_RUN_DESIGN_ONLY",
        outputs=dict(pair_strata=len(pair_rows),cluster_rows=len(groups),cross_arm_rows=len(cross),
                     spatial_rows=len(spatial_rows),dimension_rows=len(dimensions),reused_ablation_rows=len(ablation))))
    print("PASS: all 27 saved arrays and source-safe diagnostic tables completed",flush=True)


if __name__ == "__main__":
    os.umask(0o077)
    main(*(Path(a) for a in sys.argv[1:]))
