/** P6-04 v0.1: pure, non-mutating adapter for Phase2 ENV-07f1 Viewer selection. */
export const SCHEMA = 'lit.dialogue.context.v0.1';
export const AE_SYSTEM = 'LIT1_AE_LANDSCAPE_15'; // proposed logical namespace, not an existing catalog ID
const finite = (x) => typeof x === 'number' && Number.isFinite(x);
const integer = (x) => Number.isInteger(x) && !Number.isNaN(x);

export function selectionContext({hit, clickedLngLat, meta, siteId='fujisawa', toLL}) {
  if (!meta || !finite(meta.x0) || !finite(meta.y0) || !finite(meta.cell_size_m) || meta.cell_size_m<=0 ||
      !integer(meta.width) || !integer(meta.height) || !meta.grid_version || !meta.classification_version) {
    throw new TypeError('Missing or invalid source grid metadata');
  }
  if (siteId!=='fujisawa') throw new RangeError('This pilot supports Fujisawa only');
  if (!clickedLngLat || !finite(clickedLngLat.lng) || !finite(clickedLngLat.lat) ||
      clickedLngLat.lng < -180 || clickedLngLat.lng >180 || clickedLngLat.lat < -90 || clickedLngLat.lat >90) {
    throw new TypeError('Real clicked WGS84 location required');
  }
  if (typeof toLL!=='function') throw new TypeError('Coordinate conversion must be injected');
  if (hit===null) return {schema:SCHEMA,status:'outside',site_id:siteId,selection:null,classification_refs:[],
    clicked_point:{lng:clickedLngLat.lng,lat:clickedLngLat.lat,crs:'EPSG:4326'},grid_version:meta.grid_version};
  if (!hit || !integer(hit.row) || !integer(hit.col) || hit.row<0 || hit.col<0 ||
      hit.row>=meta.height || hit.col>=meta.width || !hit.attrs ||
      !finite(hit.x) || !finite(hit.y)) throw new TypeError('Malformed cellAt hit');
  const attrs=hit.attrs;
  if (attrs.classification_valid!==1) return {schema:SCHEMA,status:'invalid',site_id:siteId,selection:null,
    classification_refs:[],clicked_point:{lng:clickedLngLat.lng,lat:clickedLngLat.lat,crs:'EPSG:4326'},grid_version:meta.grid_version};
  for(const field of ['Major5','Small10','Fine15']) if(!integer(attrs[field])) throw new TypeError('Missing AE class '+field);
  if (attrs.Z03!==null && attrs.Z03!==undefined && !integer(attrs.Z03)) throw new TypeError('Invalid Z03');
  const centerX=meta.x0+(hit.col+0.5)*meta.cell_size_m;
  const centerY=meta.y0-(hit.row+0.5)*meta.cell_size_m;
  const coords=toLL(centerX,centerY);
  if(!Array.isArray(coords)||coords.length!==2||!coords.every(finite)) throw new TypeError('Invalid center transformation');
  const grid={grid_id:meta.grid_version,row:hit.row,col:hit.col};
  return {
    schema:SCHEMA,status:'selected',site_id:siteId,grid,classification_version:meta.classification_version,
    selection:{kind:'cell',grid,attributes:{...attrs},spatial_unit_id:meta.grid_version,
      clicked_point:{lng:clickedLngLat.lng,lat:clickedLngLat.lat,crs:'EPSG:4326'},
      cell_center:{lng:coords[0],lat:coords[1],crs:'EPSG:4326'},
      cell_center_native:{x:centerX,y:centerY,crs:'EPSG:32654'}},
    classification_refs:[{classification_system_id:AE_SYSTEM,classification_version:meta.classification_version,
      class_code:attrs.Fine15,major_code:attrs.Major5,small_code:attrs.Small10,status:'registered_dictionary_only'}],
    active_classification_system_id:AE_SYSTEM,
    es_land_use_landscape_16:{status:'not_loaded',crosswalk_status:'not_established'},
    data_access:'read_only',knowledge_write:false
  };
}
