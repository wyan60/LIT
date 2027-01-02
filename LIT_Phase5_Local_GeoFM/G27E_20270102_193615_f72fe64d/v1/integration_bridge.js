(function (root) {
  "use strict";
  const copy = value => value === undefined ? undefined : JSON.parse(JSON.stringify(value));
  function createBridge(data) {
    const trusted = data.access === "LOCAL_TRUSTED_PRIVATE";
    const on = {selection:new Set(), dataset:new Set()};
    const collection = (dataset,window) => data.collections.find(x =>
      x.descriptor.dataset_id===dataset && x.descriptor.window_id===window);
    function subscribe(kind,fn) {
      if(typeof fn!=="function") throw new TypeError("callback required");
      on[kind].add(fn);
      return () => on[kind].delete(fn);
    }
    const api = {
      listDatasets: () => data.collections.map(x=>copy(x.descriptor)),
      getWindowSummary: (d,w) => copy(collection(d,w)?.descriptor ?? null),
      getPCAVariance: (d,w,policy) => copy(collection(d,w)?.fits[policy] ?? null),
      getSpatialSummary(d,w) {
        const x=collection(d,w);
        if(!x) return null;
        return trusted ? x.rows.map(v=>copy({cell_id:v.cell_id,local_rc:v.local_rc,local_cluster_id:v.local_cluster_id})) : copy(x.macros);
      },
      getEvidenceLinks(w,c) {
        const ns=data.collections.find(x=>x.descriptor.window_id===w)?.descriptor.partition_label_namespace;
        if(!ns)return [];
        return copy(data.evidence.filter(e=>e.local_cluster_id===null||(Number.isInteger(c)&&e.local_cluster_id===ns+":"+c)));
      },
      onSelectionChange: fn=>subscribe("selection",fn),
      onDatasetChange: fn=>subscribe("dataset",fn),
      requestSelection(d,w,id) {
        const x=collection(d,w);
        if(!x) return null;
        const row=(trusted?x.rows:x.macros).find(v=>(trusted?v.cell_id:v.macro_id)===id);
        if(!row)return null;
        const event={dataset_id:d,window_id:w,cell_id:trusted?row.cell_id:null,
          local_cluster_id:trusted?row.local_cluster_id:row.dominant_local_id,source_run_id:x.descriptor.source_run_id};
        on.selection.forEach(fn=>fn(copy(event)));
        return event;
      },
      requestDataset(d,w) {
        const x=collection(d,w); if(!x)return null;
        on.dataset.forEach(fn=>fn(copy(x.descriptor)));
        return copy(x.descriptor);
      },
      resolveContext(context,d,w) {
        const x=collection(d,w), desc=x?.descriptor;
        const explicit = trusted && context?.grid_id===desc?.grid_id &&
          context?.dataset_id===d && context?.window_id===w;
        return {region_id:null,grid_id:context?.grid_id===desc?.grid_id?desc?.grid_id??null:null,
          source_asset_id:desc?.source_ids.includes(context?.source_asset_id)?context.source_asset_id:null,
          temporal_context:null,
          selected_cell_id:explicit&&x?.rows.some(row=>row.cell_id===context.selected_cell_id)?context.selected_cell_id:null,
          scientific_status:copy(data.scientific_status)};
      }
    };
    if(trusted) api.getRawEmbedding = ({dataset_id,window_id,cell_id}) =>
      copy(collection(dataset_id,window_id)?.rows.find(x=>x.cell_id===cell_id)?.components.RAW ?? null);
    return Object.freeze(api);
  }
  root.createLITEmbeddingBridge=createBridge;
  if(typeof module!=="undefined")module.exports={createBridge};
})(globalThis);
