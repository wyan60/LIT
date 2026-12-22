from pathlib import Path
from lxml import html
from PIL import Image
import json,base64,io,hashlib
f=Path('private_delivery_v04/ES-M02-A01_PRIVATE_TECHNICAL_REPORT_JA_v0.4.0.html');p=html.fromstring(f.read_bytes());res=[]
for im in p.xpath('//img'):
 typ,b64=im.get('src').split(',',1);d=base64.b64decode(b64,validate=True)
 if 'svg+xml' in typ:continue
 name=im.getparent().xpath('./figcaption')[0].text_content().split('原本: ')[1]
 assert d==Path('private_v04',name).read_bytes()
 obj=Image.open(io.BytesIO(d));obj.load()
 res.append({'name':name,'dimensions':obj.size,'sha256':hashlib.sha256(d).hexdigest()})
assert len(res)==12 and len(p.xpath('//img'))==16
print(json.dumps({'private_images_equal':res,'total_embedded_figures':16,'browser_test':False},indent=2))
