"""The Mensa Lane court, facing Tower III. See references/mensa-lane.json.

The garden boundaries, central tree, four radial footways and irregular
ring use the local map extract. The open trellis and furnishing groups use
relative positions from site photographs and oblique aerial comparisons.
All fittings, planting and hardscape dimensions remain approximate.
"""
from math import pi,sin,cos,radians,hypot
from random import Random
import shapely as S
import numpy as np
from commons_geometry import Site,xy,polar
from metric_surfaces import Overlay
from tower_shell import O,U,loc,transform
import florida
from plaza_landscape import tuft,lamp

hub=-.28-45.35j
ivory='e7dcc9'
cap='e5e0d6'
bronze='403e38'
shade='338e7a'
sea='428f7e'
dark='276758'
post='368e79'
soil='65503a'
pale='e4dac8'
paver='c3b6a3'
ash='a49a85'
def managed(p):
 q=loc(p)
 return (-44.5<q.imag<4.4 and abs(q.real)<27.2) or (-55.67<q.imag<=-44.5 and abs(q.real)<26) or (-44.9<q.imag<17 and 42<q.real<49)
def lawn_region():
 return S.Polygon([(-27.889,-43.32),(-26.809,4.431),(-5.253,4.568),(-5.435,-.185),(5.699,-.185),(5.934,4.515),(26.951,4.947),(26.251,-43.474)])
def side_gardens(areas):
 return [max(S.get_parts(transform(areas['a299770'+i][1],False)),key=lambda g:g.area) for i in ('1656','1658','1660','1664')]

def e(p):return S.Point(*xy(p))
def blade(t,x,y,z,a,d,rise,finish):
 # A sloping, faceted canvas fan. Each half facet is a right triangle.
 # For WedgePart the vertical end of the triangle is at positive local Z.
 v=polar(a);w=pi/8
 center=complex(x,y)+v*d*cos(w)
 for sign in (-1,1):
  corner=complex(x,y)+d*v*polar(sign*w)
  run=abs(center-complex(x,y))
  axis=t.u*v
  span=hypot(run,rise)
  up=np.array([-axis.real*run/span,rise/span,axis.imag*run/span])
  back=(center-corner)*t.u/abs(center-corner)
  along=np.array([back.real,0,-back.imag])
  normal=np.cross(up,along)
  matrix=np.stack((normal,up,along),axis=1)
  assert abs(np.linalg.det(matrix)-1)<1e-6
  t.add('Canvas panel',(corner.real+x)*.5,(corner.imag+y)*.5,z+rise*.5,
        (.029,span,d*sin(w)+.012),finish,'Fabric',rot=matrix.ravel().tolist(),cls='WedgePart')
 t.box('Canvas hem',*xy(center),z-.095,2*d*sin(w)+.021,.039,.104,finish,'Fabric',axis=v*1j)
 p=complex(x,y)+d*v*polar(w)
 t.rod('Seam',(x,y,z+rise+.014),(*xy(p),z+.017),.024,'aed1b6' if finish[0] in '2345' else 'e8e4d4','Fabric')
 t.rod('Canopy rib',(x,y,z+rise-.049),(*xy(p),z-.042),.03,bronze)
 t.rod('Tilt strut',(x,y,z-.118),(*xy(complex(x,y)+(p-complex(x,y))*.421),z+.579*rise-.039),.022,bronze)

