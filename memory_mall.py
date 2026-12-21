"""Memory Mall. Site basis follows the axis from the Union to Gemini Boulevard.
Three open lawns, six walks, four inlaid circles and the Veterans Commemorative Site.
Locations follow OSM and aerial photography. Fixtures are visual estimates, including
the lamp positions near the observed MM19 and MM23 signs.
"""
from math import pi,sin,cos
from random import Random
import shapely as S
from shapely.affinity import affine_transform
from commons_geometry import Site,polar,xy,site_polygon
import florida
import mall_memorial,mall_east
from metric_surfaces import Overlay,disc
O=53+172j
U=(.891-.454j)/abs(.891-.454j)
MALL='a8237463'
POLE='n2776554522'
MEMORIAL='n7783490103'
circles=[833801557,833801555,833802811,833802812]
walks={159918717:5.276,159918721:5.093,159918719:4.612,159918715:4.619,159918716:4.43,159918713:4.65,833801556:4.673,338565076:4.563}
approach=[305805709,305805710,305805711,305805712,305805715,305805716]
def point(p):return (p-O)/U
def world(x,y):return O+U*complex(x,y)
def managed(p):
 v=point(p);x,y=abs(v.real),v.imag
 if not -39.9<y<321.7:return False
 if 36.6<v.real<56 and 88.6<y<127.2:return True
 return x<(42.36 if y<92.65 else 32.78 if y<222 else 22.446)
def transform(g,forward=True):
 if forward:return affine_transform(g,[U.real,-U.imag,U.imag,U.real,O.real,O.imag])
 d=-O/U
 return affine_transform(g,[U.real,U.imag,-U.imag,U.real,d.real,d.imag])
def paths(data,local):
 wanted={str(i) for i in [*walks,*circles,*approach,833799129,75715378]}
 lines={int(i[1:]):transform(local(S.from_wkt(w)),False) for i,t,w,*_ in data if i.startswith('w') and i[1:] in wanted}
 assert len(lines)==len(wanted)
 return lines
def center(g):
 # The fitted intersection circles are nearly regular, but their observed diameters differ.
 pt=S.Polygon(g).centroid
 return complex(pt.x,pt.y),S.minimum_bounding_radius(g)
def poles(data,local):
 coords={i:point(complex(*local(S.from_wkt(w)).coords[0])) for i,t,w,*_ in data if i in [POLE,MEMORIAL,'n12432197053']}
 assert abs(coords[POLE]-(.68+1.85j))<.13
 return coords
def clipped(g,y,Y):
 return max(S.get_parts(g.intersection(S.box(-60,y,60,Y))),key=lambda p:p.length)
def sample(g,d):
 p=complex(*g.interpolate(d).coords[0])
 v=complex(*g.interpolate(min(g.length,d+.092)).coords[0])-complex(*g.interpolate(max(0,d-.092)).coords[0])
 return p,v/abs(v)
def star(s,fill,r,layer,offset,index):
 # North, east, south and west point along the geographic axes.
 radius=r*.679
 s.cylinder('Compass pavers',0,0,.046,2*radius,.098,'b38072','Brick',solid=True)
 inlays=[[],[]]
 for j in range(4):
  a=U.conjugate()*polar(j*pi/2)
  b=a*1j
  def q(t):
   return (a*(1-t)+b*t)*radius*(1-.194*sin(pi*t))
  for k,(i,col) in enumerate([(0,'837b76'),(5,'d2b58a')]):
   pts=[(0,0)]+[xy(q(l/10)) for l in range(i,i+6)]
   fill(site_polygon(s.o,s.u,pts),.151,.043,col,'Brick',.012)
   inlays[k].append(site_polygon(offset,1,pts))
  # Radial concrete contraction joints in the surrounding apron.
  v=polar((j+.5)*pi/2-.051)
  s.rod('Apron joint',(*xy(v*(radius+.08)),.132),(*xy(v*(r-.123)),.132),.015,'aaa395','Concrete',False,width=.022,CastShadow=False)
 s.ring('Circle joint',0,0,.122,r-.165,.026,.016,'a29786',n=64,CastShadow=False)
 for k,col in enumerate(['918e8b','f9db9d']):
  layer.add(f'Compass {index} {k}',S.union_all(inlays[k]),.158,'Herringbone',1.701,col,.4713)
 layer.add(f'Compass brick {index}',disc(offset,radius).difference(S.union_all(inlays[0]+inlays[1])),.155,'Herringbone',1.701,'cc8872',.4713)
