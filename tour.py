from validate import *
C=areas["a2318457"][1]
from heapq import heappush,heappop
import math
xy={}
for w in paths:
 xy.update(zip(w[3],local(s.from_wkt(w[2])).coords))
import mensa_walk
for node,offset in (mensa_walk.walk | mensa_walk.outside).items():
 if node in xy:
  p=mensa_walk.E+mensa_walk.A*offset
  xy[node]=(p.real,p.imag)
for node,p in mensa_walk.east_walk.items():
 xy[node]=(p.real,p.imag)
# The west Cypress Dome area polygon also appears as a pedestrian loop.
# Its edge runs along the railing, with both plaza approaches meeting the
# arch piers. Keep its five outside vertices on the usable part of the
# deck. The two centreline endpoints and the through path remain mapped.
landing=complex(*xy[3420088119])
flight=complex(*xy[3136971993])-landing
towards=flight/abs(flight)
for node in (3420088118,3420036604,3420036356,3420036593,3420088131):
 v=(complex(*xy[node])-landing)/towards
 along=-1.57 if v.real<1 else min(v.real,abs(flight))
 offset=math.copysign(1.45 if v.real<1 else 1.81,v.imag)
 p=landing+towards*complex(along,offset)
 xy[node]=(p.real,p.imag)
# The outer edge of the dining terrace has a timber rail. Retain the
# inner pedestrian line and the north deck junction, and shift only the
# six shared plaza outline vertices to the walkable side of that edge.
outer_arc=(3420036604,3420036355,3420036389,3420036388,3420036387,3420036386,3420088125,3420088120)
curve=[complex(*xy[n]) for n in outer_arc]
for j,node in enumerate(outer_arc[1:-1],1):
 tangent=curve[j+1]-curve[j-1]
 # The final point turns away from the railing toward the deck centre.
 offset=1.91 if node==3420088125 else .99
 p=curve[j]-offset*1j*tangent/abs(tangent)
 xy[node]=(p.real,p.imag)
solid=s.union_all([g for i,(t,g) in B.items() if C.covers(g.centroid) and t["building"]!="roof"])
s.prepare(solid)
# Retain the Washington Center envelope for plaza exclusions but let its
# two mapped covered paths through. Clearance still checks the actual walls.
import washington
blocked=solid.buffer(-.2).difference(washington.passage())
s.prepare(blocked)
boundary=C.buffer(8)
s.prepare(boundary)
for n in list(adj):
 for m in list(adj[n]):
  if not boundary.covers(Point(xy[n])) or blocked.intersects(s.LineString([xy[n],xy[m]])):
   adj[n].discard(m);adj[m].discard(n)
# The south return walk and the west lobby steps meet on one paved
# landing in the Union aerial. Join the two outer walk nodes clear of
# the brick jamb and the rails, before regular edge subdivision.
a,b=3420036610,14212981850
assert adj[a] and adj[b] and not blocked.intersects(s.LineString([xy[a],xy[b]]))
adj[a].add(b)
adj[b].add(a)
index=-10
for n in list(adj):
 for m in list(adj[n]):
  if m<n or m<0:continue
  steps=math.ceil(math.dist(xy[n],xy[m])/7)
  if steps<=1:continue
  adj[n].remove(m);adj[m].remove(n);prev=n
  for j in range(1,steps):
   xy[index]=tuple(a+(b-a)*j/steps for a,b in zip(xy[n],xy[m]))
   adj[prev].add(index);adj[index].add(prev);prev=index;index-=1
  adj[m].add(prev);adj[prev].add(m)
seed=-1;xy[seed]=(356,507);m=min(adj[1701655570],key=lambda n:math.dist(xy[n],xy[seed]));adj[seed].add(m);adj[m].add(seed)
from clearance import Clearance
checker=Clearance()
# Connect open pedestrian surface to the footway network. No guessed road crossings.
import knights_plaza
# A through-route goes around the low step and the lawn furniture. The stage
# is still freely approachable from the west lawn, outside the through paths.
stage=areas['a2852261288'][1].centroid.buffer(knights_plaza.stage_radius+.65)
islands=[knights_plaza.transform(g) for g in knights_plaza.furniture()]
plaza=areas['a677132960'][1].difference(solid).difference(s.union_all([stage,*islands]))
inside=plaza.buffer(-.76)
existing=[n for n in xy if adj.get(n) and plaza.covers(Point(xy[n]))]
grid={}
for x in range(152,281,4):
 for y in range(475,564,4):
  if not inside.covers(Point(x,y)):continue
  grid[x,y]=index
  xy[index]=(x,y)
  index-=1