def shade_table(t,color):
 # Fixed pedestal, four curved stools and an eight-panel outdoor umbrella.
 t.cylinder('Table pad',0,0,.12,.566,.075,'806c53')
 t.cylinder('Table socket',0,0,.183,.221,.595,bronze,solid=True)
 t.cylinder('Rim',0,0,.786,1.269,.086,'353d36',solid=True)
 t.cylinder('Enamel top',0,0,.865,1.251,.031,'6b756b','Metal')
 t.cylinder('Collar',0,0,.878,.153,.045,'b6bdb3')
 if color:t.cylinder('Parasol pole',0,0,.884,.053,2.174,'afa996')
 if color:t.cylinder('Canopy hub',0,0,2.209,.13,.182,bronze)
 for i in range(4):
  p=t.child(0,0,polar(i*pi*.5))
  p.rod('Pedestal leg',(0,0,.231),(0,-1.024,.231),.092,bronze,'Metal',False,.077)
  p.cylinder('Seat riser',0,-.988,.132,.094,.389,'373d3b')
  # The Seat faces toward the table along local +y.
  p.box('Garden seat',0,-1.016,.492,.612,.423,.091,'435449','Metal',solid=True,cls='Seat')
  p.box('Rounded rim',0,-1.221,.479,.612,.039,.097,'354639','Metal')
  for j in range(-5,6):
   p.box('Seat slot',j*.052,-1.018,.58,.023,.314,.016,'303a33','Metal',CastShadow=False)
  for k in (-1,1):
   p.box('Rim support',k*.203,-1.022,.438,.031,.348,.059,bronze,'Metal')
 if not color:return
 for i in range(8):blade(t,0,0,2.367,i*pi/4,1.863,.601,color)
 t.cylinder('Finial socket',0,0,2.948,.189,.089,'405946')
 t.ball('Finial',0,0,3.067,.131,.131,.142,'626b57','Metal')

def trellis(t,r,start,end):
 # The beams of each arc follow the seat wall. Cross pieces run radially
 # with daylight between members. The paired uprights sit on cast blocks.
 a0,a1=map(radians,(start,end))
 d=a1-a0;n=round(r*d/.72)
 def line(name,z,r0,w,h,c,m='Concrete',solid=False):
  t.ring(name,0,0,z,r0,w,h,c,m,n=n,start=a0,end=a1,solid=solid)
 line('Seat footing',.061,r,.601,.139,'aa8f7c')
 line('Seat wall',.159,r,.473,.351,'b98e7a','Brick',True)
 line('Limestone band',.46,r,.508,.055,'d9c6b1')
 line('Precast cap',.504,r,.582,.097,cap)
 for j in range(n-1):
  a=a0+(j+1)*d/n
  v=polar(a)
  t.box('Coping joint',*xy(r*v),.587,.576,.021,.016,'a99e8e',axis=v,CastShadow=False)
 for k in (-1,1):
  rr=r+k*.778
  line('Canopy girder',3.026,rr,.125,.221,dark,'Metal')
  line('Girder edge',3.223,rr,.137,.055,sea,'Metal')
 line('Spine',3.019,r,.191,.202,'277365','Metal')
 for j in range(4):
  a=a0+.043+(d-.086)*j/3
  v=polar(a)
  q=t.child(*xy(v*r),axis=v*1j)
  q.box('Post base',0,0,.594,.861,.564,.196,ivory)
  q.box('Seat return',0,0,.761,.917,.603,.074,'eee9db')
  for k in (-1,1):
   x=k*.241
   q.box('Shade base plate',x,0,.835,.283,.277,.041,'21594f','Metal')
   q.box('Shade support',x,0,.861,.123,.137,2.221,post,'Metal',solid=True)
   for dx in (-.098,.098):
    for dy in (-.094,.094):q.cylinder('Base bolt',x+dx,dy,.875,.031,.033,'918c7d')
   q.box('Support neck',x,0,2.811,.171,.177,.252,sea,'Metal')
   q.box('Cap plate',x,0,2.991,.227,.363,.066,'26695e','Metal')
   for side in (-1,1):
    q.rod('Cantilever',(x,0,2.799),(x,.789*side,3.099),.047,shade,'Metal',False,.087)
  q.box('Shade crossbar',0,0,3.015,.754,1.941,.167,shade,'Metal')
 pieces=round((r+.238)*d/.305)
 for k in range(pieces+1):
  a=a0+k*d/pieces
  v=polar(a)
  t.box('Open rafter',*xy(r*v),3.237,2.077,.081,.147,'398f7d' if k%4 else '439483','Metal',axis=v)
  for s in (-1,1):
   t.box('Rafter end',*xy((r+s*1.042)*v),3.217,.042,.103,.186,'529f8d','Metal',axis=v)

