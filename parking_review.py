"""Generate a local, searchable visual index of the compiled parking geometry."""
import math,json,csv,html
from collections import defaultdict
from pathlib import Path
from validate import areas,local,data
from parking import surface,width,FOOT
import shapely as s
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
import base64
C=areas['a2318457'][1]
lots={'surface-'+str(j):g for j,g in enumerate(s.get_parts(surface(areas,C))) if g.area>400}
roads=[(local(s.from_wkt(w)),t) for i,t,w,*_ in data if i.startswith('w') and 'highway' in t and t.get('area')!='yes']
tree=s.STRtree([r for r,t in roads])
names=[(i,t.get('name'),g) for i,(t,g) in areas.items() if t.get('amenity')=='parking' and t.get('name')]
marks=defaultdict(list)
for key,h,row in json.load(open('cache/rows06.json')):marks[key].extend(row)
def render(key,g):
 x,y,X,Y=g.bounds
 k=min(1030/max(1,X-x),690/max(1,Y-y))
 im=Image.new('RGB',(1080,740),'#8ca779')
 dr=ImageDraw.Draw(im)
 def pixel(a,b):return (540+(a-(x+X)/2)*k,370-(b-(y+Y)/2)*k)
 def fill(poly,c):
  for p in s.get_parts(poly):
   if p.geom_type!='Polygon' or p.is_empty:continue
   dr.polygon([pixel(*xy) for xy in p.exterior.coords],fill=c)
   for ring in p.interiors:dr.polygon([pixel(*xy) for xy in ring.coords],fill='#8ca779')
 fill(g,'#515963')
 if key.startswith('surface'):
  for i in tree.query(g):
   r,t=roads[i]
   fill(r.buffer(width(t)/2).intersection(g),'#e0dbcb' if t['highway'] in FOOT else '#363d47')
  for i,(t,a) in areas.items():
   if t.get('landuse')=='grass' and g.intersects(a):fill(a.intersection(g),'#719064')
 for a,b,c,d in marks[key]:dr.line([pixel(a,b),pixel(c,d)],fill='#fefcf4',width=max(1,round(.11*k)))
 f=BytesIO();im.save(f,'PNG')
 return im,base64.b64encode(f.getvalue()).decode()
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>UCF • Parking review</title><style>
body{margin:auto;padding:3vw;background:#142127;color:#faf9f1;font:16px system-ui;max-width:1500px}h1{font-size:clamp(28px,4vw,54px);margin-bottom:12px}p{max-width:750px;color:#bacacb;line-height:1.55}input{font:inherit;padding:12px;border-radius:8px;width:min(80vw,420px);margin-bottom:22px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(360px,100%),1fr));gap:18px}article{background:#223139;border-radius:12px;overflow:hidden}article:has(details[open]){grid-column:1/-1}summary{padding:14px;cursor:pointer;font-weight:650;color:#ffcf60}img{width:100%;display:block}small{display:block;margin:12px}a{color:#ffcf60}</style>
<h1>Parking review · 1.31</h1><p>North is up. White lines show generated dividers. Dark bands indicate roads and cream bands indicate paths. Green shows planting or land beyond the pavement. Each view has its own scale. Click a heading to enlarge the plan. Counts describe the simulation only.</p><input aria-label="Find a lot" placeholder="Search by lot, deck or ID" oninput="for(const a of document.querySelectorAll('article')) a.hidden=!a.innerText.toLowerCase().includes(this.value.toLowerCase()) && !a.textContent.toLowerCase().includes(this.value.toLowerCase())"><main>''']
sheet=Image.new('RGB',(1200,117*11),'white')
for j,t in enumerate(sorted(csv.DictReader(open('parking.csv')),key=lambda x:-int(x['area_m2']))):
 key=t['area'];g=lots[key] if key in lots else areas[key][1]
 title=' / '.join(sorted(set(n for _,n,a in names if g.intersection(a).area>80))) if key in lots else areas[key][0]['name']
 title=html.escape(title or key)
 im,png=render(key,g)
 sheet.paste(im.resize((198,115)),(200*(j%6),117*(j//6)))
 out.append(f'<article><details><summary>{title} · {t["spaces"]} spaces</summary></details><img loading="lazy" alt="{title}" src="data:image/png;base64,{png}"><small>{key} · {t["rows"]} rows · {t["area_m2"]} m²</small></article>')
out.append('</main><p>Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. Layouts are approximate.</p></html>')
Path('release/1.31/Parking.html').write_text(''.join(out))
sheet.save('cache/Lots06.png')
