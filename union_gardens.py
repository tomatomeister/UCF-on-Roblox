"""Student Union library walk, south patio and north food court terrace.
Mapped beds, field edges, steps and walkways registered to the same datum as
building 52. Tree forms, banners and individual table positions are estimates.
"""
from union_space import *
from metric_surfaces import Overlay
from tower_court import shrub,shade_table
from plaza_landscape import tuft
from random import Random
import florida
import grades

# North terrace relief, relative to the existing Union foundation. CPPI's
# completion view shows three risers, tubular rails, a wide brick landing
# and a smaller sloping return beside the curved wall. The 10 m DEM cannot
# resolve these. Distances are estimates registered to the mapped door,
# boardwalk and face of the building. Local +y points away from the door.
edge_origin=-4.82+42.30j
edge_axis=polar(.061)
stair_width=16.68
terrace_width=22.82
tread=.365
landing=2.38
outer=7.78
high=.122
riser=.14
low=high-3*riser
terrace_recess=world(S.box(-terrace_width,0,0,outer),edge_origin,edge_axis)

def terrace_cut():
 return world(terrace_recess)

def terrace_level(p):
 """Height above the nominal pad on the recessed part of the north walk."""
 q=(rel(p)-edge_origin)/edge_axis
 t,d=-q.real,q.imag
 if not (0<=t<=terrace_width and 0<=d<=outer):return 0.
 if t<stair_width and d<2*tread:
  return high-riser*(1+int(d/tread))
 return high-(high-low)*min(1,(outer-d)/(outer-landing),
                             (terrace_width-t)/(terrace_width-stair_width))

