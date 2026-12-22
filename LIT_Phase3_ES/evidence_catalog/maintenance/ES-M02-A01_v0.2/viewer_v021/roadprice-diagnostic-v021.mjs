// LIT optional diagnostic overlay, separate from capture control. Local data ONLY.
export function installRoadPriceDiagnostic(map, manifest, dataBase, mount='bottom-left') {
 const sourceId='lit-es-m02-diagnostic-v021-src', layerId='lit-es-m02-diagnostic-v021-layer';
 if(!manifest||manifest.version!=='0.2.1'||!Array.isArray(manifest.scenario_assets)||manifest.scenario_assets.length===0||!Array.isArray(manifest.coordinates)||manifest.coordinates.length!==4)throw new Error('Invalid diagnostic manifest');
 if(map.getSource(sourceId)||map.getLayer(layerId))throw new Error('Diagnostic control already installed');
 let initialized=false, destroyed=false;
 const panel=document.createElement('div');panel.className='maplibregl-ctrl maplibregl-ctrl-group';panel.style.cssText='background:white;padding:12px;color:#172c3a;font:13px sans-serif;max-width:280px;line-height:1.5';
 const head=document.createElement('strong');head.textContent='ES-M02 路線価診断（未採用）';
 const note=document.createElement('div');note.textContent='距離・位置ずれは仮定条件。価格ではありません。';
 const distance=document.createElement('select'), shift=document.createElement('select'),stats=document.createElement('div'),legend=document.createElement('div');
 const label=(title,control)=>{const x=document.createElement('label');x.textContent=title+' ';x.append(control);return x};
 const fill=(select,values)=>{for(const v of values){const o=document.createElement('option');o.value=String(v);o.textContent=v+' m';select.append(o)}};
 fill(distance,[...new Set(manifest.scenario_assets.map(x=>x.distance_m))]);fill(shift,[...new Set(manifest.scenario_assets.map(x=>x.shift_m))]);
 distance.value='50';shift.value='9';legend.textContent='緑＝距離＋値の余裕｜橙＝近接のみ｜茶＝距離条件外｜灰＝2026藤沢界外';
 const choose=()=>manifest.scenario_assets.find(x=>x.distance_m===Number(distance.value)&&x.shift_m===Number(shift.value))||manifest.scenario_assets[0];
 const asset=x=>{if(!/^diagnostic_t\d{3}_e\d{2}\.png$/.test(x.file))throw new Error('Invalid filename');return dataBase.replace(/\/$/,'')+'/'+x.file};
 function render(){if(!initialized||destroyed)return;const x=choose();const src=map.getSource(sourceId);src.updateImage({url:asset(x),coordinates:manifest.coordinates});stats.textContent='近接 '+x.nominal.toLocaleString()+' ／ 値余裕＋距離 '+x.guarded.toLocaleString()+' ／ 2026界内 '+x.inside.toLocaleString();}
 distance.onchange=render;shift.onchange=render;panel.append(head,note,label('距離',distance),label('仮の位置ずれ',shift),stats,legend);
 function init(){if(initialized||destroyed)return;const x=choose();map.addSource(sourceId,{type:'image',url:asset(x),coordinates:manifest.coordinates});map.addLayer({id:layerId,type:'raster',source:sourceId,paint:{'raster-opacity':0.85,'raster-resampling':'nearest'}});initialized=true;render()}
 const control={onAdd(){return panel},onRemove(){destroyed=true;if(map.getLayer(layerId))map.removeLayer(layerId);if(map.getSource(sourceId))map.removeSource(sourceId);panel.remove()}};
 map.addControl(control,mount);if(map.loaded())init();else map.once('load',init);return control;
}