def paving(s,lines,areas,fill,pole):
 layer=Overlay(s)
 # Union the widened walkways before triangulation. Preserve center lines for routing.
 fields=areas[MALL][1]
 assert len(S.get_parts(fields))==3
 for i,g in enumerate(sorted(S.get_parts(fields),key=lambda g:g.centroid.y)):
  fill(g,.044,.084,['849d50','7e984c','7b9855'][i],'Grass',.085)
  layer.add(f'Lawn {i+1}',transform(g,False),.054,'Turf',1.956,'bbc8ad')
 zones=[]
 patios=[]
 for index in circles:
  q,r=center(lines[index])
  zones.append(S.Point(*xy(q)).buffer(r+.212,quad_segs=18))
  patios.append((q,r))
 def in_circle(p,pad):return any(abs(q-p)<r+pad for q,r in patios)
 for i,width in walks.items():
  line=clipped(lines[i],-40.52,324.79)
  zones.append(line.buffer(width*.5,cap_style=2,quad_segs=8))
  n=round(line.length/3.691)
  for j in range(1,n):
   q,v=sample(line,j*line.length/n)
   if in_circle(q,.93) or q.imag<5:continue
   s.box('Scoring joint',*xy(q),.119,width-.098,.023,.019,'aaa495',axis=v*1j,CastShadow=False)
 # Wide concentric walk at the campus core. The three spokes meet its
 # paved inner edge. The grass beds end about ten metres before its axis.
 inner=clipped(lines[75715378],-46,-30)
 zones.append(inner.buffer(5.41,quad_segs=8,cap_style=2))
 outer=inner.offset_curve(7.52)
 if outer.centroid.y<inner.centroid.y:outer=inner.offset_curve(-7.52)
 zones.append(outer.buffer(2.72,quad_segs=8,cap_style=2))
 concrete=S.union_all(zones).buffer(1.083,quad_segs=6).buffer(-1.083,quad_segs=6)
 concrete=S.make_valid(concrete).simplify(.055)
 fill(transform(concrete),.131,.137,'d0c8b9','Concrete',.044)
 for index,(p,r) in enumerate(patios):star(s.child(*xy(p)),fill,r,layer,p,index)
 brick=[]
 for i in approach:
  segment=clipped(lines[i],-37.98,7.085)
  width={305805715:5.07,305805716:4.931}.get(i,4.368)
  brick.append(segment.buffer(width*.5,cap_style=2,quad_segs=4))
 court_center,_=center(lines[833799129])
 # Remove the center circle to avoid z-fighting with the ring and its interior.
 body=S.union_all(brick).buffer(.4).buffer(-.4).difference(S.Point(*xy(court_center)).buffer(10.52))
 body=body.difference(inner.buffer(5.28,quad_segs=8,cap_style=2))
 body=body.union(inner.buffer(5.168,quad_segs=8,cap_style=2))
 fill(transform(body),.136,.144,'b9a699','Pavement',.041)
 brickwork=body.union(disc(pole,10.904)).difference(disc(pole,7.519))
 layer.add('Memorial approach',brickwork,.146,'Pavers',1.781,'e7d3c1',.087)
 layer.add('Remembrance band',disc(pole,7.524).difference(disc(pole,6.363)),.156,'Herringbone',1.701,'c06c53')
 layer.save('src/MallGround.luau')
 return patios

def approach_beds(s,fill):
 rng=Random(21481)
 for side in (-1,1):
  for corners in [
   [(3.01,-14.299),(20.355,-16.082),(18.685,-25.498),(3.02,-24.15)],
   [(26.414,-16.761),(34.687,-18.286),(34.844,-28.453),(24.371,-25.715)],
   [(27.963,-3.378),(34.684,-4.531),(34.651,-12.905),(26.511,-11.754)]]:
   g=site_polygon(s.o,s.u,[(x*side,y) for x,y in corners])
   fill(g,.071,.077,'574931','Ground',.024)
   ring=list(g.exterior.coords)
   for a,b in zip(ring,ring[1:]):
    v=complex(*b)-complex(*a)
    q=complex(*a)+.5*v
    localpos=(q-s.o)/s.u
    s.box('Planter edging',*xy(localpos),.046,abs(v),.174,.164,'c7b9a5',axis=v/(s.u*abs(v)),solid=True)
   x,y,X,Y=transform(g,False).bounds
   for k in range(48):
    a,b=rng.uniform(x,X),rng.uniform(y,Y)
    if not g.contains(S.Point(*xy(s.loc(a,b))).buffer(.48)):continue
    w=rng.uniform(.72,1.673)
    s.ball('Groundcover',a,b,.195,w,w*.811,rng.uniform(.335,.552),rng.choice(['596134','4f6435','445839','637637']))
  for j in range(4):
   florida.plant(s,(5.021+4.108*j)*side,-19.503-.23*j,8.614+rng.uniform(-.553,.973),6.412,'Date',2309+j*8+side)
  for x,y in [(30.367,-7.987),(29.242,-21.8)]:
   florida.plant(s,x*side,y,rng.uniform(7.2,9.235),8.819,'Oak',rng.randrange(30679))
 s.box('Axial paving inset',-.09,-34.61,.149,1.483,9.473,.017,'bc785f','Brick',CastShadow=False)

