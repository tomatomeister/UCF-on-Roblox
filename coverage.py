"""Offline, searchable footprint index for the current built inventory."""
from pathlib import Path
import csv,html,json
from validate import areas,proj,data,local
import math
import shapely as s
root=Path('release/1.31')
rows=list(csv.DictReader(open('generated.csv')))
baseline=set(Path('references/baseline13.txt').read_text().split())
for row in rows:row['baseline']=row['area'] in baseline
kinds=['reference-based sample interior','estimated common area','photo-informed exterior','estimated shell']
palette=['#07634f','#449d8d','#315c97','#c0b8a6']
roads=[local(s.from_wkt(raw)) for key,t,raw,*_ in data if key.startswith("w") and t.get('highway') in ('residential','primary','secondary','tertiary','unclassified','service') and raw.upper().startswith("LINESTRING")]
road_index=s.STRtree(roads)
limits={r['area']:r['limits'] for r in csv.DictReader(open('evidence.csv'))}
paths=[]
options=[]
bounds=[]
def draw(poly):
 rings=[]
 for ring in s.get_rings(poly):
  rings.append('M'+' '.join(f'{x:.1f},{-y:.1f}' for x,y in ring.coords)+'Z')
 return ''.join(rings)
for row in rows:
 i=row['area']
 g=areas[i][1]
 k=kinds.index(row['status'])
 name=row['name'] if row['name']!=i else 'Unnamed footprint '+i[1:]
 row['title']=name
 if row['baseline']:
  pt=g.representative_point()
  row['scope']=limits[i]
  lon,lat=proj.transform(pt.x,pt.y,direction='INVERSE')
  row['earth']=f'https://earth.google.com/web/@{lat:.7f},{lon:.7f},0a,160d,35y,0h,35t,0r'
  if roads:
   road=roads[road_index.nearest(pt)]
   q=road.interpolate(road.project(pt))
   lon,lat=proj.transform(q.x,q.y,direction='INVERSE')
   heading=math.degrees(math.atan2(pt.x-q.x,pt.y-q.y))%360
   row['street']=f'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={lat:.7f},{lon:.7f}&heading={heading:.1f}'
 a,b,c,d=g.bounds
 bounds.append((a,-d,c,-b))
 shape=''.join(draw(p) for p in s.get_parts(g.simplify(.22)))
 paths.append(f'<path id="{i}" data-kind="{k}" d="{shape}" fill="{palette[k]}" fill-rule="evenodd"><title>{html.escape(name)}</title></path>')
 options.append((name,f'<option value="{i}">{html.escape(name)}</option>'))
