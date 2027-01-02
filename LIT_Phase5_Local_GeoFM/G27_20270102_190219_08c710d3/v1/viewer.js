(function () {
  "use strict";
  const labels = {
    SHARED_INPUT_CONTEXT: "共有入力・来歴",
    POSTHOC_INTERPRETATION_CANDIDATE: "事後解釈候補",
    TEMPORAL_MISMATCH: "時点不一致",
    EVIDENCE_INSUFFICIENT: "証拠不足"
  };
  function selection(doc, windowId, kind) {
    const window = doc.windows.find(w => w.id === windowId);
    if (!window) throw new Error("Unknown window");
    const classes = doc.clusters.filter(c => c.window === windowId);
    const keys = new Set(classes.map(c => c.id));
    const relations = doc.relations.filter(e =>
      (e.local_cluster_id === null || keys.has(e.local_cluster_id)) &&
      (!kind || e.relation_kind === kind));
    return {window, classes, relations};
  }
  function boot(doc, integration) {
    const $ = id => document.getElementById(id);
    function node(tag, value) {
      const n = document.createElement(tag);
      if (value !== undefined) n.textContent = value;
      return n;
    }
    function option(parent, value, title) {
      const n = node("option", title); n.value = value; parent.append(n);
    }
    function sourceLink(title, url) {
      const n = node("a", title);
      if (!url.startsWith("https://github.com/wyan60/LIT/")) throw new Error("Untrusted provenance URL");
      n.href = url;
      return n;
    }
    const wp = $("window-pick"), ep = $("relation-pick");
    doc.windows.forEach(w => option(wp, w.id, w.id.replaceAll("_", " ")));
    option(ep, "", "すべて");
    Object.entries(labels).forEach(([key, value]) => option(ep, key, value));
    const srcs = new Map(doc.sources.map(s => [s.id, s]));
    function render() {
      const s = selection(doc, wp.value || doc.windows[0].id, ep.value || "");
      const tile = $("tile-view");
      tile.replaceChildren();
      tile.style.gridTemplateColumns = "repeat(" + (s.window.schematic.length / 2) + ", 1fr)";
      s.window.schematic.forEach(([r,c,id,fraction]) => {
        const n = node("span", id + " · " + Math.round(100 * fraction) + "%");
        n.className = "g" + id;
        n.title = "模式区画 " + (r+1) + " / " + (c+1);
        tile.append(n);
      });
      const metrics = $("quick-metrics"); metrics.replaceChildren();
      [
        ["中心", s.window.n_centers],
        ["同一区分隣接辺", (s.window.same_edge_fraction*100).toFixed(1)+"%"],
        ["ブロック除外ARI", s.window.omitted_ari_min.toFixed(3)+"〜"+s.window.omitted_ari_max.toFixed(3)]
      ].forEach(([title,value]) => {
        const stat=node("span");
        stat.append(node("b", value), node("small", title));
        metrics.append(stat);
      });
      const table = $("class-table"); table.replaceChildren();
      s.classes.forEach(c => {
        const row = node("tr");
        [c.local_id,c.n_centers,c.h27_supported,c.fude_supported].forEach(v => row.append(node("td", v)));
        table.append(row);
      });
      $("relation-count").textContent = s.relations.length + "件。選択窓の来歴と、全体に関する文書根拠を表示。";
      const graph = $("relation-graph"); graph.replaceChildren();
      s.relations.forEach(e => {
        const source=srcs.get(e.source_asset_id);
        const label=node("p", (e.local_cluster_id || "全体文脈")+" → "+labels[e.relation_kind]);
        label.className="edge-kind";
        const li=node("li");
        li.append(label, sourceLink(source.record, source.uri), node("p",e.relation_basis),
          node("small",e.validation_state+" · "+e.evidence_independence+" · "+e.time_support+" · "+e.location_support_type),
          node("p",e.limitations),node("small","主張ID "+(e.knowledge_assertion_id ?? "未確認")));
        graph.append(li);
      });
    }
    integration.lineage.forEach(x => {
      const li=node("li");li.append(node("b", x.step),node("p",x.detail),sourceLink("根拠",x.url),
        node("p", "SHA "+(x.sha256||x.blob)));
      $("trace").append(li);
    });
    integration.modules.forEach(x => {
      const a=sourceLink(x.label,x.url);a.title=x.purpose;$("module-links").append(a);
    });
    wp.addEventListener("change",render);
    ep.addEventListener("change",render);
    render();
  }
  if (typeof module !== "undefined") module.exports={selection,boot};
  if (typeof document !== "undefined") {
    const data=JSON.parse(document.getElementById("research-data").textContent);
    boot(data.adapter,data.integration);
  }
})();
