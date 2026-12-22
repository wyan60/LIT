"""Extract matched 2015 municipal coefficient candidates from three official PDFs converted with pdftotext -layout."""
from pathlib import Path
import re,csv,sys
from decimal import Decimal
d=Path(sys.argv[1])
cities={'藤沢市':14205,'茅ヶ崎市':14207,'海老名市':14215,'寒川町':14321}
areas={}
for p in [12,14]:
 def rows(p,n):
  return [(l,v) for l in (d/f'landuse_p{p}.txt').read_text().splitlines() if len(v:=re.findall(r'(?<!\S)\d[\d,]*\.\d(?!\S)',l))==n]
 a,b=rows(p,16),rows(p+1,19); assert len(a)==len(b)
 for i,(l,v) in enumerate(a):
  city=next((c for c in cities if l.startswith(c)),None)
  if not city: continue
  assert '小計' in a[i+2][0]
  x=[Decimal(s.replace(',','')) for s in a[i+2][1]]
  y=[Decimal(s.replace(',','')) for s in b[i+2][1]]
  # Independently check rounding consistency of the two component land-use rows.
  for k in [1,13,15]:
   assert abs(sum(Decimal(a[j][1][k].replace(',','')) for j in [i,i+1])-x[k])<=Decimal('0.1')
  assert abs(sum(Decimal(b[j][1][0].replace(',','')) for j in [i,i+1])-y[0])<=Decimal('0.1')
  areas[city]=(x[1],x[13],x[15],y[0],y[-1],p)
assert set(areas)==set(cities)
commerce=(d/'commerce_202209.txt').read_text().split('年間商品販売額                  －市区町村別－')[-1]
industry=(d/'industry_2019gaiyou.txt').read_text().split('表 14     市区町村別製造品出荷額等')[1].split('\f')[0]
def row(t,city):
 x=[l for l in t.splitlines() if re.sub(r'\s','',l).startswith(city)]
 assert len(x)==1,(city,x)
 return x[0]
rows=[]
for city,code in cities.items():
 field,com,heavy,light,total,p=areas[city]
 cr=row(commerce,city)
 ir=row(industry,city)
 sales=int(re.findall(r'\d[\d,]*',cr)[-1].replace(',',''))
 # Five numeric columns separated by two or more spaces (digit grouping is single spaces).
 ship=int(re.split(r'\s{2,}',re.search(r'\d.*',ir).group())[1].replace(' ',''))
 for ind,numerator,denom,source in [('PR-05',sales,com,'commerce_202209.pdf printed p157; annual sales 2015, census 2016'),('PR-06',ship,heavy+light,'industry_2019gaiyou.pdf Table 14 H27; shipment 4+ employees')]:
  rows.append(dict(candidate_id=f'A07-{ind}-{code}-2015-v01',indicator=ind,city_code=code,municipality=city,year=2015,numerator_million_JPY=numerator,denominator_ha=str(denom),coefficient_JPY_m2_year=str(Decimal(numerator)*100/denom),field_ha=str(field),heavy_industry_ha=str(heavy),light_industry_ha=str(light),municipal_total_ha=str(total),denominator_source=f'2_2_toshi_r4.pdf Table 13 PDF pages {p}-{p+1}',numerator_source=source,status='diagnostic_candidate_not_approved'))
with open(sys.argv[2],'x',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for r in rows:print(r['indicator'],r['municipality'],r['numerator_million_JPY'],r['denominator_ha'],r['coefficient_JPY_m2_year'])
