"""Millican Hall and pond-facing portico. See references/commons.json for visual evidence.
The facade frame is fixed to the two mapped corners, with positive Y toward the pond.
"""
from commons_geometry import Site,xy,polar
from math import pi,cos,sin
import shapely as S
from random import Random
O=-209.870944687202-298.145277203869j
U=complex(.8684619952438395,-.495755749151827)
H=11.36
limestone='e8dfca'; soffit='c9bca4'; brick='884b37'; bronze='393231'
def position(x,y):return O+U*complex(x,y)
def local(q):return (q-O)/U

def seal(s,x,y,z,size):
 # A simplified brass nameplate, no downloaded emblems or uploaded assets.
 for j,(scale,color) in enumerate([(1,'c8a371'),(.95,'eee6d1'),(.76,'272425'),(.694,'a57f45'),(.64,'31282a')]):
  s.rod('Medallion', (x,y+.025*j,z),(x,y+.025*j+.044,z),size*scale,color,'Metal')
 s.label('University cipher','UCF',x,y+.18,z-.101*size,.51*size,.207*size,'ffce74','GothamBold')
 s.label('Founding year','1963',x,y+.17,z-.466*size,.28*size,.108*size,'322b27','Bodoni')

def wall(put,parts,a,b,g,entry):
 """Brick piers terminate below a continuous folded white attic. Preserve every OSM door."""
 mid=(a+b)*.5;u=(b-a)/abs(b-a)
 if g.contains(S.Point(*xy(mid+u*.4j))):u=-u
 s=Site(put,parts,mid,u)
 w=abs(b-a);long=w>55
 bays=8 if long else 7
 pitch=w/bays
 front=long and local(mid).imag>-1
 rear=long and not front
 rng=Random(118 if front else 27)
 cuts=[((complex(d.x,d.y)-mid)/u).real for d in entry if abs(((complex(d.x,d.y)-mid)/u).imag)<.65]
 assert len(cuts)==1,(cuts,mid)
 door=cuts[0]
 def pieces(left,right,clear=1.31):
  for l,r in [(left,min(right,door-clear)),(max(left,door+clear),right)]:
   if r-l>.03:yield (l+r)*.5,r-l
 for x,span in pieces(-w/2,w/2,1.232):
  s.box('Window foundation',x,0,0,span,.31,.68,brick,'Brick',solid=True)
  s.box('Spandrel sill',x,.067,.68,span,.26,.103,'9c785d')
  s.box('Safety glass',x,.03,.78,span,.152,2.26,'475154','Glass',solid=True,Transparency=.26,Reflectance=.12)
 s.box('Upper lobby glass',0,.03,3.04,w,.155,3.57,'475154','Glass',solid=True,Transparency=.22,Reflectance=.12)
 for h,d in [(2.67,.044),(4.71,.065),(6.49,.083)]:
  for x,span in pieces(-w*.5,w*.5,1.35 if h<3 else 0):
   s.box('Curtain wall horizontal',x,.164,h,span,.119,d,bronze,'Metal')
 s.box('Floor edge',0,.095,6.61,w,.46,1.44,soffit,solid=True)
 s.box('Covered walk',0,.79,6.74,w+1.1,2.16,.27,soffit)
 s.box('Window head',0,1.76,6.91,w+.52,.43,1.12,limestone)
 s.box('Upper windows',0,1.25,8.01,w+.5,.16,2.98,'58493c','Glass',Reflectance=.21)
 s.box('Shadow reveal',0,1.98,7.87,w+.48,.08,.068,'86765e','Metal')
 s.box('Roof coping',0,1.91,H-.18,w+.97,.69,.21,'fbefd9')
 s.box('Roof return',0,1.02,H-.24,w+.6,2.48,.155,'ddd4c0')
 for i in range(bays):
  x=(i+.5-bays/2)*pitch
  if abs(x-door)>1.93:
   s.box('Masonry pier',x,1.025,-.06,.926,1.94,9.894,brick,'Brick',solid=True)
   s.box('Pier return',x-.51,1.11,.085,.134,1.21,6.71,limestone)
   s.box('Window reveal',x+.51,1.11,.085,.134,1.21,6.71,limestone)
   s.box('Pier cap',x,1.11,9.771,1.045,1.78,.18,'6d4532','Brick')
  s.box('Cast fin',x,1.875,10.97,.42,.91,.64,limestone)
  s.box('Fin head',x,1.934,11.397,.51,.91,.23,'ad9b82')
 for j in range(bays+1):
  xc=(j-bays/2)*pitch
  l=max(-w*.5,xc-pitch*.5);r=min(w*.5,xc+pitch*.5)
  central=long and abs(xc)<.12
  # Arches meet the corner glazing with half openings.
  if j in (0,bays):
   side=1 if not j else -1
   s.arch('Corner soffit',xc+side*pitch*.19,1.786,9.85,pitch*.62,.546,.67,H-.15,limestone,n=6)
  else:
   s.arch('Scalloped soffit',xc,1.792,9.82,pitch+.016,.554,.746,H-.16,limestone)
  for offset in (-.365,-.31,-.136,-.076,.076,.136,.31,.365):
   x=xc+pitch*offset
   if l<x<r:
    s.box('Clerestory fin',x,1.617,7.942,.164,.711,2.66,limestone)
  for k in range(-3,4):
   x=xc+k*pitch/7
   if not l+.13<x<r-.13:continue
   s.box('Attic mullion',x,1.355,7.99,.052,.075,2.49,bronze,'Metal')
   bottom=.773 if abs(x-door)>1.395 else 3.065
   s.box('Bronze mullion',x,.149,bottom,.063,.16,6.594-bottom,bronze,'Metal')
   if abs(x-door)>1.85 and not central and l+.53<x<r-.53:
    # Variation from the sun screens and shadowed offices behind the tinted glass.
    s.box('Recessed screen',x,-.141,4.96,pitch/7-.076,.052,rng.uniform(.49,1.41),rng.choice(['645f54','504d47','554e45']),'Fabric')
  if not central:
   s.box('Soffit fitting',(l+r)/2,1.02,6.687,.32,.32,.065,'fff2d4','Neon')
 # Recessed bronze door surround. Moving sliding panels remain shared with the campus.
 for side in (-1,1):
  s.box('Entrance pilaster',door+side*1.46,.15,.14,.21,.48,3.16,limestone)
 s.box('Entry lintel',door,.162,3.015,3.28,.39,.19,bronze,'Metal')
 s.box('Door header',door,.22,3.208,3.07,.21,.418,'322e2b','Metal')
 s.label('Entry name','MILLICAN HALL',door,.34,3.26,2.39,.289,'faf3d6')
 if not long:return
 # North and south elevations differ. The south drive also has its mapped porte-cochere.
 depth=4.55 if front else 2.95
 for side in [-1,1]:
  x=side*3.094
  s.box('Portico shaft',x,depth-.585,.105,.574,.654,6.257,limestone,solid=True)
  s.box('Portico pedestal',x,depth-.585,.106,.674,.743,.355,'b5a48e')
  s.box('Setback shaft',x,1.647,.118,.361,.483,6.204,limestone,solid=True)
  s.box('Directory mount',x,depth-.23,1.68,.36,.064,.49,'245488','Metal')
  s.label('Entry accessibility','ENTRY',x,depth-.18,1.82,.287,.16)
 s.box('Portico shade',0,depth*.5,6.282,8.62,depth,.292,soffit)
 s.box('Cast portico beam',0,depth-.241,6.40,8.62,.484,1.471,limestone)
 for side in (-1,1):
  s.box('Portico return',side*4.163,depth*.5,6.363,.29,depth,1.471,limestone)
 for k in range(-8,9):
  s.box('Parapet cutout',k*.511,depth-.185,7.865,.114,.256,.304,'dfd5be')
 s.box('Parapet sill',0,depth-.167,8.15,8.82,.382,.127,'f5eede')
 seal(s,0,depth,7.206,1.463)
 s.box('Title panel',0,2.131,10.485,5.032,.08,.72,'e6d9bf')
 s.label('Building letters','Millican Hall',0,2.194,10.514,4.33,.636,'72401e')
 for x in (-2.18,0,2.18):
  s.cylinder('Portico light',x,depth*.7,6.205,.363,.08,'fff5db','Neon')

