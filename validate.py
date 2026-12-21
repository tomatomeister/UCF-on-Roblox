import json,csv,rasterio,pyproj,shapely as s

from shapely.geometry import shape,Point
from pathlib import Path
proj=pyproj.Transformer.from_crs(4326,'+proj=aeqd +lat_0=28.602 +lon_0=-81.2 +datum=WGS84 +units=m',always_xy=True)
def local(g):return s.transform(g,proj.transform,interleaved=False)
data=json.load(open('cache/features.json'))
B={i:(t,local(s.from_wkt(g))) for i,t,g,*_ in data if i.startswith('a') and 'building' in t}
# Spelling from UCF's building index. Preserve the original feature IDs.
for ident,label in [('a309479682','Flagler Hall')]:
 if ident in B:B[ident][0]['name']=label
for t,_ in B.values():
 if t.get('name')=='Emegency Services Training Building':t['name']='Emergency Services Training Building'

from plaza import open_sites
for ident in open_sites:B.pop(ident,None)
print(len(B))
points=json.JSONDecoder().raw_decode(open('cache/map.html').read().split('"points"')[1].split(':',1)[1].strip())[0]
dem=rasterio.open('cache/elevation.tif')
print(dem.crs)
toDEM=pyproj.Transformer.from_crs(4326,dem.crs,always_xy=True)
priority='132 137 50 135 40 91 95 52 2 1 88'.split()
areas={i:(t,local(s.from_wkt(g))) for i,t,g,*_ in data if i.startswith("a")}
targets={"135":"a315876536","memorymall":"a8237463","360":"a545437624","1":"a309480214","329":"a542574608","123a":"a1373673704"}
# The directory indexes outdoor sites as buildings. The mapped loop surrounds
# the memorial pole, and contains UCF's site pin. Keep it out of B and areas.
places=areas.copy()
ring=next(local(s.from_wkt(w)) for i,t,w,*_ in data if i=='w833799129')
assert ring.is_ring
court=s.Polygon(ring)
assert court.contains(next(local(s.from_wkt(w)) for i,t,w,*_ in data if i=='n2776554522'))
places['w833799129']=({'name':'Veterans Commemorative Site'},court)
targets['480']='w833799129'
priority+=["memorymall","360"]
rows=[]
for k,t in points.items():
 if not t['gpoint'] or t['type']!='building':continue
 y,x=t['gpoint']
 if not (-81.217<x<-81.174 and 28.581<y<28.623):continue
 p=local(Point(x,y))
 i=targets.get(k) or min((g.distance(p),i) for i,(tags,g) in B.items() if tags["building"]!="roof")[1]
 d=places[i][1].distance(p)
 if k=='480':assert d==0 and 'Veterans' in t['name']
 h=next(dem.sample([toDEM.transform(x,y)]))[0]
 row=[k,t['name'],x,y,round(p.x*3.57,3),round(-p.y*3.57,3),round(float(h),2),i,places[i][0].get('name',''),round(d,2),'mapped outdoor court' if k=='480' else 'unfinished']
 if k in priority:print(k,row[7:10])
 rows.append(row)
def save(name,header,rows):
 with open(name,'w') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
save('inventory.csv','ucf name lon lat X Z DEM_m candidate OSM_name gap_m geometry',rows)
checks=[]
for f in json.load(open('cache/gis.json'))['features']:
 if not f["geometry"]:print("Missing",f["properties"]["Name"]);continue
 g=local(shape(f['geometry'])).buffer(0)
 score,i=max((g.intersection(b).area/g.union(b).area,i) for i,(_,b) in B.items() if b.intersects(g)) if any(b.intersects(g) for _,b in B.values()) else (0,'')
 checks.append([f['properties']['Name'],i,round(score,3)])
save('overlap.csv','GIS_name candidate IoU',checks)
print(len(rows),sum(r[9]>5 for r in rows),len(checks),sum(r[2]<.8 for r in checks))
paths=[r for r in data if r[1].get('highway') in ('footway','path','pedestrian','steps','living_street','cycleway') and len(r)==4 and r[1].get('foot')!='no' and r[1].get('access') not in ('no','private')]
nodes={n for r in paths for n in r[3]}
doors=[(int(i[1:]),local(s.from_wkt(g)),t) for i,t,g,*_ in data if i.startswith('n') and t.get('entrance') not in (None,'no','emergency','service','exit')]
audit=[]
for k in priority:
 r=next(r for r in rows if r[0]==k)
 t,g=areas[r[7]]
 near=[n for n,p,tags in doors if g.boundary.distance(p)<2]
 audit.append([k,r[1],r[7],r[9],len(near),len(nodes.intersection(near)),t.get('height','unknown')])
save('priority.csv','ucf name candidate gap_m entrances_2m shared_path_nodes height_m_tag',audit)
import collections
adj=collections.defaultdict(set)
for w in paths:
 for a,b in zip(w[3],w[3][1:]):
  adj[a].add(b)
  adj[b].add(a)
start=areas['a315870026'][1]
queue=[n for n,p,t in doors if start.boundary.distance(p)<2 and n in adj]
seen=set(queue)
while queue:
 n=queue.pop()
 for m in adj[n]-seen:
  seen.add(m)
  queue.append(m)
connected=s.union_all([local(s.from_wkt(w[2])) for w in paths if w[3][0] in seen])
reach=[]
for k,name,i,*_ in audit:
 g=areas[i][1]
 reach.append([k,name,round(connected.distance(g),2),sum(n in seen and g.boundary.distance(p)<2 for n,p,_ in doors)])
save('access.csv','ucf name gap_to_TowerIII_component_m connected_entrances',reach)
print(reach)
if __name__=='__main__':
 issues=[f'{name} has no connected mapped entrance' for k,name,d,count in reach if k not in ('memorymall','360') and not count]
 issues.extend(f'{name} footprint overlap {score:.1%} needs review' for name,i,score in checks if score<.80)
 issues.extend(f'{name} candidate {osm or i} is {gap} m away' for k,name,x,y,X,Z,h,i,osm,gap,status in rows if gap>10)
 Path('flags.txt').write_text('\n'.join(issues)+'\n')
 if issues:raise SystemExit('HOLD — review flags.txt before generation')