def bench(s):
 # Black wire-backed benches have a curved seat/back and two inset supports.
 iron='353638'
 for x in (-.728,.728):
  s.cylinder('Bench post',x,0,.026,.096,.456,iron,solid=True)
  s.cylinder('Base shoe',x,0,.083,.155,.081,'23242a')
  s.box('Support shoe',x,0,.425,.128,.563,.082,iron,'Metal')
 for j in range(8):
  s.box('Bench slat',0,.274-.065*j,.488+.014*cos(j*.689),2.06,.044,.039,iron,'Metal')
 def profile(t):
  return -.227-.165*t+.048*sin(pi*t),.528+.442*t
 for x in (-.99,-.516,0,.516,.99):
  s.rod('Bent support',(x,.276,.472),(x,-.213,.473),.044,iron)
  s.rod('Bent support',(x,-.213,.473),(x,*profile(.42)),.043,iron)
  s.rod('Bent support',(x,*profile(.42)),(x,*profile(1)),.042,iron)
  s.rod('Rounded lip',(x,*profile(1)),(x,-.423,.96),.054,iron)
 for j in range(8):
  y,z=profile(j/7)
  s.rod('Back strap',(-1.012,y,z),(1.012,y,z),.029,iron)
 for side in (-1,1):
  s.box('Mall seat',side*.489,.053,.517,.962,.451,.038,iron,solid=True,cls='Seat',Transparency=1,CastShadow=False)
 s.box('Back frame',0,-.274,.523,2.019,.126,.427,iron,'Metal',solid=True,Transparency=1)
def lantern(s,mark=None):
 pole='a39f98'
 s.cylinder('Concrete plinth',0,0,.017,.475,.352,'b6aa92','Concrete',solid=True)
 s.cylinder('Foot collar',0,0,.349,.178,.174,'817f77')
 s.cylinder('Mall post',0,0,.351,.126,3.876,pole,solid=True)
 s.cylinder('Socket',0,0,4.165,.213,.216,'7e7a71')
 s.cylinder('Glass lantern',0,0,4.341,.317,.327,'e4dfc9','Glass',Transparency=.179)
 s.cylinder('Diffuser',0,0,4.355,.183,.258,'faf4d9','SmoothPlastic')
 for j in range(4):
  u=polar(j*pi/2+.785)*.169
  s.cylinder('Lantern guard',*xy(u),4.329,.024,.353,'665f51')
 s.cylinder('Reflector',0,0,4.662,.686,.042,'c2b9a5')
 s.cylinder('Shade',0,0,4.705,.593,.037,pole)
 s.ball('Dome',0,0,4.735,.313,.313,.235,pole,'Metal')
 if mark:
  s.box('Number plate',0,.084,3.734,.44,.055,.443,'242630','Metal')
  s.label('Walk code','MM',0,.132,3.949,.342,.156,'ffd868')
  s.label('Lamp number',str(mark),0,.132,3.764,.313,.173,'ffd768')
def bin(s):
 s.cylinder('Basket',0,0,.034,.559,.814,'28292a','Metal',solid=True)
 for j in range(18):
  q=polar(j*pi/9)*.27
  s.cylinder('Vertical strap',*xy(q),.134,.036,.729,'424447')
 for h in (.128,.806):s.cylinder('Bin band',0,0,h,.602,.068,'353639')
 s.cylinder('Bin top',0,0,.867,.618,.074,'212224')
 s.ball('Bin lid',0,0,1.115,.584,.584,.24,'28282b','Metal')
 for x in (-.219,.219):s.box('Lid frame',x,0,.915,.089,.346,.193,'262629','Metal')
 s.cylinder('Inset liner',0,0,.935,.293,.145,'17171b')
 s.box('Bin sign',0,.28,.461,.25,.033,.179,'25262a','Metal')
 s.label('Litter sign','UCF',0,.305,.49,.189,.091,'e2b44e')

