"""John T. Washington Center. Metric footprint a308490434.
Local x runs from the west portico to the angled east plaza.
Y is positive into the campus store. See references/washington.json.
"""
from math import sin,cos,pi,sqrt
from random import Random
import shapely as S
from commons_geometry import Site,xy,polar,site_polygon,rgb

key='a308490434'
O=-190.92704230538536-139.93141199020533j
U=polar(.452)
brick='985942'
buff='e9debf'
cream='f4efdb'
sash='939993'
charcoal='36383a'
gold='edc468'
oak='b98049'
floor=.144
def world(p):return O+U*p
def local(p):return (p-O)/U
def poly(pts):return site_polygon(O,U,pts)
def rect(x,y,X,Y):return poly([(x,y),(X,y),(X,Y),(x,Y)])
def passage():
 # w304987978 turns at the east end. w1559379727 connects to the library.
 return S.union_all([rect(-10,13.5,82,19.6),rect(18.51,-3,23.1,16.8),
     S.LineString([xy(world(z)) for z in (81+16.5j,94+5.83j)]).buffer(2.85)])

def light(obj,reach,power,color='ffeac5'):
 obj.setdefault('Children',[]).append(dict(ClassName='PointLight',Name='Warm wash',
  Properties=dict(Color=rgb(color),Range=reach*3.57,Brightness=power,Shadows=False)))

def rail(t,a,b,z,w,h,c,m='Concrete',name='Trim',**kw):
 t.box(name,*xy((a+b)/2),z,abs(b-a)+.01,w,h,c,m,axis=(b-a)/abs(b-a),**kw)

def clerestory(t,x,y,z):
 t.box('Brick reveal',x,y,z,.635,.082,.66,'553727','Brick')
 t.box('Glass block',x,y-.046,z+.055,.526,.052,.53,'67807b','Glass',Reflectance=.21)
 for d in (-.086,.086):
  t.box('Block mortar',x+d,y-.078,z+.057,.019,.019,.53,'a09280')
  t.box('Block mortar',x,y-.078,z+.315+d,.524,.022,.019,'a09280')
 t.box('Drip sill',x,y-.014,z-.028,.671,.24,.069,'754234','Brick')

def perimeter(s,g,fill):
 # The lower west storefront sits behind an open colonnade. Cut three
 # real openings in the exterior and a continuous slot in the flat roof.
 cut=rect(-10,12.14,-4.3,52.55).union(rect(18.55,-2,23.09,2))
 strip=poly([(74,-4),(97.3,19.3),(94.3,22.3),(71,-1)])
 cut=cut.union(poly([(74.82,-2.08),(95.86,18.96),(96.12,17.78),(75.28,-2.92)]))
 roof=g.difference(rect(-5.62,13.378,76.75,19.75))
 fill(roof.intersection(strip),5.987,.184,"bcb9ae","Concrete",.044)
 fill(roof.difference(strip),7.44,.257,'cac5b6','Concrete',.048)
 fill(g,floor,.109,'c9ba9f','Concrete',.034)
 for edge in S.get_parts(g.simplify(.22).boundary):
  pts=[complex(*p) for p in edge.coords]
  for a,b in zip(pts,pts[1:]):
   for segment in S.get_parts(S.LineString([xy(a),xy(b)]).difference(cut)):
    if segment.length<.11:continue
    c,d=[local(complex(*p)) for p in segment.coords]
    axis=(d-c)/abs(d-c)
    mid=(c+d)/2
    if g.covers(S.Point(*xy(world(mid-axis*.32j)))):axis=-axis
    t=s.child(*xy(mid),axis)
    w=segment.length
    t.box('Washington masonry',0,0,0,w+.07,.292,7.29,brick,'Brick',solid=True)
    t.box('Limestone coping',0,0,7.19,w+.12,.44,.254,buff)
    t.box('Flashing',0,0,7.433,w+.17,.502,.062,'79786d','Metal')
    t.box('Plinth',0,0,.045,w+.072,.344,.384,'7f4935','Brick')
    if w<4:continue
    n=max(1,round(w/5.12))
    for j in range(n):
     x=w*((j+.5)/n-.5)
     clerestory(t,x,-.171,5.39)
     if mid.imag>47 or mid.real>91:
      t.box('Brick pier',x-w/n*.45,-.205,.09,.57,.36,7.073,'894c36','Brick')
      continue
     span=min(2.94,w/n*.68)
     t.box('Punched opening',x,-.158,1.053,span+.19,.071,1.978,'58382e','Brick')
     t.box('Tinted window',x,-.205,1.157,span,.06,1.76,'304449','Glass',Reflectance=.14)
     for k in (-1,0,1):t.box('Sash',x+k*span/2,-.259,1.12,.062,.068,1.825,sash,'Metal')
     for z in (1.117,2.514,2.911):t.box('Rail',x,-.249,z,span+.102,.076,.058,sash,'Metal')
     t.box('Projected sill',x,-.198,1.021,span+.242,.341,.093,buff)
 # Transverse opening aligned to the path to the south.
 for x in (18.54,23.1):
  s.box('South return',x,5.87,.065,.231,12.158,4.06,brick,'Brick',solid=True)
  for i in range(3):
   s.box('Reveal',x,1.24+i*4.31,.125,.38,.43,3.93,buff)
 s.box('Passage soffit',20.825,5.694,3.922,4.73,12.41,.235,cream)
 s.box('South lintel',20.825,-.135,3.663,4.84,.56,3.642,brick,'Brick')
 s.box('South coping',20.825,-.194,7.192,4.728,.806,.245,buff)
 s.box('Passage fascia',20.825,-.421,3.497,4.94,.154,.656,buff)
 s.label('Passage name','WASHINGTON CENTER',20.825,-.522,3.815,4.342,.345,'443629',face='Back')
 for y in (2.18,6.05,9.79):
  fixture=s.cylinder('Downlight',20.825,y,3.857,.292,.075,'fff2d4','Neon')
  light(fixture,5,.56)
 for y in (1.15,3.83,6.51,9.19,11.87):
  s.box('Control joint',20.818,y,.132,4.32,.021,.017,'8b7d69')