def site_paths(data,local):
 ids=['w157935031','w157935033','w157935035','w157935036','w479401353',
      'w208579790','w479401354','w479401355','w479401357','w1416775265',
      'w1416775266','w1416798655','w157935030','n13725903383','w1416775255','w479401356','w479401358','w1416775259','w1416775256','w1005465952','w1416775260','w1416775261','w304987983']
 found={i:transform(local(S.from_wkt(w)),False) for i,t,w,*_ in data if i in ids}
 assert set(found)==set(ids),set(ids)-set(found)
 from mensa_walk import register
 return register(found)
def sweep(path,width):
 return path.buffer(width*.5,quad_segs=5,cap_style='flat',join_style='round')
def pad():
 return S.Polygon([(-5.06,-.117),(5.274,-.117),(5.228,-1.822),(6.417,-3.143),(6.613,-5.066),(4.611,-6.716),
   (3.811,-8.614),(-4.31,-8.614),(-5.041,-6.738),(-6.518,-5.223),(-6.616,-3.28),(-5.04,-1.951)])

picnics=[
 (-5.919,-37.529,.235,'298e7a'),(6.516,-38.049,.054,'3a947e'),
 (12.781,-3.651,.321,'e4e5d9'),(17.294,-2.973,-.531,'439689'),(15.879,-7.195,.036,'f1eee1')]
def surfaces(s,areas,paths,layer,fill):
 north,south,east,center=side_gardens(areas)
 q=paths['n13725903383']
 loop=paths['w479401353']
 assert loop.is_ring and center.contains(q) and abs(complex(*loop.centroid.coords[0])-hub)<.04
 assert S.Polygon(loop).contains(center)
 def strip(key,w):return sweep(paths['w'+key],w)
 front=strip('157935033',4.163)
 # An outer cap slightly wider than the mapped footway allows clearance
 # between the central planting wall and the two smaller pergola arcs.
 ring=S.Polygon(loop).buffer(1.819,quad_segs=7)
 stone=S.union_all([ring,front,pad(),strip('157935031',3.044),strip('157935035',3.034).intersection(S.box(-44.42,-47,0,-42)),strip('157935036',3.349)])
 terraces=[e(complex(x,y)).buffer(2.386,quad_segs=9) for x,y,*_ in picnics]
 dining=S.union_all(terraces[2:]).convex_hull
 walk=S.LineString([(1.662,-5.379),(7.353,-5.431),(12.164,-5.198)]).buffer(1.557,quad_segs=7)
 doorwalk=S.LineString([(-10.75,4.741),(-10.93,-1.826),(-8.806,-4.481),(-4.167,-4.486)]).buffer(1.347,quad_segs=6)
 patio=S.union_all([*terraces[:2],dining,walk,doorwalk])
 for start,dest in [((-1.31,-38.02),(-6.257,-37.778)),((1.211,-38.226),(5.464,-38.046))]:
  patio=patio.union(S.LineString([start,dest]).buffer(1.213))
 stone=stone.union(patio)
 stone=stone.difference(center.buffer(.195))
 seam=S.union_all([front.boundary.buffer(.108),ring.boundary.buffer(.149),dining.boundary.buffer(.123),center.boundary.buffer(.443)])
 seam=seam.intersection(stone).difference(pad())
 # Open the paving border where paths meet.
 cuts=[(-.181,-36.466,4.514,11.981),(-1.082,-54.433,3.631,4.729),(9.232,-45.276,3.261,3.312),(-9.437,-45.343,3.263,3.54),
       (5.215,-5.071,12.984,3.417),(-6.72,-4.499,11.208,2.911),(5.486,-37.946,5,3.16),(-5.677,-37.7,5.05,3.423)]
 for x,y,w,d in cuts:seam=seam.difference(S.box(x-w*.5,y-d*.5,x+w*.5,y+d*.5))
 # The unobstructed lawn infills follow the two mapped garden polygons.
 yard=lawn_region()
 turf=yard.union(S.box(-28.47,-64.964,20.165,-43.22)).difference(north.union(south)).difference(east)
 from mensa import road_shape
 street=road_shape(paths['w157935030'])[1].buffer(.08)
 turf=turf.difference(stone.union(center).union(street).union(strip('208579790',2.961)).union(strip('479401354',2.61)))
 turf=turf.buffer(-.052).buffer(.052)
 bed=S.union_all([north,south,east,center]).difference(stone).difference(street)
 bed=bed.difference(strip('208579790',2.832).union(strip('479401354',2.409))).buffer(-.032).buffer(.032)
 def face(poly,z,color,mat):
  poly=S.set_precision(poly,.002).simplify(.034)
  for p in S.get_parts(S.make_valid(poly)):
   if p.geom_type=='Polygon' and p.area>.007:fill(transform(p),z,.082,color,mat,.021)
 assert not turf.intersects(street.buffer(-.037))
 assert not bed.intersects(street.buffer(-.037))
 face(turf,.082,'719642','Grass')
 # The mapped east planting area also includes open turf. Keep the mulch
 # within the islands seen in the April views across the service road.
 mulched=east.intersection(S.union_all([S.Point(x,y).buffer(r) for x,y,r in [(3.848,-60.415,1.03),(13.888,-49.241,1.03),(33.9,-49.391,1.688),(17.603,-53.353,1.24)]]))
 eastgreen=bed.intersection(east).difference(mulched)
 bed=bed.difference(east).union(mulched.intersection(bed))
 face(eastgreen,.085,'67924e','Grass')
 turf=turf.union(eastgreen)
 face(bed,.102,soil,'Ground')
 face(stone,.124,'ccbfa9','Pavement')
 face(seam,.133,'937565','Pavement')
 tiles=S.union_all([dining,*terraces[:2],ring]).intersection(stone).difference(seam)
 layer.add('Welcome walk',stone.difference(seam).difference(tiles).simplify(.016),.133,'Pavers',2.376,'f1eada')
 layer.add('Courtyard field',tiles.simplify(.017),.135,'Herringbone',2.589,'dac9b6',pi/4)
 layer.add('Coping inlay',seam.simplify(.019),.142,'Pavers',1.962,'a19279')
 layer.add('Garden lawns',turf.simplify(.049),.095,'Turf',2.117,'bdd197')
 # Split the concrete walk into human-scale poured slabs.
 for i in range(10):
  y=-9.42-i*2.347;x=.00733*y
  s.box('Paving joint',x,y,.128,3.895,.019,.017,'978b7b','Pavement',axis=polar(-.0073),CastShadow=False)
 for x,y,a,color in picnics:shade_table(s.child(x,y,polar(a)),color)
 return bed,turf,stone

