#!/usr/bin/env python3
"""Create private offline diagnostic viewer. Never deploy the output publicly."""
import sys, pathlib, base64, json, io
import numpy as np
from osgeo import gdal
from PIL import Image
from matplotlib import colormaps
from html import escape
src=pathlib.Path(sys.argv[1]); dest=pathlib.Path(sys.argv[2])
d=gdal.Open(str(src)); arr=d.ReadAsArray().astype('<f4'); h,w=arr.shape[1:]
b64=lambda b:base64.b64encode(b).decode()
panels=[]
for i,name,cmap in [(0,'Raw ROSEN_K (unit unverified)','viridis'),(1,'Official-line distance (m)','magma'),(2,'Image-candidate distance (m)','magma'),(4,'Diagnostic status','tab10')]:
    a=arr[i];valid=a!=-9999;vmin=float(np.min(a[valid]));vmax=float(np.percentile(a[valid],95)) if i!=4 else 3.
    rgba=(colormaps[cmap](np.clip((a-vmin)/max(vmax-vmin,1e-9),0,1))*255).astype('uint8')
    rgba[~valid]=[226,232,240,255]; buf=io.BytesIO();Image.fromarray(rgba).save(buf,format='PNG')
    panels.append({'label':name,'png':'data:image/png;base64,'+b64(buf.getvalue()),'min':vmin,'max95':vmax})
page='''<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ES-M02-A01 非公開診断 Viewer</title><style>body{font:16px system-ui,sans-serif;margin:0;color:#152d40;background:#f4f7fa}main{max-width:1000px;margin:auto;padding:24px}header{background:#193f61;color:#fff;padding:22px;border-radius:12px}h1{font-size:24px;margin:0 0 8px}section{background:white;padding:20px;margin:16px 0;border-radius:12px}label{font-weight:bold}select{font:inherit;padding:8px;margin:8px}img{display:block;width:min(100%,700px);image-rendering:pixelated;border:1px solid #9badbd;cursor:crosshair}pre{white-space:pre-wrap;background:#f0f5f8;padding:12px}small{color:#456}footer{font-size:13px}</style><main><header><h1>ES-M02-A01 ｜ 10m診断 Viewer</h1>非公開・研究診断。価格単位・距離閾値未承認。正式価格面ではありません。</header><section><label for="layer">表示レイヤー</label><select id="layer"></select><div id="legend"></div><img id="map" alt="10m診断格子、北が上。クリックで属性を表示"><p>セルをクリックして原属性・距離・判定を確認できます。灰色はNoData。</p><pre id="inspect">未選択</pre></section><footer>EPSG:32654、10m、歴史的2015年行政界による診断マスク。raw値は正式円/㎡として使用不可。画像候補距離は道路確認ではない。距離は無制限の診断値のみ。9m公称座標変換精度。LIT実本体には未導入。</footer></main><script>'''
page+='const W='+str(w)+',H='+str(h)+',panels='+json.dumps(panels)+',gt='+json.dumps(d.GetGeoTransform())+', encoded="'+b64(arr.tobytes())+'";'
page+=r'''const bytes=Uint8Array.from(atob(encoded),x=>x.charCodeAt(0)),data=new Float32Array(bytes.buffer), sel=document.getElementById('layer'),img=document.getElementById('map');for(const [i,p] of panels.entries()){sel.add(new Option(p.label,i))}function update(){const p=panels[Number(sel.value)];img.src=p.png;document.getElementById('legend').textContent=p.label+' | min '+p.min.toFixed(2)+' / display max '+p.max95.toFixed(2)+(Number(sel.value)===3?' | 1 raw, 2 missing, 3 historic boundary outside':' (95th percentile clipping for display only)')}sel.onchange=update;update();img.onclick=e=>{const b=img.getBoundingClientRect(),x=Math.max(0,Math.min(W-1,Math.floor((e.clientX-b.left)/b.width*W))),y=Math.max(0,Math.min(H-1,Math.floor((e.clientY-b.top)/b.height*H))),v=i=>data[i*W*H+y*W+x],fmt=n=>n===-9999?'NoData':n.toFixed(2);document.getElementById('inspect').textContent='row '+y+' / col '+x+'\nUTM E '+(gt[0]+(x+.5)*10)+' / N '+(gt[3]-(y+.5)*10)+'\nROSEN_K raw (未承認): '+fmt(v(0))+'\n公式線まで (m): '+fmt(v(1))+'\n画像候補まで (m): '+fmt(v(2))+'\n診断source FID: '+fmt(v(3))+'\n診断status: '+fmt(v(4))+'\n正式価格: 未割当';};</script></html>'''
dest.write_text(page)
