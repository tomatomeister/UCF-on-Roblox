"""Index generated solid geometry at roughly knee to head height in local meters."""
import shapely as s
import json
from pathlib import Path
from collections import Counter
import grades
class Clearance:
 def __init__(self):
  grades.load()
  names=[]; boxes=[]
  for file in sorted(Path('world').rglob('*.model.json')):
   for obj in json.loads(file.read_text())['Children']:
    p=obj['Properties']
    if not p.get('CanCollide',True) or obj['ClassName'] not in ('Part','Seat'):continue
    x,y,z,*r=p['CFrame'];w,h,d=p['Size']
    y-=3.57*grades.height(x/3.57,-z/3.57)
    # A Roblox cylinder runs along local X, including upright lamp posts.
    half=(abs(r[3])*w+abs(r[4])*h+abs(r[5])*d)/2
    if y-half>6.6 or y+half<1.45:continue
    v=complex(x,-z)/3.57
    a=complex(r[0],-r[6])*w/7.14
    b=complex(r[2],-r[8])*d/7.14
    if p.get('Shape')=='Cylinder' and abs(r[3])>.9999:
     boxes.append(s.Point(v.real,v.imag).buffer(max(h,d)/7.14,quad_segs=8))
    elif abs(r[4])>.99999:
     boxes.append(s.Polygon([(q.real,q.imag) for q in (v+a+b,v+a-b,v-a-b,v-a+b)]))
    else:
     c=complex(r[1],-r[7])*h/7.14
     projected=[v+ax*a+bx*b+cx*c for ax in [-1,1] for bx in [-1,1] for cx in [-1,1]]
     boxes.append(s.MultiPoint([(q.real,q.imag) for q in projected]).convex_hull)
    names.append(obj['Name'])
  self.names=names
  self.index=s.STRtree(boxes)
 def check(self,lines,radius=.47):
  a,b=self.index.query(lines,predicate='dwithin',distance=radius)
  return set(a),Counter(self.names[j] for j in b)
 def adjust(self,xy,adj,locked):
  # Nudge the centerline within a walkway where the building shell clips its edge.
  import math
  edges=[(a,b) for a in adj for b in adj[a] if a<b]
  rejected,_=self.check([s.LineString([xy[a],xy[b]]) for a,b in edges],.52)
  near=sorted({n for j in rejected for n in edges[j]}-set(locked))
  moved={}
  for n in near:
   p=xy[n]
   if not self.index.query(s.Point(p),predicate='dwithin',distance=.54).size:continue
   for radius in [.24,.48,.72,.94,1.08]:
    candidates=[(p[0]+radius*math.cos(k*math.pi/8),p[1]+radius*math.sin(k*math.pi/8)) for k in range(16)]
    bad,_=self.check(s.points(candidates),.57)
    free=[q for i,q in enumerate(candidates) if i not in bad]
    if free:
     moved[n]=min(free,key=lambda q:sum(math.dist(q,xy[m]) for m in adj[n]))
     break
  xy.update(moved)
  print("Adjusted points",len(moved))