def furniture(s,lines):
 # Use consistent increasing stationing along each side, from the library to the arena.
 settings=[
  (159918717,[16,35,57,70],[16,57],[38]),
  (159918721,[11,32,52,69],[11,52],[35,69]),
  (159918719,[101,127,147,165,184,198],[101,147,184],[131,195]),
  (159918715,[102,119,135,152,173,192,205],[102,135,173,192],[115,140,181,202]),
  (159918716,[232,253,274,294,308],[232,253,294],[272,303]),
  (159918713,[233,255,277,296,312],[233,255,277],[251,302])]
 for key,lamps,seats,bins in settings:
  def at(y):
   p=lines[key].intersection(S.LineString([(-55,y),(55,y)]))
   v=sample(lines[key],lines[key].project(p))[1]
   return complex(p.x,p.y),v if v.imag>0 else -v
  for i,y in enumerate(lamps):
   p,v=at(y)
   sign=1 if p.real>0 else -1
   outward=v*(-1j*sign)
   dim=walks[key]/2
   q=p+outward*(dim+.196)
   tag={102:19,135:23}.get(y) if key==159918715 else None
   lantern(s.child(*xy(q),-1),tag)
   if y in seats:
    u=p+outward*(dim-.175)+v*1.168
    bench(s.child(*xy(u),v*sign))
   if y in bins:
    u=p+outward*(dim+.054)-v*.93
    bin(s.child(*xy(u),v*sign))
  for y in [v for v in bins if v not in lamps]:
   p,v=at(y)
   sign=1 if p.real>0 else -1
   q=p-v*1j*sign*(walks[key]*.5+.049)
   bin(s.child(*xy(q),v*sign))
 # Dark grates and short brick markers at the lawn corners.
 for x,y in [(-22,82),(23,81.992),(-19.929,94.588),(18.316,94.773),(-13.189,207.104),(13.689,205.295),(-9.455,226.532),(9.158,226.747)]:
  t=s.child(x,y)
  t.box('Brick pedestal',0,0,.023,.651,.622,.508,'884b38','Brick',solid=True)
  t.box('Concrete cap',0,0,.515,.808,.788,.142,'b7ad97',solid=True)
  t.box('Corner plate',0,0,.659,.582,.432,.019,'87775f','Metal')
 for k in [159918715,159918716,159918717,159918721,159918719,159918713]:
  path=lines[k]
  q,v=sample(path,path.length*.59)
  t=s.child(*xy(q+v*1.439j))
  t.cylinder('Drain',0,0,.128,.612,.018,'594f45')
  t.ring('Iron edge',0,0,.141,.265,.028,.017,'433d35','Metal',n=19)
  for j in range(-3,4):t.box('Slot',j*.053,0,.144,.022,.291-.014*j*j,.016,'2a2b26','Metal',CastShadow=False)
def avenue(s,lines):
 rng=Random(50396)
 def oak(x,y,w):
  # The planted middle row breaks for the crosswalks, entrances and the solar canopy.
  x+=rng.uniform(-.63,.63)
  y+=rng.uniform(-.81,.81)
  height=rng.uniform(.688,.926)*w
  florida.plant(s,x,y,height,w*rng.uniform(.911,1.159),'Oak',rng.randrange(150000))
  s.cylinder('Oak mulch',x,y,.023,1.649,.051,'644e34','Ground')
 # Dense canopy outside both paths in the middle, with sporadic inner trees.
 for side in [-1,1]:
  for y in [12,24,35,49,60,71]:
   if side>0 and y==35:continue
   oak(side*(32.085 if side>0 else 32.58),y,11.45)
  for y in [104,117,127,139,152,166,179,193,201]:
   if (side<0 and y in (117,179,193)) or (side>0 and y in (104,117,166)):continue
   oak(side*32.46,y,12.49)
  for y in [111,123,136,149,162,176,189,200]:
   if (side<0 and y in (111,136)) or (side>0 and y in (162,176)):continue
   oak(side*(21.282 if side>0 else 20.412),y,11.989)
  for y in [231,244,256,269,282,296,311]:
   if (side<0 and y in (282,296)) or (side>0 and y in (296,311)):continue
   oak(side*21.546,y,12.985)
  for y in [237,249,264,276,291,303,313]:
   if (side<0 and y in (276,291)):continue
   oak(side*(24.71 if y==303 and side<0 else 28.44),y,13.562)
def build(put,parts,fill,areas,data,local):
 s=Site(put,parts,O,U)
 lines=paths(data,local)
 coords=poles(data,local)
 p=coords[POLE]
 patios=paving(s,lines,areas,fill,p)
 assert abs(p-center(lines[833799129])[0])<.713
 mall_memorial.make(s.child(*xy(p)),fill)
 mall_east.build(s,fill,coords)
 approach_beds(s,fill)
 avenue(s,lines)
 furniture(s,lines)
 print('Memory Mall',len(parts),'parts, circles',[(round(q.real,2),round(q.imag,2),round(r,2)) for q,r in patios])