def landscape(put,parts,areas,fill):
 s=Site(put,parts,O,U);rng=Random(129)
 # Mapped parterres bound the center path. Preserve cut-throughs and the reflected geometry.
 for key in ['a1667608404','a1667608406']:
  g=areas[key][1]
  fill(g,.157,.097,'614d37','Ground',.052)
  for poly in S.get_parts(g):
   for a,b in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
    a,b=[local(complex(*v)) for v in (a,b)]
    if abs(a-b)<.065:continue
    s.rod('Garden border',(*xy(a),.179),(*xy(b),.179),.111,'ac9b82','Concrete',False,width=.15)
 for side in [-1,1]:
  for j in range(3):
   for i in range(11):
    x=side*(6.76+1.783*i)-.435
    y=4.89+j*2.46+rng.uniform(-.31,.31)
    h=rng.uniform(.75,1.68)
    if j==1 and i in (2,7):h=2.7
    shrub(s,x,y,h,2.013,rng)
  for x1,y1 in [(7.42,12.885),(23.95,12.768),(7.58,2.42),(23.98,2.43)]:
   for j in (-1,0,1):
    shrub(s,side*x1-.45+j*.817,y1,.59,1.172,rng)
  for j in range(33):
   x=side*(6.64+j*.586)-.367
   y=10.25+.28*cos(j*.61)
   s.ball('Liriope',x,y,.284,.728,.814,.46,rng.choice(['8c993e','6b822b','62752a']),'LeafyGrass')
 # Five opaque globes on cream standards follow the pond-side photograph.
 for j,x in enumerate([-35.55,-27.62,-19.49,-11.52,-5.62,5.61,11.83,19.62,27.62,35.67]):
  y=14.86+.00184*(x+.5)**2
  if abs(x)>32:y-=1
  standard(s,x-.45,y)