def entrance_steps(site):
 import numpy as np
 s=site.child(*xy(edge_origin),edge_axis)
 w,W=stair_width,terrace_width
 # Solid steps and the lower landing occupy the cut in both the pedestrian
 # slab and the terrain. Leave the long, mapped walking line between rails.
 for j in range(2):
  h=high-(j+1)*riser
  s.box('North stair tread',-w/2,tread*(j+.5),low-.164,w,tread+.004,h-low+.164,'c7c4b9','Concrete',solid=True)
  s.box('North stair nosing',-w/2,tread*(j+1)-.016,h-.057,w,.041,.06,'90928c','Concrete')
 s.box('North top riser',-w/2,-.048,low-.10,w,.10,high-low+.10,'c9c4bb','Concrete',solid=True)
 s.box('North landing',-w/2,(2*tread+landing)/2,low-.17,w,landing-2*tread+.005,.17,'ad7b69','Pavement',solid=True)
 for i in range(1,9):
  s.box('Saw cut',-w*i/9,-.238,high+.003,.017,.411,.017,'9d9586','Concrete')
  for j in range(2):
   h=high-(j+1)*riser
   s.box('Saw cut',-w*i/9,tread*(j+.5),h-.014,.016,tread-.025,.016,'9d9586','Concrete')
 # The slope at the far side returns to the undisturbed plaza grade. The
 # shorter perpendicular ramp connects directly back to the upper terrace.
 def slope(name,a,b,width,colour,mat):
  s.rod(name,(*a,low-.068),(*b,high-.068),.136,colour,mat,False,width,overlap=.012,solid=True)
 slope('North approach',(-w/2,landing),(-w/2,outer),w,'aaa191','Concrete')
 slope('North terrace ramp',(-w,landing/2),(-W,landing/2),landing,'c8c5bb','Concrete')
 # Two inclined triangular prisms meet at the diagonal of the corner.
 # Offset the centre down the face normal to keep the walking face flush.
 def corner(b):
  def vec(x,y,z):
   p=s.u*complex(x,y)
   return np.array([p.real,z,-p.imag])
  A=vec(-w,landing,low)
  B=vec(*b,high)
  C=vec(-W,outer,high)
  v=C-B;u=B-A
  length=np.linalg.norm(u);width=np.linalg.norm(v)
  up,back=v/width,u/length
  normal=np.cross(up,back)
  pos=(C+A)/2-normal*np.sign(normal[1])*.068
  q=complex(pos[0],-pos[2])/s.u
  rot=np.stack((normal,up,back),axis=1)
  assert abs(np.linalg.det(rot)-1)<1e-7
  s.add('North apron corner',*xy(q),float(pos[1]),(.136,float(width),float(length)),'aaa191','Concrete',
        rot=rot.ravel().tolist(),cls='WedgePart',solid=True)
 corner((-w,outer))
 corner((-W,landing))
 # The retaining cheek closes the east edge beside the service return.
 s.box('Terrace edge',.042,outer/2,low-.175,.176,outer+.01,high-low+.175,'ac9e8d','Concrete',solid=True)
 s.box('Terrace coping',.042,outer/2,high,.206,outer+.006,.043,'e2d9c9','Concrete')
 # Radiused returns on the low and high extensions of the rail. Round posts
 # and the actual sloping grasp rails carry collision; the bends are trim.
 steel='bcc0be'
 for i,t in enumerate((.16,1.73,3.56,5.42,7.28,9.14,11.,12.86,14.72,16.5)):
  x=-t
  for y,h in ((-.49,high),(1.23,low)):
   s.cylinder('North rail socket',x,y,h,.125,.032,'767c7c')
   s.cylinder('North rail post',x,y,h,.05,.806,steel,solid=True)
  for j in range(5):
   a,b=j*pi/10,(j+1)*pi/10
   for y,h,direction in ((-.365,high,-1),(1.105,low,1)):
    def arc(angle):return (x,y+direction*.125*cos(angle),h+.806+.125*sin(angle))
    s.rod('North rail bend',arc(a),arc(b),.05,steel)
  for y,Y,h,H in ((-.365,-.097,high,high),(-.097,.827,high,low),(.827,1.105,low,low)):
   s.rod('North handrail',(x,y,h+.931),(x,Y,H+.931),.05,steel,solid=True)
 # Light cast caps over two curved, darker concrete walls. The inner side
 # remains open at both ends, so a visitor can ascend without using stairs.
 for side in (0,1):
  def point(t):
   f=(t-w)/(W-w)
   return complex(-t,(landing-.069 if side else .04)-.267*f*f)
  for j in range(8):
   a,b=(point(w+(W-w)*k/8) for k in (j,j+1))
   wall(s,'Terrace retaining wall',a,b,low-.13,high-low+.56,'817e75','Concrete',.229,True)
   wall(s,'Terrace stone cap',a,b,high+.43,.067,'d2cbba','Concrete',.263,False)

def managed(p):
 x,y=xy(rel(p))
 return (-47<x<26 and -55.85<y< -18.5) or (-52.5<x< -6 and 18.1<y<43.44)

def walk_light(t,banner=False):
 col='333237'
 t.cylinder('Union lamp shoe',0,0,.104,.413,.297,col,solid=True)
 t.cylinder('Column base',0,0,.334,.231,.375,col)
 t.cylinder('Twin light',0,0,.652,.123,5.482,'35363a',solid=True)
 for sign_ in (-1,1):
  def arm(a):return sign_*(.356-.353*cos(a)),0,6.024+.52*sin(a)
  for i in range(12):t.rod('Swan neck',arm(i*pi/12),arm((i+1)*pi/12),.053,col)
  x=sign_*.703
  t.cylinder('Lamp holder',x,0,5.863,.192,.236,col)
  for j,d in enumerate((.678,.554,.437,.371)):
   t.cylinder('Enamel shade',x,0,5.654+j*.067,d,.071,'393938')
  t.cylinder('Lamp glass',x,0,5.62,.511,.048,'edeada','Glass',Transparency=.3)
  t.ball('Globe',x,0,5.62,.241,.229,.136,'fff7de','Neon')
 if banner:
  for j in (-1,1):
   x=j*.386
   t.box('Campus banner',x,0,3.164,.657,.048,1.545,'292930' if j>0 else 'd4a740','Fabric')
   for y in (3.17,4.725):
    t.rod('Banner mount',(-.751,0,y),(.751,0,y),.026,col)
   for face in (-1,1):
    t.label('Banner lettering','UCF' if j>0 else '1963',x,.034*face,4.206,.567,.249,'edc45a' if j>0 else '262429',face='Front' if face==1 else 'Back')
    for k in range(6):
     t.box('Banner stripe',x,face*.029,3.34+k*.085,.581-.057*k,.015,.042,'ebc260' if j>0 else '282523')

