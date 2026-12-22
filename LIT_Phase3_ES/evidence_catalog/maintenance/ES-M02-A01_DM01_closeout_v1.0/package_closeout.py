"""DM01 closeout packaging, no spatial operations. Run from workspace root."""
from pathlib import Path
import csv, hashlib, json, zipfile, re
from html import escape
from html.parser import HTMLParser
from PIL import Image
root=Path.cwd()
base=root/'ES-M02-A01_DM01_closeout_v1.0'
pub=base/'public'; priv=root/'private_DM01_closeout'
dest=root/'private_delivery_DM01_closeout'; dest.mkdir(exist_ok=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p): return list(csv.DictReader(p.open()))
def put(p,s):
    if p.exists(): raise FileExistsError(p)
    p.write_text(s,encoding='utf-8')
freeze="""# ES-M02-A01 凍結判断 2026-12-22 JST
- ユーザー：「よくできましたね。これ以上修正をかけないとして台帳整理へ進みましょう。」
- v0.8.0を診断用の現行計算成果として凍結。23成果の元manifest SHA-256・バイト数は全件一致。追加GIS計算は0回。
- v0.7.2抽出・v0.7.3相対位置合わせ・v0.8-preflight地番図確認を再利用系列とする。
- これは価格単位、原データ利用条件、測地系仮説、絶対位置、接道・代理距離、正式採用、Viewer本体統合の承認ではない。残工程は保留。将来の再開には別版と依存変更の明示が必要。
"""
put(pub/'FREEZE_ACCEPTANCE.md',freeze)
md=pub/'TECHNICAL_REPORT_JA.md'; html=pub/'TECHNICAL_REPORT_JA.html'
note='図版原本2件はSVGで保存し、InkscapeによるPNGレンダリングを確認。HTML内の図版埋め込みとリンク先ファイルの存在を静的検証。ブラウザ表示は未検証。'
md.write_text(md.read_text()+'\n## 5. 検証・凍結記録\n- '+note+'\n- [凍結判断](FREEZE_ACCEPTANCE.md)\n')
s=html.read_text()
s=s.replace('</body>','<h2>5. 検証・凍結記録</h2><p>'+escape(note)+'</p><p><a href="FREEZE_ACCEPTANCE.md">凍結判断</a></p></body>')
html.write_text(s)
class Checker(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]; self.imgs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and 'href' in a: self.links.append(a['href'])
        if tag=='img' and 'src' in a: self.imgs.append(a['src'])
c=Checker(); c.feed(s)
assert len(c.imgs)==2 and all(x.startswith('data:image/svg+xml;base64,') for x in c.imgs),str([x[:50] for x in c.imgs])
import base64
for x in c.imgs: assert b'<svg' in base64.b64decode(x.split(',',1)[1])
for link in c.links:
    assert (pub/link).is_file(),link
print('static links',len(c.links),'embedded svg',len(c.imgs))
for p in ['inventory_disposition.png','frozen_workflow.png']:
    im=Image.open(priv/p); im.verify(); print(p,Image.open(priv/p).size)
remote='https://github.com/wyan60/LIT/blob/main/LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-A01_DM01_closeout_v1.0/'
standalone=s
for link in c.links: standalone=standalone.replace('href="'+link+'"','href="'+remote+link+'"')
put(dest/'ES-M02-A01_DM01_closeout_report_v1.0.html',standalone)
items={}
rec=rows(priv/'recovery_register_PRIVATE.csv')
assert len(rec)==15
for r in rec:
    p=root/r['path']; assert p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256']
    items[r['supplement_member']]=p
for p in sorted(priv.iterdir()):
    if p.is_file(): items['audit_private/'+p.name]=p
for p in pub.iterdir():
    if p.is_file(): items['catalog/'+p.name]=p
for p in base.iterdir():
    if p.is_file(): items['scripts/'+p.name]=p
manifest={n:{'sha256':sha(p),'bytes':p.stat().st_size} for n,p in items.items()}
zpath=dest/'ES-M02-A01_PRIVATE_DM01_recovered_intermediates_v1.0.zip'
assert not zpath.exists()
with zipfile.ZipFile(zpath,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for n,p in items.items(): z.write(p,n)
    z.writestr('MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2))
    z.writestr('README.txt','PRIVATE. 15 recovered original files only; remaining historical files are referenced in audit_private/complete_scoped_file_register_PRIVATE.csv. Use the mapping to retrieve matching shapefile components from prior ZIPs, not regenerate them. All GIS originals are untouched. The manifest hashes all source members; README/manifest have ZIP CRC. Report links resolve within catalog/. Packaging process log is recorded separately after completion. No public redistribution of geographic data.')
with zipfile.ZipFile(zpath) as z:
    assert z.testzip() is None
    for n,v in manifest.items():
        b=z.read(n); assert len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'],n
    print('ZIP verified members',len(z.namelist()),'recovered originals',len(rec))
for p in dest.iterdir(): print(p.name,p.stat().st_size,sha(p))
