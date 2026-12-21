"""Generate complete parking rows in metric coordinates. Keep evidence for QA."""
import math, json, csv, random
from pathlib import Path
import shapely as s
from shapely.geometry import LineString,Point,Polygon
from details import pair
PITCH=2.78
DEPTH=4.85
FOOT={'footway','pedestrian','cycleway','steps','path','bridleway'}
def width(t):
 w=str(t.get('width',''))
 if w.replace('.','',1).isdigit():return float(w)
 if t.get('service')=='parking_aisle':return 5.8
 return 2.25 if t['highway'] in FOOT else dict(service=4,primary=10,secondary=8).get(t['highway'],6)

def box(a,b,u,r):
 return Polygon([pair(a-u*r),pair(a+u*r),pair(b+u*r),pair(b-u*r)])

def surface(areas,C):
 return s.union_all([g.intersection(C) for t,g in areas.values() if t.get('amenity')=='parking' and 'building' not in t and g.intersects(C)])

def features(data,local,C,areas,lanes_only=False):
 guides=[];obstacles=[]
 for i,t,raw,*_ in data:
  if not i.startswith('w') or 'highway' not in t:continue
  r=local(s.from_wkt(raw))
  if not r.intersects(C) or r.geom_type!='LineString':continue
  if t.get('service')=='parking_aisle':guides.append(r)
  obstacles.append(r.buffer(width(t)*.5+.16,quad_segs=3))
 if lanes_only:return s.STRtree(obstacles)
 for t,g in areas.values():
  if 'building' in t or t.get('natural')=='water' or t.get('landuse')=='grass' or t.get('highway')=='pedestrian' or t.get('amenity')=='parking_space':
   if g.intersects(C):obstacles.append(g.buffer(.32,quad_segs=2))
 return guides,s.STRtree(obstacles)

def sequences(seq):
 run=[]
 for v in seq+[None]:
  if v is None:
   if len(run)>=3:yield run
   run=[]
  else:run.append(v)

def fair_row(row,usable):
 # Retain centers, lengths, full bay clearance and the mapped aisle curve.
 marks=[r[0] for r in row]+[row[-1][1]]
 for _ in range(5):
  old=marks.copy()
  for i,(a,b) in enumerate(old):
   direction=(b-a)*2
   for j in (max(0,i-1),min(len(old)-1,i+1)):
    direction+=old[j][1]-old[j][0]
   if abs(direction)<1:continue
   v=direction/abs(direction)*DEPTH/2
   q=(a+b)/2
   trial=(q-v,q+v)
   if abs(trial[0]-a)<.0005:continue
   cells=[]
   for j in range(max(i-1,0),min(i+1,len(row))):
    left,right=(marks[j],trial) if j<i else (trial,marks[j+1])
    if any(not 2.54<abs(c-d)<3.03 for c,d in zip(left,right)):break
    g=Polygon([pair(left[0]),pair(left[1]),pair(right[1]),pair(right[0])])
    if not g.is_valid or not usable.contains(g):break
    cells.append((j,(left,right,g)))
   else:
    marks[i]=trial
    for j,cell in cells:row[j]=cell
 return row

def candidates(line,side,usable):
 # Measure spacing at mid-stall radius so outer bends don't create giant spaces.
 offset=line.offset_curve(-side*5.66,quad_segs=5)
 for path in s.get_parts(offset):
  if path.length<3*PITCH:continue
  n=int(path.length/PITCH)
  marks=[]
  for j in range(n+1):
   d=(path.length-n*PITCH)*.5+j*PITCH
   q=complex(*path.interpolate(d).coords[0])
   u=complex(*path.interpolate(d+1.28).coords[0])-complex(*path.interpolate(max(0,d-1.28)).coords[0])
   if abs(u)<.5:marks.append(None);continue
   v=side*1j*u/abs(u)
   marks.append((q-v*DEPTH/2,q+v*DEPTH/2))
  cells=[]
  for a,b in zip(marks,marks[1:]):
   if not a or not b or any(not 2.54<abs(c-d)<3.03 for c,d in zip(a,b)):
    cells.append(None);continue
   g=Polygon([pair(a[0]),pair(a[1]),pair(b[1]),pair(b[0])])
   cells.append((a,b,g) if g.is_valid and usable.contains(g) else None)
  for row in sequences(cells):yield fair_row(row,usable)

