import base64,hashlib,zipfile,json,shutil,re,xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser
root=Path('ES-M02-A04_environment_v0.1');p=Path('private_en_v01');pub=root/'public';out=Path('private_delivery_en_v01');out.mkdir(exist_ok=False)
class Images(HTMLParser):
 def __init__(self): super().__init__();self.img=[];self.href=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='img':self.img.append(base64.b64decode(a['src'].split(',',1)[1],validate=True))
  if tag=='a':self.href.append(a['href'])
parser=Images();parser.feed((p/'TECHNICAL_REPORT_JA.html').read_text())
assert sorted(parser.img)==sorted(f.read_bytes() for f in (p/'figures').glob('*.png'))
for x in re.findall(r'\]\(([^)]+)\)',(p/'TECHNICAL_REPORT_JA.md').read_text()):assert (p/x).is_file()
ET.fromstring((pub/'EN_workflow.svg').read_text())
assert (pub/'EN_workflow.svg').read_text() in (pub/'TECHNICAL_REPORT_JA.html').read_text()
assert (pub/'TECHNICAL_REPORT_JA.md').exists()
htmlfile=out/'ES-M02-A04_PRIVATE_environment_report_v0.1.html';shutil.copyfile(p/'TECHNICAL_REPORT_JA.html',htmlfile)
zipfile_path=out/'ES-M02-A04_PRIVATE_environment_v0.1.zip'
member={}
for f in p.rglob('*'):
 if f.is_file():member['GIS_and_report/'+str(f.relative_to(p))]=f
for f in root.glob('*'):
 if f.is_file():member['workflow/'+f.name]=f
# Preserve failed report script and its log, intermediate figure version receipts, no unnecessary repeated raster.
for f in (root/'report_attempt_v0.1.1').rglob('*'):
 if f.is_file():member['workflow/report_attempt_v0.1.1/'+str(f.relative_to(root/'report_attempt_v0.1.1'))]=f
with zipfile.ZipFile(zipfile_path,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name,f in member.items():z.write(f,name)
with zipfile.ZipFile(zipfile_path) as z:
 assert z.testzip() is None
 for name,f in member.items():assert z.read(name)==f.read_bytes()
assert htmlfile.read_bytes()==(p/'TECHNICAL_REPORT_JA.html').read_bytes()
print(json.dumps({'members':len(member),'zip_crc':'PASS','member_bytes_equal':'PASS','embedded_images':len(parser.img),'private_MD_links':'PASS','public_svg_XML_and_inline':'PASS','html_browser':'NOT_TESTED','files':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in out.iterdir()}},indent=2))