def barrel(s):
 # Continuous corrugated light roof, with its axial purlins below the
 # translucent panels. The south clerestory is open above a brick parapet.
 x0,x1=-5.55,76.75
 length=x1-x0
 mid=(x0+x1)/2
 for side in (-1,1):
  y=16.565+side*3.228
  s.box('Arcade beam',mid,y,3.476,length,.432,.732,cream)
  s.box('Crown beam',mid,y,7.017,length,.46,.431,cream)
  s.box('Gutter',mid,y,7.424,length,.517,.113,'74736b','Metal')
  s.box('Arcade band',mid,y,4.184,length,.31,2.84 if side==1 else 1.216,brick,'Brick')
  s.box('Recessed soffit',mid,y+side*1.501,3.509,length,2.929,.21,'f2ebd8')
  for k in range(16):
   x=x0+length*(k+.5)/16
   if side==1:
    clerestory(s,x,y-.161,5.199)
    clerestory(s,x+1.71,y-.161,5.199)
   else:
    s.box('Sky opening return',x,y,4.15,.262,.424,2.909,cream)
   # Keep the path from the library open below these upper uprights.
   if side==1 or (abs(x-20.82)>2.72 and x>-.2):
    if side==1:s.cylinder('Round arcade column',x,y,.111,.49,3.39,cream,'Concrete',solid=True)
    else:s.box('Square arcade column',x,y,.111,.458,.485,3.39,buff,solid=True)
   if k%2==1 or side==1:
    s.box('Sconce bracket',x,y-side*.415,3.809,.152,.571,.176,sash,'Metal')
    s.cylinder('Silver sconce',x,y-side*.702,3.564,.34,.741,'898e8b','Metal')
    s.cylinder('Sconce rim',x,y-side*.702,3.55,.348,.058,charcoal)
    lamp=s.cylinder('Opal lens',x,y-side*.702,3.54,.278,.03,'fff1cd','Neon')
    if k%3==1:light(lamp,5.4,.48)
 def arc(i):
  a=(i/12-.5)*1.74
  return (16.565+sin(a)*4.222,4.666+4.222*cos(a))
 for j in range(13):
  y,z=arc(j)
  s.box('Purlin',mid,y,z-.067,length,.052,.074,'575854','Metal')
  if j==12:continue
  yy,zz=arc(j+1)
  s.rod('Vault glazing',(mid,y,z),(mid,yy,zz),.054,'c6e0e2','Glass',False,length,
        Transparency=.38,CastShadow=False)
  for k in range(33):
   x=x0+k*length/32
   s.rod('Vault rib',(x,y,z-.048),(x,yy,zz-.048),.106,'545750','Metal',False,.109 if k%2==0 else .061)
 for j in range(32):
  x=x0+(j+.5)*length/32
  s.box('Slab joint',x,16.56,.13,.021,11.21,.021,'8f8373')
 for y in (13.31,19.795):s.box('Soffit line',mid,y,.13,length,.024,.021,'918575')

 for x in (-5.548,76.748):
  for j in range(16):
   y=(j-7.5)*.389
   top=4.666+sqrt(4.222**2-y*y)
   bottom=7.147 if x<0 else 6.87
   s.box('Vault end light',x,16.565+y,bottom,.052,.389,top-bottom,'9dc1bf','Glass',Transparency=.36,CastShadow=False)
   s.box('Vault end bar',x,16.565+y-.189,bottom,.079,.032,top-bottom,'686967','Metal')
  if x>0:
   s.box('Bridge glass',x,16.56,4.15,.122,6.334,2.747,'a4c9c8','Glass',Transparency=.29)
   for j in range(22):
    s.box('Bridge light stile',x-.073,13.487+j*.29,4.13,.038,.022,2.774,cream)
   for j in range(10):s.box('Bridge light bar',x-.073,16.56,4.165+j*.296,.035,6.334,.023,cream)
   s.box('Bridge capping',x,16.56,6.815,.51,6.451,.359,cream)
   s.box('Bridge sill',x,16.56,3.64,.51,6.451,.576,buff)

def glass(t,x,w,base=.18,h=3.29):
 if w<.12:return
 n=max(1,round(w/1.51))
 t.box('Store window',x,0,base,w,.072,h,'759295','Glass',Transparency=.64,Reflectance=.06,solid=True,CastShadow=False)
 for i in range(n+1):
  t.box('Storefront stile',x+w*(i/n-.5),0,base,.074,.137,h,sash,'Metal')
 for z,k in [(base,.109),(base+1.012,.044),(base+h-.076,.081)]:
  t.box('Storefront rail',x,0,z,w,.142,k,'9daba8','Metal')

def shop(t,w,title,accent,opened=False,blade=False):
 # +y points into a retail unit. Leave a genuine 2.46 m pair of open leaves.
 for side in (-1,1):
  glass(t,side*(w*.25+.62),w*.5-1.24)
  x=side*1.238
  t.box('Entry jamb',x,0,.133,.101,.18,3.424,'a9b1ad','Metal')
  d=t.child(x,.021,1j*side) if opened else t.child(0,0)
  # Rotate the leaves into the shop about the two outside pivots.
  dx=.588 if opened else .588*side
  d.box('Entry lite',dx,0,.224,1.147,.052,2.25,'648489','Glass',Transparency=.62,Reflectance=.065,solid=True)
  for off in (-.551,.551):
   d.box('Door stile',dx+off,0,.183,.073,.105,2.328,'aeb4b0','Metal')
  for z,h in [(.168,.194),(1.14,.074),(2.443,.097)]:
   d.box('Push rail',dx,0,z,1.164,.107,h,'9ca8a9','Metal')
  d.cylinder('Door pull',dx+(.405 if opened else -side*.41),-.123,.941,.037,.477,'737c77')
  for z in (1.01,1.349):d.rod('Mount',(dx+(.405 if opened else -side*.41),-.122,z),(dx+(.405 if opened else -side*.41),0,z),.033,'747874')
 t.box('Entry glass',0,0,2.53,2.435,.097,.914,'445458','Glass',Transparency=.46)
 t.box('Transom',0,0,2.492,2.56,.203,.112,sash,'Metal')
 t.box('Tenant plaque',0,-.113,2.712,2.507,.095,.473,'252725','Metal')
 t.label('Tenant',title,0,-.176,2.95,2.253,.214,'f2d79f',face='Back')
 t.box('Shop head',0,0,3.447,w+.05,.2,.55,cream)
 t.box('Entry flooring',0,.965,.136,2.31,1.446,.021,'464747','Fabric')
 for x in (-w/2,w/2):
  t.box('Shop pier',x,0,.119,.288,.37,3.381,buff,solid=True)
 if blade:
  # Letter both sides for arrivals from either end.
  q=t.child(-w*.33,-.75,1j)
  q.box('Hanger',.617,0,2.97,.194,.135,.133,charcoal,'Metal')
  q.box('Blade',0,0,2.772,1.241,.077,.398,'272825','Metal')
  q.box('Brand line',0,0,2.77,1.243,.091,.036,accent,'Metal')
  for side in (-1,1):
   q.label('Blade name',title,0,.063*side,2.976,1.116,.142,cream,face='Front' if side==1 else 'Back')