for (x,y),n in grid.items():
 nearby=[grid[x+dx,y+dy] for dx,dy in [(4,0),(0,4),(4,4),(4,-4)] if (x+dx,y+dy) in grid]
 for m in nearby+[v for v in existing if math.dist(xy[n],xy[v])<5.8]:
  if plaza.covers(s.LineString([xy[n],xy[m]])):
   adj[n].add(m);adj[m].add(n)
# Center the mapped East Plaza path on the usable portion of the sidewalk,
# clear of the door swings, projecting signs, and parcel lockers.
from residence import O,U
for n,v in xy.items():
 r=(complex(*v)-O)/U
 if -55<r.real<46 and abs(r.imag-(46.94-r.real*.019))<.45:
  q=O+U*complex(r.real,48.98-.0204*r.real)
  xy[n]=(q.real,q.imag)
# Connect the north library arrival to the Washington plaza across the
# paved gap between the west landing and w1562070200. Stay outside
# the stainless handrail on the north approach.
def plaza_node(at):
 n=min((v for v in xy if adj.get(v)),key=lambda v:abs(complex(*xy[v])-at))
 assert abs(complex(*xy[n])-at)<.32,at
 return n
a=plaza_node(-110.00-109.04j)
b=plaza_node(-112.70-99.50j)
line=s.LineString([xy[a],xy[b]])
assert not blocked.intersects(line) and not checker.check([line],.56)[0]
prev=a
for fraction in (.25,.5,.75):
 xy[index]=line.interpolate(fraction,normalized=True).coords[0]
 adj[prev].add(index)
 adj[index].add(prev)
 prev=index
 index-=1
adj[prev].add(b)
adj[b].add(prev)
original=set(xy)
# Refine only path segments close to structures for the clearance pass.
pairs=[(a,b) for a in adj for b in adj[a] if a<b]
near,_=checker.check([s.LineString([xy[a],xy[b]]) for a,b in pairs],.68)
for j in sorted(near):
 a,b=pairs[j]
 steps=math.ceil(math.dist(xy[a],xy[b])/.75)
 if steps<2:continue
 adj[a].remove(b);adj[b].remove(a);prev=a
 for k in range(1,steps):
  xy[index]=tuple(x+(y-x)*k/steps for x,y in zip(xy[a],xy[b]))
  adj[index].add(prev);adj[prev].add(index);prev=index;index-=1
 adj[prev].add(b);adj[b].add(prev)
checker.adjust(xy,adj,[seed])
edges=[(a,b) for a in adj for b in adj[a] if a<b]
rejected,counts=checker.check([s.LineString([xy[a],xy[b]]) for a,b in edges],.52)
for idx in rejected:
 a,b=edges[idx]
 adj[a].discard(b)
 adj[b].discard(a)
print("blocked segments",len(rejected))
seen={seed};stack=[seed]
while stack:
 for n in adj[stack.pop()]-seen:
  seen.add(n);stack.append(n)
all_roofs=s.union_all([g for i,(t,g) in B.items() if C.covers(g.centroid)])
safe=[n for n in seen if n in original and all_roofs.distance(Point(xy[n]))>1.6]
def route(a,b):
 q=[(0,a,None)];prev={}
 while q:
  d,n,p=heappop(q)
  if n in prev:continue
  prev[n]=p
  if n==b:
   res=[]
   while n:
    res.append(xy[n]);n=prev[n]
   return d,res[::-1]
  for m in adj[n]:
   if m not in prev:heappush(q,(d+math.dist(xy[n],xy[m]),m,n))
 raise ValueError(b)
def vec(p):return '{'+str(round(p[0]*3.57,1))+','+str(round(-p[1]*3.57,1))+'}'
nodes=sorted(seen)
ids={n:i+1 for i,n in enumerate(nodes)}
import grades
grades.load()
from union_gardens import terrace_level
def walk_height(p):
 # Only the recessed terrace drops below the main pedestrian pad here.
 return grades.height(*p)+min(0.,terrace_level(complex(*p)))