def car(put,q,u,h,rng):
 # u faces across the parking space. Body, glass and wheels are scenery.
 color=rng.choice(['e4dfd3','30445c','8d3c36','444849','acb1b2','efede6','547267'])
 def add(name,x,y,z,w,d,t,c,mat='SmoothPlastic',**kw):
  put(name,q+u*complex(x,y),h+z,(w,t,d),c,mat,u,CanCollide=name in ("Body","Cabin"),**kw)
 add('Sill',0,0,.36,1.72,4.19,.28,'262a2c')
 add('Body',0,0,.63,1.83,4.31,.49,color,'Metal')
 add('Cabin',0,-.16,1.065,1.64,2.48,.53,'253441','Glass')
 add('Roof',0,-.16,1.37,1.67,2.49,.105,color,'Metal')
 add('B pillars',0,-.18,1.09,1.68,.151,.54,'171d21')
 for side in (-1,1):
  for end in (-1,1):
   add('Tire',side*.86,end*1.39,.335,.245,.67,.67,'212329',Shape='Cylinder')
   add('Hub',side*.989,end*1.39,.335,.032,.426,.426,'929699','Metal',Shape='Cylinder')
   add('Lamp',side*.624,end*2.155,.736,.48,.056,.148,'af3025' if end<0 else 'f4ebcd')
 add('Grille',0,2.164,.56,.87,.045,.235,'202426')
 add('Plate',0,-2.167,.62,.45,.04,.17,'e8e4da')

class Planner:
 def __init__(self,put,roads,obstacles):
  self.put=put;self.roads=roads;self.obs=obstacles;self.log=[];self.rows=[]
 def layout(self,g,h,key,deck=False):
  safe=g.buffer(-.54 if not deck else -2.2,quad_segs=3)
  if not deck:
   blocks=self.obs.geometries.take(self.obs.query(g))
   safe=safe.difference(s.union_all(blocks))
  safe=safe.buffer(-.079,quad_segs=3)
  s.prepare(safe)
  guides=[] if deck else [l for l in self.roads if l.intersects(g)]
  if not guides and deck:
   a,b,c,*_=g.minimum_rotated_rectangle.exterior.coords
   if math.dist(b,c)>math.dist(a,b):a,b=b,c
   u=complex(*b)-complex(*a);u/=abs(u)
   q=complex(*g.centroid.coords[0])
   for j in range(-7,8):
    z=q+u*complex(-150,17*j)
    r=LineString([pair(z),pair(z+300*u)]).intersection(g.buffer(-6))
    guides.extend(v for v in s.get_parts(r) if v.length>11)
  options=[]
  for line in guides:
   for side in [-1,1]:options.extend(candidates(line,side,safe))
  accepted=[];tips=[];cars=0;rng=random.Random(key)
  for run in sorted(options,key=len,reverse=True):
   def allowed(cell):
    if any(block.intersects(cell[2]) for block in accepted):return False
    return all(abs((a+b)/2-tip)>2.5 for a,b in cell[:2] for tip in tips)
   valid=[cell if allowed(cell) else None for cell in run]
   for row in sequences(valid):
    hull=s.union_all([v[2] for v in row])
    if not hull.is_valid or hull.area<sum(v[2].area for v in row)-.001:continue
    accepted.append(hull.buffer(.22,quad_segs=2))
    marks=[r[0] for r in row]+[row[-1][1]]
    tips.extend([(a+b)/2 for a,b in marks])
    self.rows.append([key,h,[[*pair(a),*pair(b)] for a,b in marks]])
    for a,b in marks:
     self.put('Stall',(a+b)/2,h+.017,(.106,.023,abs(a-b)),'ece8d8','SmoothPlastic',-1j*(b-a)/abs(b-a),CanCollide=False)
    for a,b,cell in row:
     v=(a[1]+b[1]-a[0]-b[0]);v/=abs(v)
     if not deck and cars<5 and rng.random()<.053 and safe.contains(cell.buffer(.07)):
      car(self.put,complex(*cell.centroid.coords[0]),-1j*v,h,rng)
      cars+=1
  self.log.append([key,round(g.centroid.x,1),round(g.centroid.y,1),round(g.area),len(guides),len(accepted),sum(len(m)-1 for k,_,m in self.rows if k==key),cars])
 def save(self):
  Path('cache/rows06.json').write_text(json.dumps(self.rows))
  with open('parking.csv','w') as f:
   w=csv.writer(f);w.writerow(['area','east_m','north_m','area_m2','guides','rows','spaces','scenery_cars']);w.writerows(self.log)

