"""Supplementary tree clusters and ground finishes. Deterministic, separate from the collision network."""
import math,random,cmath
import community127,reflecting,memory_mall,knights_plaza,union_gardens
import shapely as s
from details import pair,kit
from residence import joinery,location,U,O
from district import axes

def planting(put,parts,areas,C,exclude):
 rng=random.Random(49203)
 def tree(q,h,lush):
  if 806<q.real<825 and 1048<q.imag<1069:q+=5j
  tone=rng.choice(['50673c','5c7545','405937','4c6239','3d543b'])
  reserved=community127.room_for_crops(q) or reflecting.crown_exclusion(q) or memory_mall.managed(q) or knights_plaza.managed(q) or union_gardens.managed(q)
  def add(name,c,height,sz,color,mat='Grass',**kw):
   if reserved:return
   put(name,c,height,sz,color,mat,CanCollide=False,**kw)
  radius=h*.51
  add('Live oak trunk',q,h*.33,(.66*h,.053*h,.053*h),'705c45','Wood',Shape='Cylinder',rot=[0,-1,0,1,0,0,0,0,1])
  add('Crown',q,h*.82,(radius*1.62,(.86 if lush else 1.12)*radius,radius*1.48),tone,Shape='Ball')
  if lush:
   for j in range(4):
    v=cmath.exp(1j*(j*1.571+rng.random()))
    t=rng.uniform(.35,.79)*radius
    a=q+v*t;z=h*rng.uniform(.65,.94)
    r=rng.uniform(.76,1.21)*radius
    add('Oak foliage',a,z,(r*1.19,r*.61,r*.97),rng.choice([tone,'4b6733','405c39','526937']),Shape='Ball')
    dy=z-h*.39;L=math.hypot(t,dy);si=dy/L;co=t/L
    # The crown is fitted separately. Stop the branch at the north
    # masonry of BHC 121 so it cannot pierce the Learning Lab ceiling.
    mid,level=(q+a)/2,(h*.39+z)/2
    if -243.24<q.real<-230.14 and 41.55<q.imag<43 and a.imag<41.55:
     reach=(q.imag-41.55)/(q.imag-a.imag)
     mid,level=q+v*t*reach/2,h*.39+dy*reach/2
     L*=reach
    add('Limb',mid,level,(L,.17,.19),'64563d','Wood',Shape='Cylinder',rot=[v.real*co,-v.real*si,v.imag,si,co,0,-v.imag*co,v.imag*si,v.real])
    if abs(q-(233+519j))<175 or abs(q)<340:
     side=v*(.18+.29j*(-1)**j)
     add('Oak foliage',a+side*r,z+(.09 if j%2 else -.13)*r,(.72*r,.39*r,.63*r),tone if j%2 else '395536',Shape='Ball')
   for j in range(3):
    v=cmath.exp(2.094j*j)
    add('Low planting',q+v*(.52+.14*j),.19+.06*j,(1.14,.48+.12*j,.86),'496534',Shape='Ball')
 masks=[g for t,g in areas.values() if t.get('leisure') in ('swimming_pool','pitch','track') or t.get('highway')=='pedestrian' or t.get('amenity')=='fountain']
 masks.append(areas['a37023055'][1].convex_hull)
 masks.extend([areas[k][1] for k in ['a8237463','a1659067816']])
 avoid=s.union_all(masks);s.prepare(avoid)
 # Preserve the sight line within the internal residential courtyard.
 def available(q):
  z=(complex(q.x,q.y)-O)/U
  return not(abs(z.real)<28 and -48<z.imag<10) and not exclude.intersects(q) and not avoid.intersects(q)
 arb=areas['a36989783'][1]
 for poly in s.get_parts(arb):
  x,y,X,Y=poly.bounds
  for _ in range(int((X-x)*(Y-y)/96)):
   q=s.Point(rng.uniform(x,X),rng.uniform(y,Y))
   if poly.covers(q) and C.covers(q) and available(q):
    tree(complex(q.x,q.y),rng.uniform(7.4,13.2),False)
 # Tree spacing varies across open lawns, academic core and the residential courts.
 taken={}
 for i,(t,g) in areas.items():
  if not (t.get('landuse')=='grass' or t.get('leisure')=='garden') or g.area<24 or not C.covers(g.centroid):continue
  x,y,X,Y=g.bounds
  for _ in range(min(120,int((X-x)*(Y-y)/60)+2)):
   q=s.Point(rng.uniform(x,X),rng.uniform(y,Y))
   if not g.contains(q) or not available(q):continue
   c=complex(q.x,q.y);k=(int(q.x//10),int(q.y//10))
   if any(abs(c-p)<9 for a in [-1,0,1] for b in [-1,0,1] for p in taken.get((k[0]+a,k[1]+b),[])):continue
   taken.setdefault(k,[]).append(c)
   tree(c,rng.uniform(6.3,10.3),True)
 # Broad canopies around the reflecting pond, Union and Honors.
 for center,radius in [(-66+9j,120),(-180-222j,88),(-244+22j,38),(-460+204j,77),(22-814j,102)]:
  for j in range(230):
   c=center+radius*math.sqrt(rng.random())*cmath.exp(6.28j*rng.random())
   q=s.Point(*pair(c))
   if not available(q) or any(abs(c-p)<9 for k in range(-1,2) for v in range(-1,2) for p in taken.get((int(c.real//10)+k,int(c.imag//10)+v),[])):continue
   if exclude.intersects(q.buffer(1.55)):continue
   taken.setdefault((int(c.real//10),int(c.imag//10)),[]).append(c)
   tree(c,rng.uniform(7,11),True)

def water(put,parts,g,fill,edges,i):
 fill(g.buffer(1.62).difference(g),.083,.12,'d9c6a4','Pavement',.16)
 fill(g,.074,.11,'3999ae','Glass',.11)
 for a,b in edges(g.simplify(.2)):
  if abs(a-b)>.1:put('Pool coping',(a+b)/2,.121,(abs(a-b)+.05,.13,.29),'f6e9d3','Concrete',(b-a)/abs(b-a),CanCollide=False)
 if i=='a480308570':
  c,u,L,D=axes(g)
  for j in range(1,8):
   q=c+u*1j*(j/8-.5)*D
   put('Lap lanes',q,.146,(L-.4,.057,.082),'d6ecf3' if j%2 else '256392','SmoothPlastic',u,CanCollide=False)
def streets(put,parts):
 p,F,_,_,_,_,plant,sign,_=joinery(put,parts,O,U,0)
 # Paved passage through the retail wings, between the plaza and the residence.
 F('East forecourt',0,35.94,.03,6.06,18.51,.102,'d6c6a7','Pavement')
 for x in [-1,1]:
  F('Brick edging',x*2.73,36,.132,.34,18.2,.025,'9c6853','Brick')
  for j in range(6):F('Walk joint',0,28.2+j*3,.13,5.71,.041,.019,'927e65')
  F('Arcade blade',x*3.07,43.09,3.43,.49,5.57,5.21,'b56446','Concrete')
  F('Pilaster',x*3.07,45.49,.12,.55,.62,3.4,'b56446')
  F('Lantern',x*2.72,43.7,2.58,.19,.29,.57,'ffefcb','Neon')
 F('Portal',0,43.12,3.38,6.32,5.52,.27,'d2b694')
 F('Bridge',0,45.66,3.56,6.47,.29,5.1,'af664a')
 F('Opening',0,45.86,5.78,4.58,.15,1.36,'383630','Glass')
 F('Cornice',0,43.11,8.62,6.93,5.97,.31,'ece2c7')
 sign('TOWER III',0,45.94,3.76,4.22,True)
 for j in [-1,1]:
  for k in range(4):
   x=j*(4.74+k*1.27)
   F('Pier',x,26.69,3.68,.14,.36,20.06,'f6e9d2')
 # Wall finish and covered display panels along closed shop bays.
 for x,y,w in [(12.44,44.9,4.7),(-12.75,45.01,8.21),(-5.61,46.04,4.43),(23.93,45.57,4.18)]:
  F('Retail panel',x,y+.13,.18,w,.19,2.92,'263a3d','Glass')
  for j in range(1,5):
   F('Door rail',x+w*(j/5-.5),y+.26,.18,.087,.1,2.96,'68523a','Metal')
  F('Transom rail',x,y+.26,2.45,w,.1,.08,'ad926b')

def frontage(put,parts):
 # Colonnade and street furniture stay clear of the routed center of the pavement.
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,O,U,0)
 for j in [-50,-43,-27,-17,-7,6,14,26,32,44]:
  x=j;y=50.15-.0204*j
  q=location(x,y)
  F('Paver surround',x,y-.14,.158,1.35,.91,.04,'837863','Pavement')
  F('Grate',x,y-.14,.205,.76,.71,.061,'48473d','Metal')
  from details import palm
  def stem(*args,**kwargs):
   kwargs.update(CanCollide=False)
   put(*args,**kwargs)
  palm(stem,q,7.46+.68*(j%3))
 for j in [-48,-23,-12,9,23]:
  y=49.92-.0204*j
  F('Stone seat',j,y,.145,1.97,.52,.52,'dad5c3','Concrete')
  F('Seat cap',j,y,.666,2,.56,.096,'ebe8d4','Concrete')
 for j in range(4):
  x=28.7+j*.75
  F('Bistro table',x,43.4,.804,.63,.62,.064,'574940','Wood')
  F('Pedestal',x,43.4,.14,.09,.09,.69,'51453f','Metal')
  for side in [-1,1]:
   y=43.4+side*.56
   F('Cafe chair',x,y,.511,.419,.438,.076,'483f3b','Metal')
   F('Chair leg',x,y,.147,.085,.086,.38,'483f3b','Metal')
   F('Chair base',x,y,.14,.32,.32,.038,'483f3b','Metal')
   F('Chair back',x,y+side*.206,.565,.42,.061,.456,'574940','Wood')