def storefronts(s):
 # Public circulation follows mapped retail points, not inferred lease lines.
 s.box('West porch floor',-3.917,33.989,.06,3.572,36.714,.08,'d1c5ae')
 s.box('Store ceiling',19.894,37.366,4.28,44.21,29.94,.22,'56524d')
 s.box('Bookstore end',41.94,37.318,.081,.233,29.956,4.42,'bdac91',solid=True)
 s.box('Store back',19.904,45.316,.081,44.12,.255,4.48,'e3d8c3',solid=True)
 s.box('Store bulkhead',19.964,22.494,3.501,44.284,.292,1.032,'d8c7b0')
 for x,w,name in [(3.12,10.46,'UCF CAMPUS STORE'),(17.25,17.8,'UCF CAMPUS STORE'),(33.991,15.68,'UCF CAMPUS STORE')]:
  shop(s.child(x,22.49),w,name,gold,True)
 # Bank counters and card services south of the long concourse.
 services=[(4.55,8.81,'COMMUNITY OUTREACH','90663d'),(13.715,9.39,'FAIRWINDS','305b74'),
           (28.14,9.87,'ADDITION FINANCIAL','96413a'),(37.661,9.08,'REVAMP','4e4b43'),
           (48.185,11.87,'CARD SERVICES MOVED','b68638')]
 for i,(x,w,title,color) in enumerate(services):
  t=s.child(x,10.72,-1)
  shop(t,w,title,color,title=='REVAMP',i!=4)
  t.box('Back wall',0,4.993,.13,w,.193,3.61,'ded4bc',solid=True)
  t.box('Office ceiling',0,2.51,3.675,w,5.1,.207,cream)
  for end in (-1,1):t.box('Lease wall',end*w/2,2.48,.12,.208,5.081,3.687,'d9d3c0',solid=True)
  if title=='REVAMP':
   revamp(t,w)
   continue
  if i==4:
   former_cards(t,w)
   continue
  t.box('Identity panel',0,4.815,.14,w*.66,.171,3.492,color)
  t.label('Office name',title,0,4.706,2.232,w*.509,.433,cream,face='Back')
  for sign in (-1,1):
   v=t.child(sign*w*.239,2.63)
   v.box('Service desk',0,0,.149,2.53,.682,.953,oak,'Wood')
   v.box('Service top',0,0,1.076,2.64,.807,.08,'f1eee8','Marble')
   v.box('Kick',0,-.347,.152,2.52,.026,.148,charcoal)
   v.box('Display arm',0,0,1.156,.091,.084,.272,sash,'Metal')
   v.box('Display',0,0,1.286,.604,.092,.371,charcoal)
   light(v.box('Office strip',0,-.352,3.644,1.612,.186,.039,'fff9da','Neon'),4.61,.41)
 # Card readers and private rooms remain display-only. No personal data.
 s.box('Service return',11.992,10.72,3.437,24.052,.288,.31,buff)
 s.box('Store arcade end',-2.115,21.116,.078,.217,2.87,3.5,buff,solid=True)
 for a,b in [(42,60.64),(60.64,65.15)]:
  s.box('Arcade brickwork',(a+b)/2,22.47,.053,b-a,.268,4.125,brick,'Brick',solid=True)
  s.box('Arcade base',(a+b)/2,22.297,.145,b-a,.158,.224,'6d4534','Brick')
 s.box('South masonry',59.625,10.72,.02,11.025,.286,3.868,brick,'Brick',solid=True)
 # Folded storefront facing the elbow at the eastern end.
 shop(s.child(71.91,10.72,-1),13.55,"Domino's",'0076aa',True,True)
 shop(s.child(73.51,22.49),16.732,'Chick-fil-A','be2037',True,True)
 for x in (65.19,78.652):
  s.box('Pizza return',x,6.165,.128,.181,9.171,3.991,brick,'Brick',solid=True)
 rail(s,92.11+15.331j,95.595+18.831j,.065,.261,5.893,brick,'Brick','East return',solid=True)
 s.box('Pizzeria ceiling',71.88,6.225,3.911,13.546,9.125,.214,'e7d6bc')
 s.box('Dining ceiling',80.35,30.08,3.948,30.172,16.917,.216,'dbceb9')
 s.box('Dining room end',65.155,30.571,.129,.24,16.401,4.192,brick,'Brick',solid=True)
 s.box('Dining room back',80.35,38.057,.118,30.328,.25,4.133,'c4a486',solid=True)
 s.box('Dining side',81.81,21.268,.114,.231,2.453,4.07,brick,'Brick',solid=True)
 rail(s,81.81+20.06j,92.11+15.331j,.15,.229,3.969,brick,'Brick','Dining corner',solid=True)
 rail(s,78.652+10.72j,83.292+6.427j,.08,.221,3.956,brick,'Brick','Pizza corner',solid=True)
 # Brick returns above the glazing close the space behind the upper bands.
 for y in (10.722,22.494):s.box('Upper gallery',38.451,y,3.736,80.93,.246,3.565,brick,'Brick')

def west(t):
 # Frontage in west elevation coordinates. Open square bay and gable in
 # front of the long west glass return. Round columns carry the entablature.
 s=t.child(-5.411,16.64,-1j)
 # The -y side faces outward (west). Negative local x runs toward the store.
 glass(s.child(0,3.296),-19.98,31.148)
 for z,h,d,c in [(3.438,.754,3.517,buff),(4.19,2.79,.282,brick),(6.958,.396,.443,buff),(7.322,.121,.59,'71665a')]:
  s.box('West course',-19.992,1.631 if d>1 else .074,z,31.269,d,h,c,'Brick' if c==brick else 'Concrete')
 for j in range(10):clerestory(s,-6.22-j*3.034,-.095,4.629)
 for j in range(7):
  x=-4.69-j*5.062
  s.cylinder('Porch column',x,.069,.09,.626,3.461,cream,'Concrete',solid=True)
  s.cylinder('Porch capital',x,.069,3.382,.677,.096,buff,'Concrete')
 s.label('West lettering','John T. Washington Center',-19.533,-.144,6.119,15.618,1.038,'d6a353',font='Garamond',face='Back')
 for x in (-4.062,4.062):
  s.box('Gable pier',x,-.397,.13,.694,.64,3.791,buff,solid=True)
  s.box('Porch trim',x,-.397,3.449,.801,.771,.297,cream)
  s.box('Return beam',x,2.109,3.659,.671,5.564,.69,cream)
 s.box('West header',0,-.394,3.67,8.859,.647,.743,cream)
 s.box('Gable wall',0,-.389,4.39,8.169,.374,1.349,brick,'Brick')
 # Infill below the sloping roof without a solid panel over the passage.
 for i in range(42):
  x=(i-20.5)*.195
  h=2.102*(1-abs(x)/4.13)
  s.box('Brick pediment',x,-.389,5.72,.197,.372,h,brick,'Brick')
 for d in (-1,1):
  s.rod('Gable apron',(4.48*d,-.404,5.616),(0,-.404,7.956),.307,cream,'Concrete',False,.695)
  s.rod('Standing seam',(4.53*d,1.68,5.756),(0,1.68,8.087),.091,'807668','Metal',False,5.421)
  for i in range(13):
   y=-.941+i*.428
   s.rod('Roof rib',(4.53*d,y,5.821),(0,y,8.156),.063,'ada089','Metal',False,.049)
 s.label('University mark','UCF',0,-.618,5.536,1.693,.746,gold,face='Back')

def painting(t,name,coords,color,layer):
 # Flat polygonal paint in the plane of the wall. Wedges carry the native
 # brick normal map, without downloaded textures or external image IDs.
 surface=S.Polygon(coords)
 if not surface.is_valid:surface=surface.buffer(0)
 for tri in S.get_parts(S.constrained_delaunay_triangles(surface)):
  a,b,c=[complex(*q) for q in list(tri.exterior.coords)[:3]]
  if max(abs(c-a),abs(c-b))>abs(a-b):
   a,b,c=(a,c,b) if abs(c-a)>abs(c-b) else (c,b,a)
  v=(b-a)/abs(b-a)
  foot=a+v*((c-a)/v).real
  if abs(c-foot)<.016:continue
  up=(c-foot)/abs(c-foot)
  for end in (a,b):
   if abs(foot-end)<.016:continue
   back=(foot-end)/abs(foot-end)
   sign=up.real*back.imag-up.imag*back.real
   u=t.u
   rot=[u.imag*sign,u.real*up.real,u.real*back.real,0,up.imag,back.imag,
        u.real*sign,-u.imag*up.real,-u.imag*back.real]
   p=(end+c)/2
   t.add(name,p.real,-.011*layer,p.imag,(.019,abs(c-foot),abs(foot-end)),color,
         'Brick',rot=rot,cls='WedgePart',CastShadow=False)