def islands(put,fill,areas,paved,C,roads):
 # Only model grass where the map includes an actual traffic island. Clip all vehicle and foot links.
 rng=random.Random(9906)
 border=paved.buffer(1.1)
 for i,(tags,g) in areas.items():
  if tags.get('landuse')!='grass' or not 4<g.area<720 or not border.intersects(g):continue
  masks=roads.geometries.take(roads.query(g))
  bed=g.intersection(C).difference(s.union_all(masks))
  for poly in s.get_parts(bed):
   if poly.area<3 or poly.geom_type!='Polygon':continue
   poly=poly.simplify(.19)
   fill(poly,.134,.132,'688043','Grass',.04)
   pts=list(poly.exterior.coords)
   for x,y in zip(pts,pts[1:]):
    a,b=complex(*x),complex(*y)
    if abs(a-b)<.12:continue
    put('Island curb',(a+b)/2,.088,(abs(a-b)+.06,.176,.19),'bab6a7','Concrete',(b-a)/abs(b-a),CanCollide=False)
   inside=poly.buffer(-.57)
   if inside.is_empty:continue
   x,y,X,Y=inside.bounds
   for _ in range(min(10,int(poly.area/4))):
    q=complex(rng.uniform(x,X),rng.uniform(y,Y))
    if inside.contains(Point(*pair(q))):
     r=rng.uniform(.54,.92)
     put('Dwarf holly',q,.16+r*.38,(r,r,r),rng.choice(['527338','506639','617d42']),'Grass',Shape='Ball',CanCollide=False)

# Capacity reference: UCF 2025-35 campus master plan, Transportation, section 2.3.
# Approximate 31 square meters gross per vehicle. Libra has six levels per the builder.
capacity={'A':1647,'B':1289,'C':1852,'D':1279,'E':696,'F':678,'G':696,'H':1340,'I':1270,'J':1039}
def levels(name,g):
 letter='J' if name=='Libra Garage' else name[-1]
 return 6 if letter=='J' else round(31*capacity[letter]/g.area)

