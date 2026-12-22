from lxml import html
from pathlib import Path
from PIL import Image
import base64,hashlib,io,json
p=Path('private_delivery_v02/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.2.1.html')
r=html.fromstring(p.read_bytes())
res=[]
for img in r.xpath('//img'):
 mime,b64=img.get('src').split(',',1);data=base64.b64decode(b64,validate=True)
 if 'svg+xml' in mime: continue
 cap=img.getparent().xpath('./figcaption')[0].text_content();name=cap.split('原本: ')[1]
 assert data==Path('private_v02',name).read_bytes()
 im=Image.open(io.BytesIO(data));im.load();res.append({'path':name,'size':im.size,'sha256':hashlib.sha256(data).hexdigest()})
assert len(res)==4 and len(r.xpath('//img'))==8
print(json.dumps({'html_parsed':True,'private_figures_decoded_and_equal':res,'public_embedded_figures':4,'browser_visual_test':False},ensure_ascii=False,indent=2))
