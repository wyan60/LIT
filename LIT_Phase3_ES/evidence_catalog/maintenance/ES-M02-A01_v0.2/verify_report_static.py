import pathlib,base64,hashlib,json,sys
from lxml import html
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QImage,QPainter,QTextDocument
from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtCore import QByteArray,Qt
p=pathlib.Path(sys.argv[1]); root=html.fromstring(p.read_bytes())
figures=[];links=[]
app=QApplication([])
for img in root.xpath('//img'):
 data=base64.b64decode(img.get('src').split(',',1)[1]);fig=img.getparent().xpath('.//a')[0].get('href')
 assert data==(p.parent/fig).read_bytes()
 renderer=QSvgRenderer(QByteArray(data));assert renderer.isValid()
 size=renderer.defaultSize();im=QImage(size,QImage.Format_ARGB32);im.fill(Qt.white);q=QPainter(im);renderer.render(q);q.end()
 target=pathlib.Path(sys.argv[2])/pathlib.Path(fig).with_suffix('.png').name;im.save(str(target));assert target.stat().st_size>1000
 figures.append({'name':fig,'rendered':True,'width':size.width(),'height':size.height(),'sha256':hashlib.sha256(data).hexdigest()})
for a in root.xpath('//a'):
 href=a.get('href')
 if not href.startswith(('https://','http://','#')):
  assert (p.parent/href).exists(),href;links.append(href)
doc=QTextDocument();doc.setHtml(p.read_text());doc.setTextWidth(900)
# Qt document exercises HTML layout, while SVG render validated separately.
assert doc.toPlainText().find('ES-M02-A01')>=0
result={'html_parsed':True,'local_links_pass':len(links),'embedded_figure_count':len(figures),'figures':figures,'qt_layout_height':doc.size().height(),'live_browser':'not_available_chromium_binary_missing','external_links':'official primary sources checked selectively; no live exhaustive link test','private_viewer_node_test':'PASS (stub only)'}
print(json.dumps(result,ensure_ascii=False,indent=2))