def structure(put,parts,a,b,g,h,count,name):
 from details import kit,pair
 u=(b-a)/abs(b-a);m=(a+b)/2;L=abs(b-a)
 if not g.contains(Point(*pair(m+.52j*u))):u=-u
 p,_,*_=kit(put,parts,m,u)
 def trim(name,x,y,z,w,d,t,c,mat='Concrete'):
  p(name,x,y,z,w,d,t,c,mat,CanCollide=False)
 pitch=h/count
 if name=='Libra Garage':
  # PGAL's brick/concrete bands, fins, open stairs and glazed lift cores.
  bays=max(1,round(L/7.9))
  w=L/bays
  trim('Libra coping',0,-.193,h,L,.52,1.07,'b77e62','Brick')
  trim('Limestone cap',0,-.22,h+1.06,L+.03,.63,.159,'eee3cf')
  for f in range(count):
   z=f*pitch
   trim('Open bay shadow',0,-.21,z+.78,L,.159,pitch-.78,'2c3232')
   trim('Brick band',0,-.271,z,L,.28,.92,'ac7056','Brick')
   trim('Precast band',0,-.392,z+.82,L,.334,.248,'e6dac3')
   trim('Horizontal fin',0,-.46,z+pitch-.26,L,.684,.146,'c6bca9')
   if L>9:
    for j in range(bays):
     trim('Deck light',(j+.5)*w-L/2,-.306,z+pitch-.56,1.11,.042,.066,'e4e6d6','Neon')
  for j in range(bays):
   x=(j+.5)*w-L/2
   trim('Vertical fin',x,-.473,0,.46,.81,h+1.26,'e0d3bf')
   trim('Fin foot',x,-.47,.022,.76,.94,1.13,'bba58d')
  if 7.2<L<10.7:
   lift=m.imag>-660
   for end in (-1,1):trim('Stair column',end*(L/2-.43),-.68,0,.76,.84,h+3.66,'a3624d','Brick')
   for f in range(count+1):
    z=f*pitch
    trim('Stairwell glass' if lift else 'Open stair recess',0,-.57,z+.07,L-1.43,.17,pitch-.07,'396475' if lift else '313232','Glass' if lift else 'Concrete')
    trim('Landing',0,-.67,z+.09,L-1.37,.27,.266,'d6cbbb')
    if lift:
     for dx in (-1,0,1):trim('Glazing post',dx*(L-1.43)/4,-.71,z,.072,.099,pitch,'bcc0ba','Metal')
    else:
     trim('Precast rail',0,-.71,z+1,L-1.37,.33,.46,'e0d9cb')
   from podium import awning
   awning(put,m-.47j*u,u,h+3.83,L+.54,3.45,.82)
  return
 # UCF map images b134, PGF_141 and b131 show paired openings and green awnings.
 letter=name[-1]
 if letter in 'EFG' and name.startswith('Parking Garage'):
  from podium import awning
  terra={'E':'c77758','F':'ba684e','G':'ad5942'}[letter]
  plaster={'E':'eadcb9','F':'e1cbaa','G':'efe1c4'}[letter]
  bays=max(1,round(L/5.62))
  w=L/bays
  trim('Deck plinth',0,-.18,0,L,.19,pitch,'716862')
  trim('Pale coping',0,-.22,h,L,.49,.28,'fff4dc')
  for j in range(bays):
   x=(j+.5)*w-L/2
   warm=j%8 in (2,3,4)
   tint=terra if warm else plaster
   trim('Parking reveal',x,-.306,.21,w*.81,.092,pitch-.51,'232529')
   trim('Stucco bay',x,-.19,pitch,w,.193,h-pitch,tint)
   if w<2.6:continue
   for side in (-1,1):
    xx=x+side*.205*w
    for f in range(1,count):
     z=f*pitch+.82
     trim('Deck surround',xx,-.301,z-.13,.397*w,.10,2.06,'f6efdc' if not warm else 'd58466')
     trim('Paired opening',xx,-.363,z,.347*w,.066,1.82,'262628')
     trim('Deck sill',xx,-.401,z-.092,.383*w,.25,.092,'e1d8c4')
     trim('Upper shadow',xx,-.409,z+1.59,.347*w,.039,.22,'171a1a')
   if j%6==2:
    for f in range(1,count):awning(put,m+u*complex(x,-.97),u,f*pitch+2.54,w*.86,1.23,.52)
   if j%5==0:
    trim('Terracotta pilaster',x-w*.44,-.49,pitch,.77,.59,h-pitch+.58,terra)
    trim('Cast capital',x-w*.44,-.52,h+.56,.96,.77,.23,'f5eedd')
   if j%4==1:
    for f in range(2,count):trim('Inset brick',x,-.317,f*pitch-.41,w*.78,.096,1.02,terra,'Brick')
  if letter=='E' and L>54:
   x=L/2-2.5
   trim('Stair shadow',x,-.79,0,4.22,.18,h+.93,'343638')
   for side in (-1,1):trim('Stair cheek',x+side*2.08,-.894,0,.57,.77,h+1.83,terra)
   for f in range(count):trim('Stair landing',x,-.963,f*pitch+1.21,3.73,.38,.42,'7e8784')
   for k in range(12):trim('Green roof slat',x-2.64+.48*k,-1.11,h+1.76,.18,3.14,.17,'26766a','Metal')
   trim('Green roof fascia',x,-2.64,h+1.67,5.74,.18,.29,'25645e','Metal')
  return
 brick=name in ('Parking Garage H','Parking Garage D','Parking Garage B','Parking Garage A','Parking Garage I','Parking Garage C')
 if name in ('Parking Garage D','Parking Garage A','Parking Garage I','Parking Garage C') and L>8:
  for k in range(round(L/8)):
   x=(k+.5)*L/round(L/8)-L/2
   put('Cast roundel',m+u*complex(x,-.24),h+.92,(.135,.68,.68),'e6ded0','Concrete',1j*u,Shape='Cylinder',CanCollide=False)
  if L>60:
   x=-L/2+4.82
   trim('Stairwell',x,-.86,0,5.16,.21,h+2.11,'343336')
   for side in (-1,1):trim('Stair tower pier',x+side*2.52,-.965,0,.59,.694,h+2.69,'835445','Brick')
   for f in range(count):
    trim('Flight guard',x,-1.08,f*pitch+1.17,4.48,.21,.85,'dedacf')
   trim('Tower fascia',x,-1.01,h+1.79,5.74,.75,1.1,'8f604d','Brick')
   for tier in range(6):trim('Hipped cap',x,-.91,h+2.88+.143*tier,6.02-.56*tier,1.93-.207*tier,.151,'3e4449','Slate')

 trim('Guard',0,0,h,L,.37,1.04,'805747' if brick else 'c2b7a3','Brick' if brick else 'Concrete')
 trim('Coping',0,0,h+1.04,L,.48,.114,'eee8da')
 for f in range(count):
  z=f*pitch
  trim('Shade',0,-.188,z+.71,L,.147,pitch-1.01,'313b40')
  trim('Slab edge',0,-.269,z+.085,L,.41,.64,'c8c1b2')
  if brick:trim('Brick panel',0,-.461,z+.174,L,.14,1.15,'825746','Brick')
  trim('Soffit return',0,-.365,z+pitch-.21,L,.47,.185,'bab3a5')
  trim('Bright edge',0,-.39,z+.701,L,.21,.091,'e9decd')
  for offset in [1.05,1.35]:trim('Cable',0,-.302,z+offset,L,.04,.038,'949994','Metal')
 if name=='Parking Garage H':
  trim('Ground limestone course',0,-.58,2.53,L,.28,.84,'e2d3b5')
  for x0 in range(max(1,round(L/8))):
   x=(x0+.5)*L/max(1,round(L/8))-L/2
   trim('Brick pilaster',x,-.54,0,.76,.48,h+1.05,'975f48','Brick')
   trim('Base block',x,-.56,.14,.91,.56,.87,'e0ceb1')
  corners=(-181+352j,-157+269j,-38+303j,-63+387j)
  if L>19:
   for end in (-1,1):
    corner=m+u*(end*L/2)
    if min(abs(corner-q) for q in corners)>2:continue
    x=end*(L/2-2.45)
    if end==1:
     for k in range(5):
      span=6.65-k*1.26
      trim('Hipped stair cap',x+end*.71,1.74,h+5.34+.19*k,span,span,.205,'414746','Slate')
    trim('Garage stair landing',x,-.91,h+.28,4.63,.99,.84,'c9b8a0')
    for dx in (-1.95,1.95):
     trim('Brick stair jamb',x+dx,-.95,0,.68,.91,h+4.75,'955941','Brick')
     trim('Pier band',x+dx,-.95,2.41,.77,1.03,.82,'dfcdb4')
    trim('High lintel',x,-.96,h+4.15,4.67,1.04,.97,'88543f','Brick')
    trim('Stair roof',x,-.99,h+5.12,4.93,1.41,.23,'4f5050','Metal')
  return
 n=max(1,round(L/7.4))
 for j in range(n):
  x=(j+.5)*L/n-L/2
  p('Column',x,-.27,0,.57,.58,h+.99,'b1a792','Concrete')
  if j%3==0:
   trim('Parapet pier',x,-.55,0,.88,.45,h+1.31,'d8d3c7')
   trim('Pier cap',x,-.56,h+1.3,1.01,.57,.12,'ece9df')
  trim('Pad',x,-.28,.02,.79,.76,.66,'988e7f')
  for f in range(count):
   trim('Garage beam',x,-.319,f*pitch+pitch-.36,.47,.36,.32,'d6d0c1')
  if j%3==0:
   for f in range(count):
    trim('Fixture',x+min(1.67,L/n*.27),-.285,f*pitch+pitch-.59,1.25,.041,.081,'ebebcf','Neon')