def crown_border(s,center):
 # Follow the mapped circumference rather than replacing the survey with
 # a perfect circle. The top wall is low enough to see the ferns behind it.
 for a,b in zip(center.exterior.coords,center.exterior.coords[1:]):
  a,b=complex(*a),complex(*b)
  u=(b-a)/abs(b-a);q=s.child(*xy((a+b)*.5),axis=u)
  q.box('Tree ring',0,0,.032,abs(b-a)+.081,.318,.412,'b89076','Brick',solid=True)
  q.box('Buff cap',0,0,.437,abs(b-a)+.117,.392,.094,'e5d7bf')
  q.box('Coping joint',-.5*abs(b-a),0,.524,.022,.387,.019,'aa9985',CastShadow=False)
def shrub(s,x,y,rng,size):
 col=rng.choice(['466035','365b2d','425b2c','5c733e','6b7e36'])
 # Cluster a few native forms below an optional detailed mesh. Preserve the
 # seed used for neighboring trees and ground cover across output types.
 variant=1+int(abs(3.1*x-1.819*y))%3
 h=size*(.777+.046*variant)
 angle=polar(.383*x+.416*y)
 root=s.box('Crown Holly'+str(variant),x,y,.102,1.204*size,1.153*size,h,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False,axis=angle)
 start=len(s.parts)
 for j in range(5):
  v=polar(2.3999*j+rng.random()*.41)
  r=size*(.182+(.147 if j else -.171))
  h=size*rng.uniform(.701,1.104)
  s.ball('Dwarf holly',x+r*v.real,y+r*v.imag,.108+h*.384,.764*size,.65*size,h,col if j%3 else '62793d',axis=v,CastShadow=False)
 root['Children']=s.parts[start:]
 del s.parts[start:]
