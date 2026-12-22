export function installRoadPriceControl(map) {
  const control = {onAdd() {
    const el=document.createElement('div'); el.className='maplibregl-ctrl maplibregl-ctrl-group';
    const a=document.createElement('a'); a.textContent='地価マップ'; a.target='LIT_CHIKAMAP'; a.style.cssText='display:block;padding:8px;background:white;color:#222';
    const b=document.createElement('button'); b.textContent='↓'; b.title='中心点記録を保存';
    const record=()=>{const c=map.getCenter(); return {longitude:c.lng,latitude:c.lat,crs:'EPSG:4326',year:2026,map_type:'fixed_asset_tax',url:`https://www.chikamap.jp/chikamap/Map?mid=226&mpx=${c.lng.toFixed(6)}&mpy=${c.lat.toFixed(6)}&bsw=1260&bsh=739`,created_at:new Date().toISOString()};};
    const update=()=>{a.href=record().url;}; update(); map.on('moveend',update);
    a.addEventListener('click',update); b.onclick=()=>{const r=record(); const u=URL.createObjectURL(new Blob([JSON.stringify(r,null,2)],{type:'application/json'})); const l=document.createElement('a'); l.href=u;l.download='ES-M02-center-'+Date.now()+'.json';l.click();setTimeout(()=>URL.revokeObjectURL(u),1000);};
    el.append(a,b); this.el=el;this.update=update;return el;
  },onRemove(){map.off('moveend',this.update);this.el.remove();}}; map.addControl(control,'top-left');return control;
}