def garage_d_refuge(put,fill,rows):
 # Local x extends the mapped zebra crossing into the parking court.
 # The two small planting pockets and hatched aisle follow the aerial study.
 o=241.8+263.6j
 u=(2.4-2.9j)/abs(2.4-2.9j)
 def point(x,y):return o+u*complex(x,y)
 def line(name,a,b,w,h,color):
  put(name,(a+b)/2,h,(abs(b-a),.023,w),color,'SmoothPlastic',(b-a)/abs(b-a),CanCollide=False)
 clear=Polygon([pair(point(x,y)) for x,y in [(-.13,-2.69),(7.51,-2.69),(7.51,-.35),(2.64,-.35),(2.64,2.78),(-.13,2.78)]])
 for _,h,row in rows:
  if h>.1:continue
  for a,b in zip(row,row[1:]):
   cell=Polygon([a[:2],a[2:],b[2:],b[:2]])
   assert not cell.intersects(clear),'Garage D refuge overlaps a bay'
 put('Refuge paving',point(1.16,0),.052,(2.56,.077,2.28),'d5cdba','Concrete',u)
 for end in (.24,2.13):
  put('Textured strip',point(end,0),.105,(.38,.026,2.14),'b67d66','Concrete',u,CanCollide=False)
  for k in range(7):
   line('Raised rib',point(end-.147,(k-3)*.301),point(end+.147,(k-3)*.301),.035,.127,'dda48a')
 for side in (-1,1):
  bed=[point(x,y*side) for x,y in [(.08,1.19),(2.39,1.19),(2.39,2.57),(1.33,2.57),(.65,2.34),(.23,1.92)]]
  fill(Polygon([pair(v) for v in bed]),.14,.13,'846d55','Ground',.03)
  for a,b in zip(bed,bed[1:]+bed[:1]):
   put('Refuge curb',(a+b)/2,.099,(abs(b-a)+.045,.179,.142),'c6c0b2','Concrete',(b-a)/abs(b-a),CanCollide=False)
  for k in range(3):
   put('Refuge shrub',point(.76+.57*k,side*(1.62+.17*k)),.332,(.63,.48,.62),'62754a','Grass',u,Shape='Ball',CanCollide=False)
 # Paint inside the gap between the two existing parking rows.
 for y in (-2.45,-.56):line('Access border',point(2.61,y),point(7.4,y),.094,.043,'f3eddc')
 for k in range(6):
  x=2.64+k*.72
  line('Access hatch',point(x,-2.45),point(x+1.12,-.56),.097,.043,'f3eddc')