def bench(t):
 for i in range(8):
  t.box('Bench slat',0,.074*(i-3.5),.521,2.168,.061,.073,'423b35','Wood')
 for dx in (-.728,.728):
  t.box('Bench foot',dx,0,.147,.071,.502,.05,ink,'Metal')
  t.box('Bench upright',dx,0,.18,.078,.114,.367,ink,'Metal')
  t.box('Bench support',dx,0,.476,.081,.568,.073,ink,'Metal')
 t.box('Terrace bench',0,0,.457,2.125,.527,.135,ink,'Metal',solid=True,cls='Seat',Transparency=1)

def pave(s,fill,areas):
 layer=Overlay(s)
 shell=local(areas[key][1])
 north=local(areas['a669775858'][1]).difference(shell.buffer(.044))
 assert north.contains(terrace_recess)
 north=north.difference(terrace_recess)
 beds=[local(areas['a'+str(k)][1]).difference(shell.buffer(.022)) for k in (669802172,669802174,669802176,669802178,669802180,1659860840)]
 # The perpendicular connector, access to the service arcade and the curved
 # exit aisle are left clear. Avoid laying pavers through planted islands.
 bl=S.union_all(beds)
 upper=S.Polygon([(-31.88,-46.32),(-31.63,-54.611),(-27.4,-52.942),(-21.38,-55.184),(-6.829,-55.902),(-3.256,-55.432),(3.777,-54.701),(11.758,-51.329),(13.947,-52.332),(19.3,-50.341),(25.904,-46.731),(28.588,-43.263),(25.9,-36.072),(23.183,-33.161),(19.166,-28.03),(18.577,-22.187),(-1.08,-21.912),(-1.54,-19.344),(-9.488,-19.488),(-11.248,-29.86),(-18.829,-30.889),(-20.374,-44.173)])
 apron=upper.union(S.box(-47.736,-49.325,-12.661,-44.131)).difference(shell.buffer(.031)).difference(bl)
 # Secondary pavement at the entry uses a restrained two-tone running band.
 band=apron.intersection(S.LineString([(-5.605,-19.179),(-3.574,-57.3)]).buffer(2.417).boundary.buffer(.079))
 front=apron.difference(band)
 def face(name,r,z,c,kind,tone,scale,axis=0):
  r=S.set_precision(r,.002).simplify(.018)
  r=S.union_all([p for p in S.get_parts(S.make_valid(r)) if p.geom_type=='Polygon' and p.area>.021])
  assert r.area>.1 and r.is_valid
  floor(s,fill,r,z,.059,c,'Pavement',name,True,.016)
  layer.add(name,r,z+.011,kind,scale,tone,axis)
 face('Union plaza',front,.119,'cbb7a0','Herringbone','ebdbc8',2.197,pi/4)
 face('Library walk border',band,.127,'ad8c75','Pavers','b0907d',1.803)
 face('North terrace',north,.122,'b9937e','Pavers','e1baa8',2.593,-.423)
 for g in beds:floor(s,fill,g,.128,.101,'634c3c','Ground','Union planting bed',True,.052)
 layer.save('src/UnionGround.luau')
 return bl,apron,north

