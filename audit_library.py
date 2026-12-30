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

def study_access(f,main,items):
 # Targets just inside the doors, independent of the fixture generators.
 # The library plan marks staff and archive areas as closed.
 if f==1:
  targets={'170':(9.55,87.631),'175':(14.05,99.67),'175 centre':(18.33,96.71)}
  workstations=[p for n,p,ch in items if ch and n=='Instruction 175 seat']
  assert len(workstations)==40 and all(p.distance(main)<.78 for p in workstations)
 elif f==2:
  targets={'223':(19.8,38.28),'Games':(18.81,24.05),'Art wall':(1.54,26.72),
           '230 frontage':(23.29,29.087),'224 frontage':(14.124,30.531),
           'west tables':(-18.09,25.49),'lift approach':(6.028,38.52)}
 elif f==3:
  targets={'360A':(10.902,31.297),'375B frontage':(7.048,9.14),'360 east':(28.892,7.928)}
  for j in range(5):
   targets['360'+'JKLMN'[j]]=(10.962+j*3.608,10.59)
   targets[str(381-j)]=(-17.226+[6.864,4.191,4.871,4.871,5.889][j]-.645,7.04+4.377*j)
  for j in range(4):
   targets['360'+'EDCB'[j]]=(12.548+j*3.608,24.71)
   targets[str(386+j)]=(-24.55,5.72+j*7.817)
  for j in range(3):targets[str(371+j)]=(2.13+j*8.984,3.68)
  for j in range(2):
   targets['360'+'HF'[j]]=(9.356,12.408+j*8.342)
   targets['370'+'BA'[j]]=(-7.72,10.2+j*7.248)
  # Leave space to approach chairs from the public side of the tables.
  remote=[(n,p.centroid.wkt) for n,p,ch in items if ch and p.distance(main)>1.1]
  assert not remote,remote[:5]
 elif f==4:
  targets={'450':(5.147,35.01),'470':(1.44,4.943),'gallery':(15.357,96.455),
           'north lifts':(-4.143,83.011),'solarium':(6.115,93.247)}
  # Check through the DEC entrance and the studio doors, not just up to the wall.
  targets.update({'425':(-14.641,58.379),'427':(-18.81,67.88),'429':(-22.34,64.56),
                  '431':(-25.83,61.19),'Hitt Maker':(-16.44,57.26),
                  'Sound booth 1':(-21.85,54.51),'Sound booth 2':(-21.85,57.13)})
  # Centres of the clear floor in 427 and the rear of the aisle in 429.
  for label,x in [('429 rear',6.958),('427 floor',11.805)]:
   targets[label]=(-26.76+(x-4.47)*.70710678,59.134+(x+4.47)*.70710678)
  for n,y in [(493,30.046),(487,20.439),(481,9.786)]:targets[str(n)]=(-24.834,y-1.591)
  for i,n in enumerate((457,459,461,463,465,467,469,471)):
   targets[str(n)]=(-15.132 if i<6 else -16.027,30.65-i*3.815)
  targets['496']=(-20.17,32.937)
  for i,n in enumerate((460,462,464,466,468)):targets[str(n)]=(-5.73,22.996-i*3.815)
 elif f==5:
  targets={'501 exhibit':(-3.4,34.1),'520 window':(-24.4,21.2),'511':(1.37,9.4),
           '520 computers':(-10.89,9.62),'booths':(5.63,14.13),'lifts':(6.027,38.52)}
 else:return
 blocked=[label for label,xy in targets.items() if not main.covers(S.Point(*xy))]
 assert not blocked,(f,blocked)
 print(f,'study approaches on main walkable surface',len(targets))

def judge(f,g,items):
 comps=free_areas(g,items)
 main=comps[0]
 study_access(f,main,items)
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