def portrait(t):
 # Original graphic study of Dr Washington, jacket and gold tie. Facets
 # are laid out by hand, separate from the actual artwork on the plaza.
 def shape(layer,c,*points):painting(t,'Portrait paint',points,c,layer)
 ink='29272c'
 shape(1,'333846',(0,.02),(.17,1.35),(1.83,2.28),(3.28,2.27),(5.19,1.28),(5.26,.02))
 shape(2,'555d6a',(.08,.04),(.23,1.28),(1.85,2.15),(2.03,.04))
 shape(2,'e3dacc',(1.39,1.96),(3.42,2.14),(3.79,1.66),(2.82,.02),(2.29,.02))
 shape(3,'b27628',(2.09,1.41),(2.58,1.68),(2.95,1.47),(2.71,1.08),(2.92,.02),(2.25,.02),(2.41,1.1))
 shape(4,'ebbb48',(2.19,1.39),(2.69,1.5),(2.54,1.09),(2.66,.02),(2.3,.02),(2.46,1.1))
 shape(4,'fff6dd',(1.53,1.99),(1.86,2.28),(2.5,1.73),(1.98,1.08))
 shape(4,'fffbeb',(2.57,1.74),(3.43,2.38),(3.56,1.75),(3.06,1.14))
 shape(3,ink,(1.44,2.09),(.84,1.26),(1.32,1.17),(1.05,.9),(2.17,.05),(2.36,.05))
 shape(3,'515465',(3.51,2.14),(4.14,1.25),(3.78,1.15),(4.06,.85),(2.91,.04),(2.77,.04))
 shape(5,ink,(1.01,3.62),(.93,4.31),(1.17,4.9),(1.74,5.48),(2.51,5.71),(3.27,5.58),(3.85,5.07),(4.12,4.49),(3.96,3.18),(3.41,2.51),(1.64,2.46))
 shape(6,'724435',(.97,3.17),(.88,3.63),(1.12,3.69),(1.31,4.37),(1.94,4.91),(2.92,4.9),(3.55,4.39),(3.79,3.59),(4.04,3.68),(3.97,3.04),(3.64,2.82),(3.39,2.24),(2.81,1.77),(2.23,1.75),(1.64,2.18),(1.25,2.97))
 shape(7,'b8734d',(1.22,3.71),(1.45,4.45),(2.11,4.88),(2.85,4.84),(3.48,4.31),(3.29,3.66),(3.69,3.26),(3.03,2.12),(2.59,1.91),(2.03,2.03),(1.49,2.53))
 shape(8,'d49b65',(1.38,4.12),(1.69,4.58),(2.21,4.76),(2.79,4.61),(2.58,4.05),(2.13,3.76),(1.82,3.99))
 shape(8,'8d4d3c',(3,4.68),(3.53,4.3),(3.36,3.73),(2.47,3.64),(2.78,3.98))
 for x in (1.79,2.955):
  shape(9,'48302d',(x-.481,3.63),(x-.26,3.851),(x+.14,3.876),(x+.426,3.72),(x+.332,3.61),(x,3.71))
  shape(9,'f1dcb7',(x-.302,3.495),(x-.09,3.613),(x+.12,3.61),(x+.307,3.516),(x+.03,3.424))
  shape(10,ink,(x-.13,3.588),(x+.048,3.614),(x+.09,3.473),(x-.033,3.411),(x-.141,3.49))
  shape(11,'fff3ca',(x-.075,3.574),(x-.017,3.576),(x-.036,3.526))
 shape(10,'d9a473',(2.25,3.7),(2.416,3.49),(2.489,3.079),(2.177,3.016))
 shape(11,'57332b',(1.976,3.013),(2.108,3.132),(2.39,3.011),(2.66,3.129),(2.813,3.004),(2.4,2.902))
 shape(10,'e5a76e',(1.37,3.205),(1.707,3.301),(1.992,3.15),(1.573,2.79))
 shape(10,'dc965e',(2.788,3.172),(3.33,3.367),(3.481,3.21),(3.176,2.79))
 shape(11,ink,(1.532,2.46),(1.743,2.788),(2.207,2.936),(2.449,2.876),(2.658,2.922),(3.068,2.803),(3.335,2.494),(2.734,2.676),(2.238,2.677))
 shape(12,'733727',(1.605,2.548),(2.391,2.609),(3.148,2.566),(2.811,2.251),(2.411,2.186),(1.984,2.298))
 shape(13,'fff2cf',(1.78,2.552),(2.414,2.547),(3.03,2.556),(2.705,2.366),(2.18,2.372))
 shape(13,'dc9266',(2.113,2.109),(2.617,2.149),(2.806,2.061),(2.489,1.926),(2.17,1.983))

def color_band(t,length,h):
 # Original abstract ribbon. Each continuous offset is in the wall plane.
 t.box('Blue ground',length/2,.051,0,length,.093,h,'5397bc','Brick')
 rng=Random(1979)
 for j in range(13):
  a=length*j/13
  b=length*(j+1)/13
  d=h*(.2+.53*rng.random())
  painting(t,'Painted band',[(a,0),(b,0),(b,d),(a,h*.34)],
           ['d98939','16717b','ddab36','54888e','477298','395279'][j%6],1)
  painting(t,'Upper ribbon',[(a,h),(b,h),(b,h*.68),(a,h*.89)],
           ['317095','1c4d69','62b5cb','da963c','1d334c'][j%5],2)
 for i in range(6):
  x=(i+.12)*length/6
  painting(t,'Stroke',[(x,h*.12),(x+.039*length,h*.46),(x+.088*length,h*.2),(x+.057*length,h*.41)],
           'ffca52' if i%2 else 'de6242',3)

def east(s):
 # The eastern face is diagonal, perpendicular to the exiting footway.
 t=s.child(88.096,10.714,polar(pi/4))
 t.box('East soffit',-3.811,2.576,3.414,27.79,5.197,.294,'e6dbbe')
 t.box('Mural frieze',-4.121,.146,3.529,18.96,.486,2.454,brick,'Brick')
 t.box('Portrait pier',7.981,.107,.066,5.297,.525,5.939,'f0ebe2','Brick',solid=True)
 t.box('Return pier',-15.912,.116,.053,4.567,.521,5.952,brick,'Brick',solid=True)
 portrait(t.child(5.348,-.17,z=.105))
 color_band(t.child(-13.62,-.189,z=3.612),18.964,2.346)
 t.box('Name ground',-4.206,-.254,3.971,16.819,.039,1.129,'4c7597','Brick')
 t.label('Plaza inscription','DR. JOHN T. WASHINGTON CENTER',-4.206,-.304,4.536,16.202,.934,'fff8e7',face='Back')
 t.box('Parapet cap',-3.831,.106,5.99,29.014,.671,.106,'e5e0cd')
 for x in (-12.831,-7.956,-3.932,3.294):
  t.cylinder('East column',x,1.17,.118,.493,3.341,buff,'Concrete',solid=True)
  t.cylinder('Column drum',x,1.17,3.319,.546,.132,cream,'Concrete')
 for dx in (-12,-5,1):
  light(t.cylinder('Entrance can',dx,2.37,3.383,.243,.042,'ffefce','Neon'),5.1,.41)
 # Slab returns to the second storey behind the low entrance.
 t.box('Roof setback',-3.5,3.86,5.762,27.535,.321,1.716,brick,'Brick')
 t.box('Setback coping',-3.5,3.862,7.444,27.642,.474,.087,buff)

def bookcase(t,seed,rows=4):
 rng=Random(seed+4789)
 t.box('Shelf carcass',0,0,.034,3.626,.61,rows*.317+.094,'735337','Wood',solid=True)
 palette=['d9c9aa','894b44','2c444b','bec2b4','b5843c','62848d','404656','a45d32','425a48']
 for j in range(rows):
  z=.123+j*.317
  t.box('Maple shelf',0,0,z-.046,3.692,.901,.049,'bf9362','Wood')
  # Group copies of a title with uneven heights, jacket bands and face-outs.
  for side in (-1,1):
   for k in range(9):
    x=(k-4)*.397
    h=rng.uniform(.205,.267)
    c=rng.choice(palette)
    t.box('Textbooks',x,.351*side,z,.384,.134,h,c,'SmoothPlastic',CastShadow=False)
    if (k+j+seed)%3==1:
     t.box('Jacket band',x,.423*side,z+h*.71,.382,.017,.027,'d9c390',CastShadow=False)
    if (k+j)%5==3:
     t.box('Face out',x,.437*side,z,.192,.061,.26,rng.choice(palette),CastShadow=False)
     t.box('Title',x,.473*side,z+.142,.134,.017,.039,cream,CastShadow=False)
 t.box('Shelf crown',0,0,.1+rows*.317,3.734,.926,.061,'b88758','Wood')

def apparel(t,color):
 t.box('Retail island',0,0,.029,2.451,1.173,.688,'613f2e','Wood',solid=True)
 t.box('Oak island top',0,0,.701,2.56,1.228,.06,oak,'Wood')
 for i in range(5):
  for side in (-1,1):
   count=2+(3*i+side)%4
   for k in range(count):
    t.box('Folded tees',(i-2)*.475,side*.289,.772+.052*k,.423,.483,.053,color if k%3 else 'eee8dc','Fabric')
   t.box('College stripe',(i-2)*.475,side*.289,.77+.052*count,.327,.093,.017,'b79644','Fabric')