def build(part,parts,fill,areas):
 s=here(part,parts)
 bl,apron,north=pave(s,fill,areas)
 entrance_steps(s)
 rng=Random(5213208)
 trees=[(-9.62,-36.452,6.073,4.455,'Fan'),(-12.231,-37.63,5.111,4.139,'Fan'),
        (-10.007,-39.434,5.383,4.182,'Fan'),(-13.191,-42.728,6.705,4.182,'Date'),
        (-1.228,-32.21,5.084,4.135,'Fan'),(-.843,-34.806,6.011,4.773,'Fan'),
        (-.321,-36.189,4.546,4.161,'Fan'),(.173,-40.089,5.039,4.037,'Fan'),
        (-22.123,-49.104,5.214,4.237,'Date'),(-28.934,-50.305,5.977,4.132,'Fan'),
        (-12.516,-52.651,6.323,5.214,'Myrtle'),(15.029,-48.934,5.446,4.462,'Fan')]
 for i,(x,y,h,w,k) in enumerate(trees):
  assert bl.buffer(.084).covers(S.Point(x,y)),(x,y)
  florida.plant(s,x,y,h,w,k,521+i)
 for p in S.get_parts(bl):
  if p.area<1:continue
  shape=p.buffer(-.277)
  if shape.is_empty:continue
  for ring in S.get_parts(shape.boundary):
   for j in range(round(ring.length/1.338)):
    q=ring.interpolate(j*1.339)
    if j%4==1:tuft(s,q.x,q.y,.125,rng,.647)
    else:shrub(s,q.x,q.y,rng,rng.uniform(.545,1.079))
  for line in S.get_parts(p.boundary):
   for a,b in zip(line.coords,list(line.coords)[1:]):
    if abs(complex(*a)-complex(*b))>.25:
     wall(s,'Edging',complex(*a),complex(*b),.098,.124,'aa7961','Brick',.179,False)
 for i,(x,y) in enumerate([(-8.717,-43.936),(-2.152,-31.413),(-13.451,-51.937),(4.238,-42.995),(-21.812,-48.394),(11.426,-40.268)]):
  walk_light(s.child(x,y,polar(pi*.107*i)),i in (2,4))
 for x,y,a in [(-24.39,-46.953,pi),(-13.16,-48.886,0),(-8.154,-42.694,pi/2),(9.532,-42.873,.313)]:
  bench(s.child(x,y,polar(a)))
 for i,(x,y) in enumerate([(2.526,-35.607),(4.073,-39.867),(-36.613,29.445),(-21.465,39.388),(-27.106,36.969),(-32.368,33.173)]):
  if i>=2:assert north.buffer(-1.36).contains(S.Point(x,y))
  shade_table(s.child(x,y,polar(.63*i)),['292c32','31353a','444345'][i%3])
 # A small set of curving steps and handrails beside the elevated south patio.
 def rails(t,L):
  for side in (-1,1):
   x=side*1.631
   t.rod('Ramp rail',(x,-.021,1.013),(x,L,1.172),.057,'9c9c92')
   for j in range(3):t.cylinder('Stanchion',x,L*j/2,.103,.061,.91+j*.079,'919492')
 for a,b in [((-18.056,-45.776),(-19.41,-45.792)),((25.883,-33.628),(23.043,-30.407))]:
  d=complex(*b)-complex(*a)
  t=s.child(*a,d/abs(d)*-1j)
  rails(t,abs(d))
  for j in range(3):
   t.box('Paving step',0,abs(d)*(j+.5)/3,.102,3.219,abs(d)/3+.004,.021+.032*j,'cdb8a2','Concrete')
   t.box('Lip',0,abs(d)*j/3,.116+.032*j,3.22,.061,.023,'a5866a','Pavement')
 # Planter seating on the curved north terrace, leaving both mapped through routes open.
 for x,y,a in [(-39.284,30.843,2.354),(-31.31,39.296,2.128)]:
  t=s.child(x,y,polar(a+pi/2))
  t.box('Seat wall',0,0,.117,4.578,.501,.388,'b68570','Brick',solid=True)
  t.box('Seat wall cap',0,0,.505,4.645,.583,.088,'d7c5af','Concrete')