x,y=min(t[0] for t in bounds)-30,min(t[1] for t in bounds)-30
w,h=max(t[2] for t in bounds)-x+30,max(t[3] for t in bounds)-y+30
box=f'{x:.2f} {y:.2f} {w:.2f} {h:.2f}'
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>UCF • Model coverage</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f8f7f1;color:#173630;font:16px/1.42 system-ui}main{display:grid;grid-template-columns:minmax(315px,30%) 1fr;min-height:100vh}aside{padding:30px;background:white}small{letter-spacing:.13em;font-weight:700;color:#866516}h1{line-height:1.06;letter-spacing:-.045em;font-size:2.3em;margin:14px 0}h2{line-height:1.2;font-size:1.28em}svg{width:100%;height:91vh}path{cursor:pointer;stroke:#fff;stroke-width:.7}path:hover,path.chosen{stroke:#ad4a00;stroke-width:3;fill:#f4a636}input,select,button{font:inherit;border:1px solid #bebfb7;border-radius:6px;padding:9px;background:white;color:inherit}button{cursor:pointer}input,select{width:100%;margin:4px 0}a{color:#125853}#card{padding:4px 18px;background:#f5f3eb;margin:15px 0}section{padding:10px}i{display:inline-block;width:13px;height:13px;margin-right:7px;border-radius:2px}footer{font-size:.86em}nav{display:flex;align-items:center;gap:7px;flex-wrap:wrap}@media(max-width:740px){main{display:block}svg{height:64vh}aside{padding:16px}}</style>
<main><aside><small>UNOFFICIAL UCF • 1.31</small><h1>Model coverage</h1><p>Search or select a footprint to inspect its level of detail. The colors describe the model’s sources. All heights and unseen elevations are estimates.</p>''']
for j,k in enumerate(kinds):
 out.append(f'<div><i style="background:{palette[j]}"></i>{sum(r["status"]==k for r in rows)} {k}</div>')
out.append('''<h3>1.31 review</h3><nav><button id="estimated">67 estimates</button><button id="studied">55 photo studies</button></nav><p id="matchCount" aria-live="polite"></p><label for="query">Find a building</label><input id="query" type="search" placeholder="Tower III, library, area ID…"><select aria-label="Matching buildings" id="pick"><option value="">All buildings</option>''')
out.extend(v for _,v in sorted(options))
out.append('''</select><div id="card" aria-live="polite"></div><nav><button id="focusMap">Zoom to building</button><button id="reset">Show all</button></nav><p><a href="Compare.html">Photo comparisons</a> · <a href="Explore.html">Tour</a></p><footer>Original mapped footprints. Some records describe open shelters. Use <a href="https://map.ucf.edu/">UCF’s map</a> for navigation.<br>© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> • ODbL 1.0</footer></aside><section><b>↑ North</b> &nbsp; Select a footprint for details.''')
out.append(f'<svg id="map" viewBox="{box}" aria-label="Campus building footprints">')
out.extend(paths)
out.append('</svg></section></main><script>const items='+json.dumps({r['area']:r for r in rows},ensure_ascii=False).replace('<','\\u003c')+';')
out.append('''
const el=id=>document.getElementById(id),map=el("map"),all=map.getAttribute("viewBox"),pick=el("pick"),q=el("query"),list=[...pick.options];
function select(id){
 document.querySelector(".chosen")?.classList.remove("chosen");
 const row=items[id],card=el("card");card.replaceChildren();pick.value=id;
 el("focusMap").disabled=!row;
 if(!row){card.textContent=pick.options.length>1?"Select a building.":"No matches.";return}
 el(id).classList.add("chosen");
 const head=document.createElement("h2"),p=document.createElement("p");head.textContent=row.title;p.textContent=row.status+" · "+Number(row.estimated_m).toFixed(1)+" m estimated height · "+row.area;card.append(head,p)
 if(row.scope){
  const info=document.createElement("p");info.textContent=row.scope;card.append(info);
  for(const [key,title] of [["earth","Google Earth"],["street","Try nearby Street View"]]){
   if(!row[key])continue;
   const a=document.createElement("a");a.href=row[key];a.target="_blank";a.rel="noopener";a.textContent=title;a.style="display:block;margin:6px 0";card.append(a)
  }
 }
}
let scope="";
function search(){
 const term=q.value.trim().toLowerCase();
 const matches=list.filter(o=>!o.value||((!scope||(items[o.value].baseline&&items[o.value].status===scope))&&(o.text+" "+o.value).toLowerCase().includes(term)));
 pick.replaceChildren(...matches);
 el("matchCount").textContent=(matches.length-1)+" matches · "+(scope||"all buildings");
 for(const o of list)if(o.value)el(o.value).setAttribute("opacity",matches.includes(o)?1:.14);
 map.setAttribute("viewBox",all);select((term||scope)&&pick.options.length>1?pick.options[1].value:"")
}
q.oninput=search;pick.onchange=()=>{map.setAttribute("viewBox",all);select(pick.value)};
map.onclick=e=>{if(items[e.target.id]){scope="";q.value="";search();select(e.target.id)}};
el("focusMap").onclick=()=>{const b=el(pick.value).getBBox();map.setAttribute("viewBox",[b.x-65,b.y-65,b.width+130,b.height+130].join(" "))};
el("reset").onclick=()=>{scope="";q.value="";search()};
el("estimated").onclick=()=>{scope="estimated shell";q.value="";search()};
el("studied").onclick=()=>{scope="photo-informed exterior";q.value="";search()};
select(Object.keys(items).find(id=>items[id].name==="Tower III"))
</script></html>''')
(root/'Coverage.html').write_text(''.join(out))
