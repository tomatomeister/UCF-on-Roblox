"""Measure public route clearance and floor support at Hitt in local metres.
Run after build.py. Accounts for open doors. This checks the model, not actual access.
"""
from pathlib import Path
import json
import shapely as S
from shapely.affinity import affine_transform
from collections import Counter
import hitt
import numpy as np
import csv

def frame(shape):
 u=hitt.U;d=-hitt.O/u
 return affine_transform(shape,[u.real,u.imag,-u.imag,u.real,d.real,d.imag])

def furniture(model,f):
 for obj in model['Children']:
  n=obj['Name'];p=obj['Properties']
  if n in ('Section','Sliding entry') or not p.get('CanCollide',True):continue
  width,height,depth=np.array(p['Size'])/3.57
  x,y,z,*r=p['CFrame']
  elev=y/3.57-(.394+(f-2)*hitt.story)
  if elev-height*.5>1.92 or elev+height*.5<.331:continue
  mid=hitt.local(complex(x,-z)/3.57)
  a=complex(r[0],-r[6])*width*.5/hitt.U
  b=complex(r[2],-r[8])*depth*.5/hitt.U
  if p.get('Shape')=='Cylinder' and abs(r[3])>.99:
   polygon=S.Point(mid.real,mid.imag).buffer(.5*depth,quad_segs=5)
  else:
   polygon=S.Polygon([(q.real,q.imag) for q in [mid+a+b,mid+a-b,mid-a-b,mid-a+b]])
   if polygon.area<.00001:continue
  yield n,polygon,obj['ClassName']=='Seat'

def floors():
 from validate import areas
 outline=areas[hitt.key][1]
 model=json.loads(Path('world/Buildings/'+hitt.key+'.model.json').read_bytes())
 for f in range(1,6):
  footprint=frame(hitt.first(outline) if f==1 else hitt.fifth(outline) if f==5 else outline)
  objects=list(furniture(model,f))
  yield f,footprint,objects

def free_areas(g,items,margin=.375):
 from shapely.geometry import box
 floor=g.difference(box(-18,33,-14.4,38.32)).difference(box(-11,84,-7.4,89.32))
 mask=S.union_all([p for _,p,_ in items])
 safe=floor.difference(mask).buffer(-margin,quad_segs=4)
 components=[p for p in S.get_parts(safe) if p.area>.3]
 components.sort(key=lambda x:x.area,reverse=True)
 return components

def overlaps(objs):
 # Seat surfaces cannot share physical space with a partition or other seating.
 shapes=[p for n,p,isSeat in objs]
 index=S.STRtree(shapes)
 conflicts=[]
 for i,(n,chair,isSeat) in enumerate(objs):
  if not isSeat:continue
  for j in index.query(chair,predicate='intersects'):
   if i==j or (objs[j][2] and i>j):continue
   if chair.intersection(shapes[j]).area>.0025:
    conflicts.append((n,objs[j][0],round(chair.centroid.x,2),round(chair.centroid.y,2)))
 return conflicts

def judge(f,g,items):
 comps=free_areas(g,items)
 main=comps[0]
 failures=overlaps(items)
 unsupported=[(n,round(p.centroid.x,1),round(p.centroid.y,1)) for n,p,ch in items if ch and not g.buffer(.03).covers(p)]
 seats=Counter(n for n,_,ch in items if ch)
 isolated=[(round(c.area,1),round(c.centroid.x,1),round(c.centroid.y,1)) for c in comps[1:] if c.area>3.5]
 print(f,'seats',dict(seats),'main',round(main.area),'isolated',isolated[:9])
 print(f,'furniture',len(failures),failures[:8],'outside',unsupported[:5])
 return failures+unsupported

if __name__=='__main__':
 errors=[]
 for f,g,objects in floors():errors.extend(judge(f,g,objects))
 assert not errors,errors[:5]