def green(s,areas,paths,bed,turf,stone):
 north,south,east,center=side_gardens(areas)
 crown_border(s,center)
 rng=Random(7131337)
 tree=paths['n13725903383']
 florida.plant(s,tree.x,tree.y,11.61,12.274,'Oak',17)
 # Keep a clear, direct view from the avatar spawn to the entrance signage.
 trees=[(-22.881,-7.602,9.21,9.847,'Oak'),(-17.82,-3.153,7.764,6.648,'Magnolia'),(-8.723,-1.032,6.757,5.847,'Myrtle'),
        (-24.536,-22.295,12.291,12.244,'Oak'),(-18.969,-21.164,6.667,4.966,'Myrtle'),(-24.554,-38.545,8.655,7.96,'Magnolia'),
        (-11.573,-39.385,6.634,6.545,'Myrtle'),(7.561,1.319,7.632,6.207,'Myrtle'),(21.825,-1.761,10.642,10.323,'Oak'),
        (16.947,-11.771,8.064,5.747,'Magnolia'),(24.025,-14.945,6.754,7.763,'Myrtle'),(23.83,-24.786,11.47,10.526,'Oak'),
        (22.731,-38.721,7.418,6.538,'Magnolia'),(11.856,-37.816,8.594,7.596,'Myrtle'),(7.312,-32.139,6.143,4.712,'Myrtle'),
        (-6.912,-32.123,6.631,4.947,'Myrtle'),(13.888,-49.241,6.794,4.531,'Magnolia'),
        (3.848,-60.415,7.023,4.421,'Myrtle'),(-12.998,-51.914,9.391,9.005,'Oak'),(-19.125,-49.461,7.723,6.584,'Myrtle')]
 for i,(x,y,h,w,kind) in enumerate(trees):
  assert e(complex(x,y)).distance(stone)>.61,(x,y)
  florida.plant(s,x,y,h,w,kind,19+i)
 buffered=bed.buffer(-.342).difference(stone.buffer(.555))
 S.prepare(buffered)
 # Use clumps at the edges, leaving uninterrupted patches of visible mulch.
 for patch in [north,south,east]:
  path=patch.exterior
  for j in range(round(path.length/.892)):
   point=path.interpolate(.892*j)
   if point.y>3.738:continue
   for test in range(5):
    v=polar(rng.random()*pi*2)*rng.uniform(.491,1.989)
    x,y=point.x+v.real,point.y+v.imag
    if not buffered.contains(S.Point(x,y)):continue
    if rng.random()<.421:tuft(s,x,y,.116,rng,rng.uniform(.653,1.164))
    else:shrub(s,x,y,rng,rng.uniform(.477,1.05))
    break
 for j in range(62):
  r=4.31-j%3*.763
  p=complex(center.centroid.x,center.centroid.y)+polar(j*2.39996)*r
  if j%3==0:shrub(s,*xy(p),rng,.847)
  else:tuft(s,*xy(p),.156,rng,rng.uniform(.711,1.394))
 for i,(x,y) in enumerate([(-5.063,-11.608),(4.972,-23.082),(-3.434,-34.05),(11.981,-42.412),(-17.539,-42.41)]):
  lamp(s.child(x,y))

def build(put,parts,fill,areas,data,local):
 import mensa
 s=Site(put,parts,O,U)
 layer=Overlay(s)
 lines=site_paths(data,local)
 bed,turf,stone=surfaces(s,areas,lines,layer,fill)
 green(s,areas,lines,bed,turf,stone)
 for a,b in [(-164,-107),(-82,-16)]:trellis(s.child(*xy(hub)),9.621,a,b)
 mensa.build(s,lines,layer,fill)
 layer.save('src/TowerGround.luau')
 print('Tower III court',len(parts),'pieces')