def shrub(s,x,y,h,w,rng):
 tone=rng.choice(['40592b','3b552b','415719','4d6422','65782c','334624'])
 s.ball('Wax hedge',x,y,.16+h*.472,w,w*.996,h,tone,'LeafyGrass')
 for i in range(4):
  p=polar(1.57*i+x)*w*.282
  s.ball('New growth',x+p.real,y+p.imag,.157+h*rng.uniform(.55,.694),w*.689,w*.63,h*.685,tone if i%3 else '53692a','LeafyGrass')
def standard(s,x,y):
 s.cylinder('Lamp base',x,y,.089,.247,.195,'b9ad8d',solid=True)
 s.cylinder('Globe standard',x,y,.153,.112,2.673,'d9cfb9',solid=True)
 s.cylinder('Standard collar',x,y,2.724,.229,.133,'948872')
 for k in range(5):
  v=polar(pi/4+k*pi/2)*.447 if k<4 else 0j
  px=x+v.real;py=y+v.imag;h=2.87+(.29 if k==4 else 0)
  if k<4:s.rod('Lamp arm',(x,y,2.767),(px,py,2.767),.055,'d5cbb3')
  s.cylinder('Globe mount',px,py,2.741,.107,h-2.736,'ccc3aa')
  s.cylinder('Globe collar',px,py,h-.041,.209,.059,'b5a788')
  s.ball('Opal globe',px,py,h+.146,.344,.344,.344,'f7f2de','SmoothPlastic')