def foxtail(s):
 # UCF Bookstore gallery, looking north with the long glazing at left.
 # Leave the mapped storefront approach at x=3.12 open to the service bar.
 t=s.child(0,0,z=floor)
 from union_dining import register
 grain=('ad805b','826348','67483a','ac8a69','927153','665140','be9769','7c593b')
 def clad(q,width,height,start,seed):
  rows=round(height/.185)
  for j in range(rows):
   q.box('Reclaimed oak',0,0,start+height*j/rows,width,.054,height/rows-.009,grain[(seed+3*j+j//4)%8],'Wood')
 def bentwood(x,y,d,high=False):
  v=t.child(x,y,d)
  h=.717 if high else .43
  v.box('Foxtail stool' if high else 'Café chair',0,0,h,.456,.437,.056,'554137','Fabric',solid=True,cls='Seat',CanTouch=False)
  for a in (-1,1):
   for b in (-1,1):
    v.rod('Tubular steel',(a*.237,b*.24,.019),(a*.171,b*.166,h+.017),.028,'252524')
   v.rod('Bow frame',(a*.182,-.164,h),(a*.231,-.268,h+.457),.033,'231f1d')
  if high:v.rod('Stool rail',(-.213,.216,.273),(.213,.216,.273),.034,'34302c')
  v.rod('Bentwood back',(-.211,-.25,h+.319),(.211,-.25,h+.319),.208,'a97c53','Wood',False,.046)
  for a in (-1,1):
   v.box('Wood return',a*.207,-.223,h+.218,.081,.041,.201,'a97c53','Wood',axis=polar(a*.49))
 def top(x,y,w,depth,h,col):
  t.box('Cafe top',x,y,h,w,depth,.061,col,'Wood',solid=True)
  t.box('Table edging',x,y,h-.035,w-.011,depth-.011,.037,'433631')
  for a in (-1,1):
   for b in (-1,1):t.box('Cafe table leg',x+a*(w/2-.103),y+b*(depth/2-.103),.025,.054,.054,h-.032,'333031','Metal')
 for i,y in enumerate([25.609,29.373,33.137]):
  top(-1.593,y,.668,3.298,1.047,'ac7953')
  for k in range(4):bentwood(-.951,y+(k-1.5)*.784,1j,True)
 for x,ys in [(1.152,[25.597,28.528,31.557]),(5.288,[25.81,28.654,31.498])]:
  for j,y in enumerate(ys):
   top(x,y,1.509,.79,.722,'d7cfc0' if j==1 else '956947')
   for a in (-1,1):
    for b in (-1,1):bentwood(x+.391*a,y+.754*b,-b)
 # High worktop beside the bookshop. A wider shared oak table near the doors.
 top(8.12,29.452,.825,5.107,1.046,'ded8c9')
 for i in range(6):
  for d in (-1,1):bentwood(8.12+d*.751,27.41+i*.818,1j*d,True)
 top(8.205,24.875,2.709,.994,.723,'845734')
 for k in range(4):
  for d in (-1,1):bentwood(7.11+k*.732,24.875+d*.847,-d)
 # Recessed seats between the timber-clad piers and dark transom trusses.
 for x in (10.554,13.128):
  for y in (26.19,29.583):
   t.box('Cafe column',x,y,.012,.732,.732,4.102,'3c4141',solid=True)
   for i in range(4):clad(t.child(x,y,1j**i).child(0,-.386),.782,2.292,.038,i+int(x+y))
  t.box('Cafe bench',x,27.886,.18,.749,2.572,.243,'412e25','Fabric',solid=True)
  for i in range(3):
   v=t.child(x,27.038+i*.848,1j if x<12 else -1j)
   v.box('Leather ottoman',0,0,.423,.834,.738,.119,'624c41','Fabric',solid=True,cls='Seat',CanTouch=False)
   v.box('Welt',0,0,.508,.835,.743,.019,'86725f','Fabric')
  t.box('Transom',x,27.889,3.036,.094,2.673,.085,sash,'Metal')
  for j in (-1,1):t.rod('Cross brace',(x,26.55,3.564+j*.481),(x,29.223,3.564-j*.481),.091,sash,'Metal',False,.077)
 # Black tile, four framed chalk menus, timber fascia and espresso counter.
 bar=t.child(3.695,36.633)
 b=bar.box
 b('Cafe back',0,2.067,.016,9.23,.174,4.123,'272626',solid=True)
 for i in range(16):b('Subway tile joint',0,1.965,.964+.123*i,9.084,.016,.016,'57534d')
 b('Backbar',0,1.624,0,9.029,.664,1.027,'584236','Wood')
 b('Bar case',0,0,.017,9.107,.858,.946,'3d342a','Wood',solid=True)
 b('Solid surface',0,0,.961,9.254,1.04,.072,'e7e0cf','Marble',solid=True)
 clad(bar.child(0,-.453),9.113,.833,.091,1)
 for x in (-4.394,4.394):
  b('Bar post',x,.329,.094,.619,1.753,3.369,'604a38','Wood',solid=True)
  clad(bar.child(x,-.575),.643,2.585,.021,int(x))
 b('Wood fascia',0,-.03,2.61,9.453,1.195,1.508,'5a4132','Wood')
 for j in range(3):clad(bar.child((j-1)*3.151,-.655),3.142,1.503,2.607,j+2)
 bar.label('Coffee script','Foxtail',-.634,-.723,3.196,2.664,.763,'fff7e6','Garamond','Back')
 bar.label('Coffee caption','C O F F E E   C O.',-.643,-.719,2.918,2.344,.254,'fff6e6',face='Back')
 bar.rod('Roundel',(1.49,-.696,3.383),(1.49,-.741,3.383),1.131,'f4eddf')
 for i in range(10):
  def point(k):return (1.008+.096*k,-.779,3.411+.149*sin(.587*k))
  bar.rod('Coffee flourish',point(i),point(i+1),.068,'47352a')
 for j,word in enumerate(['ESPRESSO','COFFEE','TEA','SPECIALTY']):
  u=bar.child((j-1.5)*1.279,1.904)
  u.box('Menu frame',0,0,1.469,1.104,.104,1.111,'ac8159','Wood')
  u.box('Chalkboard',0,-.06,1.513,1.008,.029,1.019,'242423')
  u.label('Drinks',word,0,-.092,2.309,.919,.139,'eee7d4',face='Back')
  for k in range(7):
   u.box('Chalk',-.084,-.086,1.61+.091*k,.637-.061*((j+k)%3),.016,.022,'d7cebd')
   u.box('Price',.366,-.086,1.61+.091*k,.077,.016,.024,'eae3d8')
 for x in (-3.149,2.629):
  register(bar,x,0,1.041)
  for i in range(4):bar.cylinder('Cups',x-.582+.152*i,1.57,1.039,.122,.343+.049*(i%2),cream)
 b('Espresso machine',-.463,1.576,1.034,1.283,.548,.537,'858684','Metal')
 for i in (-1,0,1):
  bar.cylinder('Brew head',-.46+.343*i,1.264,1.34,.139,.133,'272728')
  bar.cylinder('Coffee cup',-.46+.343*i,1.291,1.032,.141,.155,'ede6da')
 for x in (-2.72,-1.862,-.98,.987,1.865,2.714):
  bar.cylinder('Bulb cord',x,-.226,2.066,.025,.553,'2a2825')
  bar.cylinder('Socket',x,-.226,1.979,.071,.097,'8b6842')
  bulb=bar.ball('Filament lamp',x,-.226,1.893,.113,.152,.113,'ffdb99','Neon')
  if abs(x)>2:light(bulb,8,.42,'ffcc82')
 for i in range(8):
  x=-1.499+i*1.552
  t.box('Dark ceiling baffle',x,29.197,3.734,.133,12.865,.392,'342d28','Wood')
  if i%2:continue
  for y in (25.612,30.13,34.363):
   t.cylinder('Light stem',x,y,3.283,.023,.501,charcoal)
   t.cylinder('Black shade',x,y,3.132,.433,.163,'292824')
   light(t.cylinder('Warm diffuser',x,y,3.115,.381,.019,'ffefd5','Neon'),8,.42)


def bookstore(s):
 from union_space import planter
 t=s.child(0,0,z=floor)
 foxtail(s)
 for x,y in [(1.31,23.54),(9.8,35.55),(14.638,24.21),(38.99,23.7)]:
  planter(t,x,y,r=.396,tall=1.47)
 for j in range(3):
  for i in range(3):
   bookcase(t.child(15.292+6.245*i,32.918+4.569*j,1j),i+4*j)
 for j in range(3):
  for i in range(3):
   color=['2e3034','e4ae34','343431'][(j+i)%3]
   apparel(t.child(22.126+4.107*i,25.48+j*2.428,polar(.105)),color)
 for x,words in ((16.32,'COURSE MATERIALS'),(25.8,'GENERAL READING'),(35.7,'KNIGHTS GEAR')):
  for dx in (-1.39,1.39):t.cylinder('Sign cable',x+dx,31,3.255,.022,.953,charcoal)
  t.box('Wayfinding panel',x,31,2.636,3.929,.093,.633,'252525')
  t.label('Store section',words,x,30.934,2.985,3.492,.263,'e8c067',face='Back')
  t.box('Gold edge',x,31,2.636,3.933,.102,.052,'e4b245')
 for x in (10.5,18.93,28.631,38.49):
  for y in (28.54,37.231):
   if x==10.5 and y==28.54:continue
   t.box('Timber post',x,y,0,.391,.391,4.164,'8a5938','Wood',solid=True)
   t.box('Post shoe',x,y,0,.426,.426,.258,charcoal,'Metal')
 for y in (25.78,30.128,35.326,40.433,44.05):
  for x in (3,12,21,30,38):
   if x in (3,12) and y<36:continue
   light(t.box('Store luminaire',x,y,3.946,3.82,.213,.072,'fff5db','Neon'),7.4,.66)
 for x in (13.584,19.476,25.392,31.28,37.3):
  t.box('Display panel',x,45.054,0,5.801,.215,4.11,'3a3835')
  for k in range(4):
   t.box('Stock shelf',x,44.67,.452+k*.701,5.72,.556,.065,oak,'Wood')
   for j in range(10):
    t.box('Boxed merchandise',x+(j-4.5)*.541,44.704,.529+k*.701,.482,.412,.328,['dfd2b2','ac7a4b','70604d','38312a'][(j+k)%4])
 # Circular blade on the round column nearest the bookstore café.
 q=t.child(2.19,19.003,1j)
 q.box('Sign arm',.453,0,3.064,.883,.078,.074,charcoal,'Metal')
 for y,d,c in [(0,.866,'222725'),(.057,.817,cream),(-.057,.817,cream),(.078,.778,'292929'),(-.078,.778,'292929')]:
  q.rod('Coffee blade',(0,y-.016,2.847),(0,y+.016,2.847),d,c)
 for direction in (-1,1):
  front='Front' if direction==1 else 'Back'
  q.label('Coffee mark','Foxtail',0,direction*.109,2.909,.642,.197,cream,'Garamond',front)
  q.label('Coffee mark','COFFEE CO.',0,direction*.109,2.732,.503,.069,cream,face=front)

def dining(s):
 from union_dining import counter,cafe_table,chair
 from union_space import planter
 t=s.child(0,0,z=floor)
 counter(t,72.016,4.956,-1,9.127,"Domino's",'096698',['PIZZA','SIDES','DRINKS'])
 counter(t,77.59,34.846,1,12.04,'Chick-fil-A','9c2334',['ENTRÉES','SALADS','BEVERAGES'])
 for x,y in [(67.361,8.87),(76.446,8.841),(68.317,25.262),(68.317,28.386),(68.317,31.51),(68.317,34.634),(78.86,25.181),(78.86,28.57)]:
  cafe_table(t,x,y,polar(y*.69),.437)
 for j in range(6):
  y=21.73+j*2.632
  q=t.child(92.953,y,1j)
  q.box('Banquette back',0,-1.162,.139,2.622,.186,1.014,'683732','Fabric',solid=True)
  q.box('Banquette base',0,-.725,.016,2.616,.629,.363,'452e29','Wood',solid=True)
  for dx in (-.632,.632):
   q.box('Booth seat',dx,-.734,.371,1.249,.658,.113,'9e5744','Fabric',solid=True,cls='Seat',CanTouch=False)
   q.cylinder('Table foot',dx*.56,0,.012,.399,.05,charcoal)
   q.cylinder('Pedestal',dx*.56,0,.051,.069,.697,charcoal)
   chair(q,dx*.68,.79,-1,'3a3832','Dining chair')
  q.box('Dining surface',0,0,.74,1.677,.786,.064,'c59a72','Wood',solid=True)
 for i in range(3):
  for j in range(3):
   q=t.child(82.19+j*3.195,23.85+i*4.268,1j)
   q.cylinder('Pedestal',0,0,.028,.12,.731,'4b4a46')
   q.box('Café top',0,0,.736,1.54,.832,.052,'d0ab82','Wood',solid=True)
   for side in (-1,1):
    for d in (-1,1):chair(q,d*.391,side*.806,-side,'9c3334' if j%2 else '423733','Dining chair')
 for x,y in [(66.246,23.63),(80.628,23.65),(90.136,36.929),(86.72,19.94)]:planter(t,x,y,r=.481,tall=1.922)
 for y in (24.679,29.428,34.252):
  for x in (69.22,75.8,82.32,89.52):
   light(t.cylinder('Dining disk',x,y,3.728,.435,.075,'ffefce','Neon'),6.42,.76)
 for x in (68.285,72.342,76.56):
  light(t.cylinder('Dining disk',x,8.468,3.667,.409,.112,'fff6e6','Neon'),5.67,.63)

def furnishings(s):
 from union_gardens import bench
 from union_space import broadleaf
 for j,x in enumerate((10.8,31.4,52.36,67.43)):
  broadleaf(s,x,17.961,.149,.628,2.818+.269*(j%3),'ae7355',24+j,solid=True)
 for x,y,d in [(7.67,21.451,-1),(12.46,21.451,-1),(47.37,21.51,-1),(55.32,21.51,-1),(58.2,11.48,1),(62.43,11.48,1)]:
  t=s.child(x,y,d)
  bench(t)
  for j in range(5):t.box('Bench back',0,-.286,.606+j*.09,2.153,.042,.073,'4a4239','Wood')
  for a in (-.891,.891):t.box('Back strap',a,-.312,.434,.058,.076,.547,charcoal,'Metal')
 for x,y in ((13.87,21.52),(46.13,11.61),(56.84,21.461),(77.2,11.74)):
  s.cylinder('Bin',x,y,.146,.56,.852,'272a2c',solid=True)
  s.cylinder('Top',x,y,.979,.591,.107,'4e5354')
  s.cylinder('Slot',x,y,1.081,.361,.018,'1b1b1a')
 color_band(s.child(-4.941,19.514,z=3.503),17.289,.639)
 for x,y,d,words in [(8.867,20.96,1,'UCF CAMPUS STORE'),(50.61,12.574,-1,'MOVED TO VPI'),(70.945,20.891,1,'PICKUP')]:
  t=s.child(x,y,d)
  t.cylinder('Stanchion base',0,0,.149,.391,.035,'29292a')
  t.cylinder('Stanchion',0,0,.176,.04,1.061,'2d302e')
  t.box('Notice frame',0,0,1.082,.574,.058,.681,'333639')
  t.box('Notice',0,-.036,1.104,.529,.021,.622,'f6efdc')
  t.label('Notice title',words,0,-.064,1.589,.482,.121,'343239',face='Back')
  for i in range(5):t.box('Notice print',-.021,-.062,1.215+.054*i,.394-i%2*.05,.016,.019,'988e7a')

def build(put,parts,fill,g,areas):
 s=Site(put,parts,O,U)
 perimeter(s,g,fill)
 library_plaza(s,g,fill)
 south_walk(s,g,fill,areas)
 barrel(s)
 east(s)
 west(s)
 storefronts(s)
 furnishings(s)
 bookstore(s)
 dining(s)

def library_plaza(s,g,fill):
 # The historic plan places both wings on one level pad. Follow the mapped
 # curved pedestrian route and the two existing oak centers, keeping the
 # accessible branch and all four exits unobstructed.
 from tower_court import shrub
 from plaza_landscape import tuft
 rng=Random(8081)
 centers=(96.91+2.59j,104.10+10.77j)
 def circle(v,r):return S.Point(*xy(world(v))).buffer(r,quad_segs=11)
 island,grove=[circle(q,r) for q,r in zip(centers,(2.306,1.909))]
 # Separate exposed fields of paving rather than stacking coplanar faces.
 plaza=poly([(74.94,-2.115),(95.63,18.618),(98.69,17.061),(106.9,19.38),
             (111.72,15.16),(108.17,4.99),(105.81,1.38),(100.76,-2.81),
             (96.63,-4.86),(94.32,-6.06),(89.42,-2.24),(87.08,-3.132),
             (85.12,-6.91),(83.77,-6.43),(81.68,-4.98),(77.16,-5.511)]).difference(g)
 arc=S.LineString([xy(world(q)) for q in (88.1+2.2j,92.9-.1j,97.4-.8j,102.3+1.4j,106.3+5.3j,109.2+15.7j)])
 pavers=arc.buffer(1.49,quad_segs=6).intersection(plaza)
 curb=arc.buffer(1.64,quad_segs=6).intersection(plaza)
 # The native footways are 116 mm above the pad. Keep the finish beneath
 # the door threshold but clear of pedestrian slabs at 1:1 scale.
 fill(plaza.difference(curb.union(island).union(grove)),.13,.106,'d5cbb7','Concrete',.013)
 fill(pavers,.131,.101,'ac745f','Pavement',.015)
 fill(curb.difference(pavers),.132,.099,'ddd3bf','Concrete',.014)
 t=s.child(88.096,10.714,polar(pi/4))
 for j in range(9):
  x=-13.17+2.756*j
  depth=min(6.05,1.42+(x+13.17)*.615)
  t.box('Plaza joint',x,-depth/2,.114,.022,depth,.02,'a0937e')
 # Paving on the other side continues into the west arcade.
 fill(poly([(-5.54,12.24),(-5.48,23.22),(-8.07,22.27),(-12.41,17.937),(-12.84,15.062),(-8.04,12.054)]).difference(g),.133,.118,'c9bfa9','Concrete',.042)
 for idx,(q,r,shape) in enumerate([(centers[0],2.306,island),(centers[1],1.909,grove)]):
  fill(shape,.157,.122,'584737','Ground',.013)
  s.ring('Tree well',*xy(q),.044,r,.142,.162,'d8caae',n=44)
  for j in range(29):
   a=polar(j*2.399+.41*idx)
   v=q+a*(r-.34-.414*(j%3))
   if j%3:shrub(s,*xy(v),rng,rng.uniform(.491,.797))
   else:tuft(s,*xy(v),.151,rng,rng.uniform(.537,1.035))
 # Tie the existing curved inlay to the north library approach. The
 # terminal point aligns with Hitt's rail, short of the glass entry.
 start=88.04+2.17j
 end=86.292-7.562j
 u=(end-start)/abs(end-start)
 length=abs(end-start)
 t=s.child(*xy(start),u)
 t.box('Library connector',length/2,0,.026,length,3.03,.112,'d2c5b3','Concrete',solid=True)
 for k in range(1,7):
  t.box('Library walk joint',k*length/7,0,.137,.024,2.974,.016,'a09284')
 for side in (-1,1):
  t.box('Plaza border',length/2,side*1.434,.136,length,.178,.021,'b5795b','Brick')
  for j in range(17):
   t.box('Border joint',.369+j*.756,side*1.434,.156,.021,.182,.017,'dfc7aa')
 # Nested limestone seat ledges face the arc, outside the mapped diagonal
 # and the library approach. The low segment terminates in solid end blocks.
 q=centers[0]
 for count,(radius,start,end,z) in enumerate([(5.34,-1.891,-.966,.371),(5.97,-1.866,-1.073,.624),(6.58,-1.842,-1.142,.878)]):
  n=10
  for j in range(n):
   a=q+polar(start+(end-start)*j/n)*radius
   b=q+polar(start+(end-start)*(j+1)/n)*radius
   rail(s,a,b,.039,.621,z-.041,'b4a78f','Concrete','Terrace riser',solid=True)
   rail(s,a,b,z-.004,.656,.074,'dfd4bf','Concrete','Limestone seat')
   if j%3==0:
    axis=(b-a)/abs(b-a)
    rail(s,a-.31j*axis,a+.31j*axis,z+.055,.019,.019,'897e6f','Concrete','Cap seam')
 # Low wayfinding strips on the west edge, flush with the approach.
 for i in range(3):
  t.box('Entry band',-1.19,-.527-.106*i,.119,15.681,.042,.017,'947c65')

def revamp(t,w):
 # Existing mapped bay. Revamp's listing confirms a campus barbershop and
 # the black-and-white typography. Number and spacing of stations estimated.
 black='252527';white='efede3';steel='a2a19b'
 t.box('Barber floor',0,2.524,.14,w-.167,4.725,.031,'988576','WoodPlanks')
 t.box('Salon wall',0,4.85,.147,w-.124,.099,3.494,'dbd8ca')
 t.box('Salon base',0,4.773,.161,w-.193,.083,.173,black)
 for i,x in enumerate([-3.24,-1.09,1.09,3.24]):
  u=t.child(x,4.558)
  u.box('Station cabinet',0,0,.167,1.662,.428,.827,'343232','Wood')
  u.box('Stone worktop',0,0,.974,1.713,.489,.059,'433d3d','Granite')
  for k in range(3):
   u.box('Drawer',0,-.229,.21+k*.237,1.541,.041,.215,'433e39','Wood')
   u.box('Pull',0,-.261,.312+k*.237,.459,.037,.029,steel,'Metal')
  u.box('Mirror frame',0,.166,1.053,1.528,.093,1.537,black,'Metal')
  u.box('Mirror',0,.11,1.114,1.413,.035,1.412,'97a5a7','Glass',Reflectance=.32)
  for side in (-1,1):
   u.box('Mirror light',.711*side,.069,1.131,.033,.043,1.381,'fff6df','Neon')
  for k in range(4):
   a=-.577+.143*k
   h=.133+.043*((k+i)%3)
   u.cylinder('Bottle',a,-.018,1.035,.094,h,('555249','88614c','e3ddd1','36383b')[k])
   u.cylinder('Cap',a,-.018,1.035+h,.046,.048,black)
  for k in range(3):u.box('Folded towel',.487,-.016,1.038+.064*k,.418,.317,.06,white,'Fabric')
  # Seats face their mirrors. Each has a separate hydraulic base, foot
  # support and headrest. Leave the center approach free of waiting seats.
  v=t.child(x,2.805,polar((i-1.5)*.133))
  v.cylinder('Cutting mat',0,0,.171,1.731,.02,'363537','Fabric')
  v.cylinder('Hydraulic foot',0,0,.191,.741,.047,steel)
  v.cylinder('Foot ring',0,0,.235,.548,.064,'56595a')
  v.cylinder('Hydraulic lift',0,0,.283,.135,.373,steel)
  v.box('Barber chair',0,0,.617,.633,.598,.148,black,'SmoothPlastic',solid=True,cls='Seat')
  v.rod('Padded back',(0,-.28,.675),(0,-.381,1.242),.13,black,'SmoothPlastic',False,.628)
  v.box('Headrest rail',0,-.394,1.217,.086,.064,.207,steel,'Metal')
  v.box('Headrest',0,-.396,1.354,.332,.152,.159,black)
  for sign in (-1,1):
   v.rod('Chromed arm',(sign*.351,.211,.655),(sign*.351,.196,.893),.048,steel)
   v.box('Padded arm',sign*.351,0,.866,.113,.596,.079,'393536')
   v.rod('Footrest strut',(sign*.247,.229,.642),(sign*.247,.593,.337),.034,steel)
  v.box('Foot plate',0,.572,.297,.557,.308,.053,steel,'Metal')
  light(t.box('Barber light',x,2.619,3.572,1.624,.274,.085,'fff6e4','Neon'),5,.661)
 for side in (-1,1):
  u=t.child(side*2.814,0)
  u.box('Shop lettering field',0,-.064,1.521,2.237,.023,1.026,'edece5','SmoothPlastic',Transparency=.139)
  u.label('Revamp name','R E V A M P',0,-.097,1.947,1.907,.355,black,face='Back')
  u.label('Revamp service','B A R B E R S H O P',0,-.097,1.681,1.719,.153,black,face='Back')
  u.box('Rule',0,-.086,1.876,1.841,.018,.017,black,'Metal')
  for j in range(2):
   z=u.child(.859*(j-.5),.72)
   z.box('Waiting seat',0,0,.546,.723,.577,.118,'474543','Fabric',solid=True,cls='Seat')
   z.box('Seat pad',0,-.266,.652,.736,.083,.466,'434140','Fabric')
   for k in (-1,1):z.box('Waiting frame',k*.308,0,.173,.038,.504,.378,black,'Metal')

def former_cards(t,w):
 # UCF confirms relocation to VPI. Do not imply a replacement tenant.
 t.box('Former bay',0,4.81,.16,w-.195,.156,3.472,'ebe6d9')
 for x in (-3.318,3.318):
  t.box('Window film',x,.092,.303,4.027,.029,2.137,'aaa99d','Glass',Transparency=.37)
 t.box('Relocation panel',0,-.173,1.416,1.967,.041,.858,'f0efed')
 t.box('Relocation header',0,-.201,2.008,1.954,.021,.263,'2e2f30')
 t.label('Card Services move','CARD SERVICES HAS MOVED',0,-.231,2.057,1.843,.145,'ffda79',face='Back')
 t.label('Card Services location','Visitor & Parking Information Center',0,-.214,1.777,1.771,.141,'343636',face='Back')
 t.label('Address','4000 Central Florida Blvd',0,-.214,1.567,1.532,.133,'343636',face='Back')

def south_walk(s,g,fill,areas):
 # Mercury Circle to the Library. Preserve the mapped tree locations
 # in Landscape. Fit the edging to the beds, not a rectangular verge.
 from tower_court import shrub
 from plaza_landscape import tuft
 from shapely.affinity import affine_transform
 rng=Random(434095)
 u=U.conjugate()
 v=-O*u
 def frame(shape):
  return affine_transform(shape,[u.real,-u.imag,u.imag,u.real,v.real,v.imag])
 def surface(region,z,c,material,name):
  first=len(s.parts)
  fill(affine_transform(region,[U.real,-U.imag,U.imag,U.real,O.real,O.imag]),z,.087,c,material,.018)
  for part in s.parts[first:]:part['Name']=name
 # The path w1416795931 connects w829602770 with the main curved plaza.
 # The existing continuous concrete road remains below these panels.
 center=S.LineString([(-12.60,-21),(-3.40,-13.30),(21.40,-6.10),(23.80,-5.50),(67.90,-8.40),(77.50,-4.30)])
 branch=S.LineString([(21.40,-6.10),(21,-.06)])
 apron=S.Polygon([(18.71,-.008),(18.75,-1.11),(19.78,-3.64),(19.69,-4.14),
                  (18.89,-5.37),(23.68,-5.14),(22.97,-3.83),(22.86,-.06)])
 room=frame(g).buffer(.126)
 walks=S.union_all([center.buffer(1.206),branch.buffer(1.208),apron])
 # Square off the join at the south arcade opening. Preserve the planted
 # corner and give the landing a border like the east entry paving.
 landing=apron.union(branch.buffer(1.249,cap_style='flat')).difference(room)
 landing=landing.union(center.buffer(1.231).intersection(S.box(17.52,-9.1,25.33,-3.63)))
 surface(landing,.137,'d1c6af','Concrete','South passage apron')
 for y in (-1.386,-2.92,-4.475,-5.828):
  joint=landing.intersection(S.LineString([(17,y),(26,y)]))
  for l in S.get_parts(joint):
   if l.length>.1:rail(s,complex(*l.coords[0]),complex(*l.coords[-1]),.126,.024,.018,'998a79',name='Walk joint')
 for side in (-1,1):
  edge=branch.offset_curve(1.108*side).intersection(landing).difference(center.buffer(1.227))
  for l in S.get_parts(edge):
   if l.length>.1:rail(s,complex(*l.coords[0]),complex(*l.coords[-1]),.13,.156,.025,'b4866c','Pavement','Passage band')
 # Three separate planting areas recorded on the library side. The strip
 # beside Mercury Circle wraps around the entire southwest corner.
 existing=[S.Point(x,y) for x,y in [(3.58,-.59),(15.91,-1.71),(52.37,.43)]]
 for number in ('1659080112','2936226740','2936226742'):
  raw=frame(areas['a'+number][1])
  bed=raw.difference(walks.union(room)).buffer(-.065,join_style='mitre').simplify(.095)
  assert bed.is_valid and bed.area>10
  surface(bed,.107,'685044','Ground','Washington mulch')
  for l in S.get_parts(bed.boundary.difference(room.buffer(.27))):
   for a,b in zip(l.coords,list(l.coords)[1:]):
    a,b=complex(*a),complex(*b)
    if abs(b-a)<.13:continue
    rail(s,a,b,.035,.161,.157,'ad775f','Brick','Garden soldier course')
    rail(s,a,b,.185,.179,.038,'d2c4aa',name='Garden cap')
  # Low hollies with staggered taller clumps at the walls. Leave room
  # around the oak trunks and retain the full concrete approach width.
  interior=bed.buffer(-.476)
  sites=[]
  for l in S.get_parts(interior.boundary):
   count=max(1,round(l.length/1.18))
   for j in range(count):
    p=l.interpolate((j+.24)/count,normalized=True)
    if any(p.distance(q)<1.01 for q in existing+sites):continue
    sites.append(p)
    if j%3==0:tuft(s,p.x,p.y,.106,rng,rng.uniform(.577,.874))
    else:shrub(s,p.x,p.y,rng,rng.uniform(.659,1.047))
  a,b,c,d=interior.bounds
  for _ in range(int(bed.area*.49)):
   p=S.Point(rng.uniform(a,c),rng.uniform(b,d))
   if not interior.contains(p) or any(p.distance(q)<1.222 for q in existing+sites):continue
   sites.append(p)
   if len(sites)%3:shrub(s,p.x,p.y,rng,rng.uniform(.994,1.461))
   else:tuft(s,p.x,p.y,.113,rng,1.046)
 # The lower tread faces the portrait plaza. Keep the actual visible
 # limestone. Four opt-in Seat surfaces sit just above its existing cap.
 for j in (1,3,6,8):
  v=polar(-1.891+.925*(j+.5)/10)
  s.box('Plaza ledge seat',*xy(96.91+2.59j+v*5.34),.398,.773,.519,.054,
        cream,'Concrete',axis=1j*v,solid=True,cls='Seat',CanTouch=False,Transparency=1)