net=['%s,%s,%s,'%(round(xy[n][0]*3.57,1),round(-xy[n][1]*3.57,1),round(walk_height(xy[n])*3.57,3))+','.join(str(ids[m]) for m in sorted(adj[n])) for n in nodes]
Path("src/Network.luau").write_text("return [=[\n"+"\n".join(net)+"\n]=]")
stops=[]
log=[]
safeCoords=s.points([xy[n] for n in safe])
# Alternate walking arrivals are existing doorways. Keep the primary visit
# point for teleport and camera framing. Restrict choices to public entries.
approach_doors={
 'a315870026':[('East Plaza entrance',(328.47,523.41))],
 'a308490528':[('North terrace',(-25.18,25.59)),('West lobby',(-74.59,30.84)),('Southwest entrance',(-105.13,-25.39))],
 'a308490448':[('West terrace',(-229.75,31.33))],
 'a308490548':[('Pond entrance',(-160.21,-208.89))]
}
def alternatives(area,frames,inside):
 result=[]
 for label,location in approach_doors.get(area,[]):
  door=min(frames,key=lambda p:math.dist(p,location))
  assert math.dist(door,location)<.09,(area,label,door)
  for n in sorted(seen,key=lambda n:math.dist(xy[n],door)):
   distance=math.dist(xy[n],door)
   if distance<2:continue
   if distance>7:raise ValueError((area,label,'No clear approach'))
   origin=xy[n]
   end=tuple(a+(b-a)*1.2/distance for a,b in zip(door,origin))
   line=s.LineString([origin,end])
   if inside.contains(Point(origin)) or checker.check([line],.54)[0]:continue
   result.append('{name='+json.dumps(label)+',point='+vec(origin)+',target='+vec(door)+
                 ',entry=true,ground='+str(round(walk_height(origin)*3.57,3))+',vertex='+str(ids[n])+'}')
   break
 return ',approaches={'+','.join(result)+'}' if result else ''

def stop(name,goal,g,area=None,store=None,entry_focus=None):
 p=xy[goal]
 lon,lat=proj.transform(*p,direction="INVERSE")
 elevation=round(float(next(dem.sample([toDEM.transform(lon,lat)]))[0]),1)
 assert 0<elevation<100
 t=g.representative_point()
 look=(t.x,t.y)
 entry=''
 if store:
  look=store.coords[0]
  entry=',entry=true,retail=true'
 if area and (model:=Path('world/Buildings/'+area+'.model.json')).exists():
  frames=[obj['Properties']['CFrame'] for obj in json.loads(model.read_text())['Children'] if obj['Name']=='Sliding entry']
  if frames:
   focus_point=entry_focus if entry_focus is not None else p
   look=min(((a[0]/3.57,-a[2]/3.57) for a in frames),key=lambda q:math.dist(focus_point,q))
   if entry_focus is not None:assert math.dist(look,entry_focus)<.01,(name,look)
   # Use the same recessed west wall as the modeled Honors facade.
   inside=g.difference(s.box(-260,24,-234,30.1)) if area=='a308490448' else g
   rings=[list(r.coords)[:-1] for poly in s.get_parts(inside.buffer(-.32)) for r in s.get_rings(poly)]
   assert rings and not inside.buffer(-.32).contains(Point(p)),name
   entry=',entry=true,rings={'+','.join('{'+','.join(map(vec,r))+'}' for r in rings)+'}'
   entry+=alternatives(area,[(a[0]/3.57,-a[2]/3.57) for a in frames],inside)
 stops.append('{name='+json.dumps(name,ensure_ascii=False)+',point='+vec(p)+',target='+vec(look)+entry+',ground='+str(round(grades.height(*p)*3.57,3))+',elevation='+str(elevation)+',node='+str(ids[goal])+'}')
 log.append([len(stops),name,*p,round(g.distance(Point(p)),2),elevation])
