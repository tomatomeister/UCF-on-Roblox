"""Recheck the actual serialized stripe polygons independent of row planning."""
import json,sys,collections
from pathlib import Path
from validate import areas,data,local
from parking import features, surface,box,pair
import shapely as s
from shapely.geometry import Polygon
C=areas['a2318457'][1]
paved=surface(areas,C)
guides,obs=features(data,local,C,areas)
def scan(folder):
 counts=collections.Counter()
 for f in [folder/'Parking.model.json',*(folder/'Buildings').glob('*.model.json')]:
  deck=f.name!='Parking.model.json'
  stripes=[]
  for v in json.loads(f.read_text())['Children']:
   if v['Name']!='Stall':continue
   a=v['Properties'];x,h,z,*r=a['CFrame'];w,_,d=a['Size']
   q=complex(x,-z)/3.57;u=complex(r[0],-r[6]);b=1j*u*d/7.14
   stripes.append(box(q-b,q+b,u,w/7.14))
  if not stripes:continue
  area=areas[f.name.split('.')[0]][1] if deck else paved
  counts['paint']+=len(stripes)
  counts['outside']+=int((~s.contains(area,stripes)).sum())
  if not deck:
   ids,_=obs.query(stripes,predicate='intersects')
   counts['road_path_or_landscape']+=len(set(ids))
  a,b=s.STRtree(stripes).query(stripes,predicate='intersects')
  counts['overlaps']+=int((a<b).sum())
  centers=s.centroid(stripes)
  a,b=s.STRtree(centers).query(centers,predicate='dwithin',distance=2.4)
  counts['centers_under_2.4m']+=int((a<b).sum())
 print(folder,dict(counts))
 return counts
if len(sys.argv)>1:scan(Path(sys.argv[1]))
result=scan(Path('world'))
assert not sum(result[k] for k in result if k!='paint')
rows=json.loads(Path('cache/rows06.json').read_text())
assert result['paint']==sum(len(r) for k,h,r in rows)
n=0
for k,h,r in rows:
 assert len(r)>=4
 for a,b in zip(r,r[1:]):
  for i in (0,2):assert 2.54<abs(complex(*a[i:i+2])-complex(*b[i:i+2]))<3.03
  n+=1
print(len(rows),'rows',n,'spaces')
# Adjacent spaces share an edge. Different rows must not share occupied area.
cells=[]
for key,h,r in rows:
 for a,b in zip(r,r[1:]):
  poly=Polygon([a[:2],a[2:],b[2:],b[:2]])
  assert poly.is_valid and poly.area>12
  if key.startswith('surface'):
   assert not len(obs.query(poly,predicate='intersects'))
   assert paved.contains(poly)
  else:assert areas[key][1].contains(poly)
  cells.append(poly)
i,j=s.STRtree(cells).query(cells,predicate='intersects')
assert all(cells[a].intersection(cells[b]).area<.001 for a,b in zip(i,j) if a<b)
print('Full bays clear:',len(cells))