last=None
for k in '132 137 50 135 memorymall 40 91 95 52 2 360 1 88'.split():
 _,name,i,*_=next(r for r in audit if r[0]==k)
 g=areas[i][1]
 if k=='135':name='Bounce House'
 targets2=[p for n,p,t in doors if g.boundary.distance(p)<1.2]
 entry_focus=None
 focus=s.MultiPoint(targets2) if targets2 else g
 goal=safe[(s.distance(focus,safeCoords)+.02*s.distance(g.centroid,safeCoords)).argmin()]
 if k=='50':
  # Leave a camera setback beyond the arena canopy, with clear line to the doorway.
  q=complex(*targets2[0].coords[0])
  def aisle(n):
   p=complex(*xy[n]);v=(p-q)/abs(p-q)
   segment=s.LineString([xy[n],((q+1.52*v).real,(q+1.52*v).imag)])
   return plaza.covers(segment) and not checker.check([segment],.58)[0]
  goal=min((n for n in safe if 5.5<abs(complex(*xy[n])-q)<11 and aisle(n)),key=lambda n:abs(complex(*xy[n])-q+complex(2,6)))
 if k=='95':
  # The garden door faces the east approach from Aquarius Agora Drive.
  # Retain the west path and check both doorways against the actual shell.
  west=min(targets2,key=lambda d:d.x)
  east=max(targets2,key=lambda d:d.x)
  assert not checker.check([s.LineString([(-242.3,31.33),(west.x-1,west.y)])],.5)[0]
  pool=[n for n in seen if -211.6<xy[n][0]<-207 and abs(xy[n][1]-east.y)<.36]
  goal=min(pool,key=lambda n:abs(xy[n][0]+209.7))
  assert not checker.check([s.LineString([xy[goal],(east.x+1,east.y)])],.5)[0]
  entry_focus=east.coords[0]
 if k=='52':
  # Face the round window over the public atrium entrance on the library
  # walk. The closest outer node to any door was a side door at the café.
  from student_union import U as union_axis
  door=next(p for n,p,t in doors if n==3095577369)
  q=complex(*door.coords[0])
  entry_focus=door.coords[0]
  desired=q-14.7j*union_axis
  direct=[]
  for n in seen:
   p=complex(*xy[n])
   delta=(p-q)/union_axis
   if not (-20.9<delta.imag< -7.21 and abs(delta.real)<1.82):continue
   line=s.LineString([xy[n],((q-1.65j*union_axis).real,(q-1.65j*union_axis).imag)])
   if line.intersects(solid) or checker.check([line],.55)[0]:continue
   direct.append(n)
  assert direct,'no unobstructed Union arrival on the library walk'
  goal=min(direct,key=lambda n:abs(complex(*xy[n])-desired))
 if k=='137':goal=min(safe,key=lambda n:math.dist(xy[n],(151,527)))
 if k=='132':goal=seed
 d,line=route(last or goal,goal)
 spot=(356,507) if k=='132' else xy[goal]
 print(name,round(d),spot,round(g.distance(Point(spot)),2))
 stop(name,goal,g,i,entry_focus=entry_focus)
 last=goal
for name,i,g in sorted((t['name'],i,g) for i,(t,g) in B.items() if t.get('name') and C.covers(g.centroid) and i not in [r[2] for r in audit] and g.area>220 and t.get('building')!='roof'):
 focus=[p for n,p,t in doors if g.boundary.distance(p)<1.2]
 goal=safe[(s.distance(s.MultiPoint(focus) if focus else g,safeCoords)+.04*s.distance(g.centroid,safeCoords)).argmin()]
 # The recovered Garage E sidewalk ends 24 m short of Wayne Densch.
 # Do not present the dead end as an arrival at the sports center.
 if i=='a315870044' and g.distance(Point(xy[goal]))>12:continue
 if i==washington.key:
  # Approach the mural from the paved plaza rather than the service side.
  q=washington.world(92.3+7.4j)
  goal=min(safe,key=lambda n:abs(complex(*xy[n])-q))
 if g.distance(Point(xy[goal]))<25 and g.centroid.y>-1100:stop(name,goal,g)
from plaza import tenants
tower=B['a315870026'][1]
for door,label in tenants(tower).items():
 q=door.coords[0]
 for n in sorted(safe,key=lambda n:math.dist(q,xy[n])):
  delta=complex(*xy[n])-complex(*q)
  if abs(delta)>18:raise RuntimeError('No clear storefront approach '+label)
  if abs(delta)<2.4:continue
  end=complex(*q)+delta/abs(delta)*1.1
  line=s.LineString([xy[n],(end.real,end.imag)])
  if line.intersects(solid) or checker.check([line],.52)[0]:continue
  stop(label+' • East Plaza',n,tower,store=door)
  break
from memory_mall import world as mall_point
approach=mall_point(.58,-10.44)
goal=min(safe,key=lambda n:abs(complex(*xy[n])-approach))
assert abs(complex(*xy[goal])-approach)<4,xy[goal]
stop('Veterans Commemorative Site',goal,places['w833799129'][1])
save('destinations.csv','number name east_m north_m gap_m USGS_m',log)
roads=[]
for i,t,w,*_ in data:
 if t.get('highway') not in ('primary','secondary','tertiary','unclassified','residential') or not i.startswith('w'):continue
 for line in s.get_parts(local(s.from_wkt(w)).intersection(C).simplify(8)):
  for a,b in zip(line.coords,line.coords[1:]):
   if math.dist(a,b)>13:roads.append('{%d,%d,%d,%d}'%(a[0],-a[1],b[0],-b[1]))
tiles=[]
for i,(t,g) in B.items():
 if C.covers(g.centroid) and g.area>180:
  a,b,c,*_=g.minimum_rotated_rectangle.exterior.coords
  tiles.append('{'+','.join(str(round(v)) for v in [g.centroid.x,-g.centroid.y,math.dist(a,b),math.dist(b,c),math.degrees(math.atan2(a[1]-b[1],b[0]-a[0]))])+'}')
Path('src/Tour.luau').write_text('return {stops={'+',\n'.join(stops)+ '},roads={'+','.join(roads)+'},tiles={'+','.join(tiles)+'}}')
