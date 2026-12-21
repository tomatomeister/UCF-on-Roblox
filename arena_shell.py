"""Addition Financial Arena envelope. All lengths in metres.

The lobby follows the mapped footprint. The barrel and court share the axis
of the two long lines of bays seen in the aerial survey. Section heights and
the changing radii at the south end are estimates from the production guide
and exterior photos. See references/arena.json.
"""
import math
import numpy as np
import shapely as S
from shapely.affinity import affine_transform
from commons_geometry import Site,xy,polar
import knights_plaza as kp
from tension import triangle

key='a315876460'
O=260.5345664246039+601.313596675725j
U=.8889934633091565-.45791988621765645j
glass='20303d'
surround='d5d5d0'
sill='adafae'
cream='ded5bf'
tan='c7a37d'
bronze='73583f'
ink='25272c'
top=22.773
lobby=14.853
eave=16.683
cap=34.374
rear=52.1
south=-48.45
low=6.741
def loc(p):return (p-O)/U
def trans(g,out=True):
 if out:return affine_transform(g,[U.real,-U.imag,U.imag,U.real,O.real,O.imag])
 v=-O/U
 return affine_transform(g,[U.real,U.imag,-U.imag,U.real,v.real,v.imag])
def site(part,parts):return Site(part,parts,O,U)
def coord(s,x,y,z):
 p=s.loc(x,y)
 return np.asarray([p.real,s.h+z,-p.imag])
def curve(x):return top-5.455*(x/cap)**2
def start(x):return -52.91+9.39*(x/cap)**2
def arc(s):
 # Variable overhang, with the curved front flashing following the gable.
 for i in range(48):
  x=cap*(i/24-1);X=x+cap/24
  a,b=curve(x),curve(X)
  y,Y=start(x),start(X)
  corners=[coord(s,x,y,a),coord(s,X,Y,b),coord(s,X,rear,b),coord(s,x,rear,a)]
  triangle(s.put,*corners[:3],'Barrel roof','d3d1c7','Metal',.355)
  triangle(s.put,corners[0],*corners[2:],'Barrel roof','d3d1c7','Metal',.355)
  s.box('Standing seam',x,(y+rear)/2,a+.154,.051,rear-y,.103,'babbb6','Metal')
  for t,T,sign in [(y+.39,Y+.39,-1),(rear-.28,rear-.28,1)]:
   length=abs(complex(X-x,T-t));axis=complex(X-x,T-t)/length
   j=s.child((x+X)*.5,(t+T)*.5,axis)
   base=lobby-.31 if sign<0 else 12.567
   h=(a+b)*.5-.21
   j.box('Gable cladding',0,0,base,length+.045,.225,h-base,'252932' if sign<0 else 'bfbfba','Metal')
   j.box('Cladding joint',-length*.5,sign*.124,base+.051,.032,.043,h-base-.065,'151922' if sign<0 else '898984','Metal')
   for z in (15.67,17.83,19.82,21.7):
    if z<h-.48:j.box('Gable joint',0,.125*sign,z,length+.014,.03,.025,'171b23','Metal')
   for z,h1,w,c in [(-.407,1.031,.661,'dadbd3'),(-.958,.068,.704,'777973'),(.085,.145,.728,'efede4')]:
    j.rod('Curved fascia',(-length*.5,.184*sign,a+z),(length*.5,.184*sign,b+z),h1,c,'Metal',False,width=w,overlap=.043)
 # Close the two long sides between the upper skin and the fascia.
 for sign in (-1,1):
  s.box('Roof shoulder',cap*sign,(start(cap)+rear)/2,eave-.241,.332,rear-start(cap),curve(cap)-eave+.272,'777776','Metal')
  for j in range(10):
   y=-38.351+j*9.68
   s.box('Roof ventilation',sign*(cap-.402),y,curve(cap)+.151,1.274,1.095,.56,'52555a','Metal')
   for z in [.34,.53]:s.box('Vent louvre',sign*(cap-.402),y,curve(cap)+z,1.318,1.133,.045,'aaa69f','Metal')

def roof(put,parts,g,fill):
 s=site(put,parts)
 shape=trans(g,False)
 # Front annexes and lobby have different roof elevations. Subtract the vault
 # opening to keep the arena open to the actual overhead steel.
 vault=S.Polygon([(x,start(x)+.49) for x in np.linspace(-cap+.08,cap-.08,49)]+[(cap-.08,rear-.38),(-cap+.08,rear-.38)])
 wing=S.union_all([S.box(-100,-120,-27.42,south),S.box(34.23,-110,90,south)])
 zones=[(S.box(-77,54.2,70,130),12.75,'c8c6bb'),(wing,low,'e7e0d5'),(S.box(-80,-110,75,south),lobby,'e6e3d9')]
 remainder=shape
 for mask,h,c in zones:
  region=remainder.intersection(mask)
  remainder=remainder.difference(mask)
  fill(trans(region.difference(vault)),h,.215,c,'Concrete',.045)
 fill(trans(remainder.difference(vault)),eave,.194,'d1d0c6','Concrete',.049)
 # Seal differences between the changes of plane. No invisible lid over the bowl.
 for x0,x1,h in [(-44.83,-27.42,low),(-27.42,34.23,lobby),(34.23,55.75,low)]:
  s.box('Roof apron',(x0+x1)/2,south,h-.12,x1-x0,.244,eave-h+.108,tan if h==low else ink)
 for x,y,Z in [(-27.42,-68.06,-48.45),(34.23,-68.59,-48.45)]:
  s.box('Lobby flank',x,(y+Z)/2,low-.11,.28,Z-y,lobby-low+.241,tan)
  for z in [7.64,9.536,11.434,13.34]:
   s.box('Flank course',x,(y+Z)/2,z,.319,Z-y,.069,'987d60')
 s.box('Link parapet',17.91,54.21,12.534,87.5,.26,eave-12.498,'bfb599')
 # The older Venue roof is stepped down at the link between the buildings.
 s.box('Venue ridge',7.82,85.23,12.755,94,.08,.18,'9d9d98','Metal')
 for j in range(26):
  s.box('Venue seam',-38.62+j*3.704,85.37,12.747,.035,44.83,.039,'b2b1a9','Metal')
 for side in (-1,1):
  for i in range(2):
   q=s.child(-35.243+4.32*i if side<0 else 44.75+i*4.302,-55.9+1.31*i)
   q.box('Rooftop unit',0,0,low,.861,1.748,.902,'b4b2a9','Metal')
   q.cylinder('Exhaust',0,0,low+.901,.714,.06,'606159')
   q.box('Unit support',0,0,low,1.436,1.964,.14,'95948c')
 arc(s)
 # Lettering follows the arched black fascia. Keep a contrasting dark return.
 sign(s,-3.49,-52.978,18.821,1.074,True)
 tower(put,parts)

def sign(s,x,y,z,scale,big=False):
 # Original dimensional type for the two sign locations. No imported wordmark.
 s=s.child(x,y,1,z)
 for c,name,h in [('23242a','Letter return',.062),('fbfaf7','Arena lettering',0)]:
  p=s.label(name,'Addition Arena',h*scale,-.211+h,.28*scale-h,17.7*scale,2.36*scale,c,'GothamBold','Back')
  gui=p['Children'][0]['Properties']
  gui['LightInfluence']=.154 if not h else .821
  gui['MaxDistance']=923
  # Large pixel canvases hit Roblox's TextScaled cap and shrink the wordmark.
  gui['CanvasSize']=[466,65]
 p=s.label('Financial lettering','F I N A N C I A L',.289*scale,-.229,0,4.961*scale,.426*scale,'f4f4f4','GothamBold','Back')
 p['Children'][0]['Properties'].update(LightInfluence=.183,MaxDistance=754)
 # Small projecting turquoise cross and diagonal on the capital A.
 for w,h in [(1.10,.237),(.232,1.223)]:
  s.box('Teal sign stroke',-7.064*scale,-.284,(1.232-h/2)*scale,w*scale,.062,h*scale,'2dbac7','SmoothPlastic')
 if not big:
  for x in [-7.327,-3.118,1.928,7.344]:
   s.box('Letter rail support',x,.29,.131,.122,1.029,1.419,'858787','Metal')
  s.box('Letter rail',0,.037,.298,17.81*scale,.194,.088,'696a6a','Metal')

def tower(put,parts):
 # Tall sand-coloured blade marking the eastern ticket counter.
 s=Site(put,parts,kp.pos(42.073,27.69),kp.U)
 h=19.808
 s.box('East tower',0,2.631,.031,5.056,5.398,h,tan,'Concrete',solid=True)
 s.box('Tower coping',0,2.631,h,5.199,5.535,.233,'e0d5c3','Concrete')
 for j in range(9):
  z=1.526+1.891*j
  s.box('Tower course',0,2.631,z,5.102,5.451,.047,'a38465','Concrete')
 for x in [-1.637,.011,1.668]:s.box('Tower joint',x,-.081,.271,.02,.045,h-.377,'b38f6c')
 # Original relief, built from tapered curves and paired gold and charcoal bands.
 def relief_curve(a,b,c,r):
  def curve(t):return a*(1-t)**2+2*b*t*(1-t)+c*t*t
  for i in range(11):
   p=curve(i/11);q=curve((i+1)/11)
   w=max(.058,r*math.sin((i+.5)*math.pi/11)**.618)
   for y,d,col in [(-.297,w+.085,'d3ae57'),(-.339,w,'272324')]:
    s.rod('Raised relief',(p.real,y,p.imag+17.73),(q.real,y,q.imag+17.73),d,col,'Metal',False,width=.22,overlap=.036)
 for j in range(4):
  relief_curve(complex(-.234-.296*j,1.331-.328*j),complex(-1.585-.203*j,.569-.929*j),complex(.738-.169*j,-.476-.352*j),.246)
 relief_curve(.936-.699j,-.76+.807j,.925+.818j,.413)
 relief_curve(.925+.818j,1.53+.449j,1.497-.167j,.236)
# The walls are split at the photographed changes of height, independent of
# the mapped building's boundary vertices.
def breakpoints(a,b):
 p,q=loc(a),loc(b)
 t={0.,1.}
 for c,d,k in [(p.real,q.real,-27.42),(p.real,q.real,34.23),(p.imag,q.imag,south),(p.imag,q.imag,54.2)]:
  if abs(d-c)<.001:continue
  f=(k-c)/(d-c)
  if .018<f*abs(b-a)<abs(b-a)-.018:t.add(f)
 return [a+v*(b-a) for v in sorted(t)]
def front(a,b):
 p=kp.loc((a+b)*.5)
 return -19.30<p.real<39.54 and 27.2<p.imag<30.01
def more_doors(g):
 # Additional operable leaves within the photographed central bank. The
 # guided visit continues to target the single mapped entrance, n12653691704.
 pts=[]
 for x in [-.618,3.741,8.097,12.382]:
  v=kp.pos(x,27.53)
  pts.append(g.boundary.interpolate(g.boundary.project(S.Point(*xy(v)))))
 # East Plaza Drive. Project the public courtside entrance diagram onto the
 # surveyed outer edge, leaving the street and sidewalk envelopes unchanged.
 from arena_bowl import offset
 v=O+U*(offset+complex(52.448,-20.017))
 pts.append(g.boundary.interpolate(g.boundary.project(S.Point(*xy(v)))))
 return pts
def glasswall(t,L,holes,seg=0):
 # The curtain wall is the envelope. There is no opaque wall behind the glass.
 h=lobby
 n=max(1,round(L/1.324))
 for z,end,c,tr in [(.117,3.05,'405965',.598),(3.05,3.956,'314556',.52),(3.956,6.371,'263a4a',.372),(6.371,8.953,'233749',.28),(8.953,11.582,'263342',.219),(11.582,h-.132,'293645',.178)]:
  for a,b in (holes if z<3 else [(-L/2,L/2)]):
   if b-a>=.021:t.box('Lobby glazing',(a+b)/2,0,z,b-a,.139,end-z,c,'Glass',solid=True,Transparency=tr,Reflectance=.184)
  if z<3:continue
  t.box('Glazing gasket',0,-.049,z-.02,L+.029,.187,.125,'20242b','Metal')
  t.box('Aluminum transom',0,-.078,z+.024,L+.047,.27,.108,surround,'Metal')
 for i in range(n+1):
  x=L*(i/n-.5)
  heavy=i%5==0
  t.box('Facade mullion',x,-.069,3.038,.164 if heavy else .064,.312 if heavy else .214,h-3.002,'b8babb','Metal')
  t.box('Interior cap',x,.093,3.041,.079,.09,h-3.117,'a8a9a8','Metal')
  if heavy:
   for z in [6.5,9.075,11.734,h-.424]:
    t.rod('Fin bracket',(x,-.149,z-.364),(x,-.959,z-.028),.081,'a6aaae','Metal',False,width=.08)
    if z>13.8:t.box('Paired fins',x,-.56,z-.29,.429,1.124,.584,surround,'Metal')
 for z in [3.96,6.426,9.026,11.643,h-.265]:
  d=1.076 if z>5 else .546
  t.box('Solar shelf',0,-d*.51,z+.031,L+.021,d,.109,'afb3b5','Metal')
  t.box('Light shelf fascia',0,-d,z-.009,L+.052,.163,.254 if z<h-.3 else .511,'d6d7d5','Metal')
 t.box('Glazing cap',0,0,h-.085,L+.041,.929,.178,'e4e0d6','Metal')
 for a,b in holes:
  if b-a<.083:continue
  t.box('Threshold rail',(a+b)/2,-.061,.151,b-a,.206,.16,sill,'Metal')
  t.box('Spandrel',(a+b)/2,-.061,2.557,b-a,.212,.115,surround,'Metal')
  n=max(1,round((b-a)/1.228))
  for j in range(n+1):
   t.box('Ground stile',a+(b-a)*j/n,-.036,.15,.075,.188,2.91,surround,'Metal')
  if b-a>.86:
   t.box('Glass safety stripe',(a+b)/2,-.089,1.089,b-a,.02,.034,'b9c1bf','Metal')
 if seg==1:
  t.box('Marquee soffit',0,-1.174,3.314,L+.917,2.615,.223,'c7c8c3','Metal')
  t.box('Marquee nosing',0,-2.52,3.328,L+1.138,.284,.232,'f0efea','Metal')
  for x in [-8.642,-4.244,0,4.244,8.642]:
   t.rod('Soffit stay',(x,-2.279,3.395),(x,-.168,4.887),.062,'777b80')
   t.box('Downlight',x,-1.517,3.272,.479,.212,.061,'fff0d2','Neon')
  sign(t,-1.301,-1.994,3.622,.783)
def hardware(put,parts,door,q,u):
 t=Site(put,parts,q,u)
 start=len(parts)
 for x in [-1.174,0,1.174]:
  t.box('Entry stile',x,0,.141,.097,.197,2.896,'c8c7bf','Metal')
 for h,w in [(.142,.178),(.961,.073),(2.538,.142),(2.965,.078)]:
  t.box('Entry rail',0,0,h,2.432,.218,w,'bfbfb9','Metal')
 for side in [-1,1]:
  t.box('Push bar',side*.586,.154,1.038,1.054,.106,.102,'b9b8b6','Metal')
  t.rod('Pull handle',(side*.163,-.16,.904),(side*.163,-.16,1.432),.038,'c8c7bf')
  for z in [.904,1.432]:t.box('Pull mount',side*.163,-.12,z,.038,.101,.037,'bfbebd','Metal')
  for j in range(4):t.box('Door safety print',side*(.251+j*.207),-.082,1.401,.081,.02,.043,'efebe1','SmoothPlastic')
 t.label('Door decal','UCF',.591,-.136,1.591,.438,.281,'f2f1ec','GothamBold','Back')
 door['Children'].extend(parts[start:])
 del parts[start:]
def spans(line,t,L,entry):
 result=[]
 for v in S.get_parts(line.difference(S.union_all([pt.buffer(1.238,quad_segs=16) for pt in entry]))):
  if v.length<.02:continue
  x=((complex(*v.centroid.coords[0])-t.o)/t.u).real
  result.append((x-.5*v.length,x+.5*v.length))
 return result
def tickets(t,L):
 # Ticket windows on the east side, with individual ledges and numbered panes.
 n=max(2,round(L/3.519))
 for j in range(n):
  x=L*((j+.5)/n-.5)
  t.box('Ticket reveal',x,-.198,.851,1.031,.158,1.924,'605442','Metal')
  t.box('Ticket glazing',x,-.286,.913,.893,.043,1.776,'345262','Glass',Transparency=.159)
  t.box('Ticket ledge',x,-.453,.868,1.095,.593,.072,'b1b2ae','Metal')
  t.cylinder('Speaker',x,-.378,1.352,.119,.047,'abaead')
  t.label('Window number',str(j+1),x-.278,-.332,2.339,.208,.297,'e8e5de','GothamBold','Back')
  if j<n-1:
   t.box('Poster frame',x+L/n*.5,-.199,1.137,.71,.129,.835,'c3bdb1','Metal')
   t.box('Event sheet',x+L/n*.5,-.273,1.171,.627,.049,.772,'26333d','SmoothPlastic')
   t.label('Sport','UCF',x+L/n*.5,-.322,1.413,.583,.344,'e3bc74','GothamBold','Back')
 t.box('Ticket canopy',0,-.682,3.164,L+.071,1.53,.173,surround,'Metal')
 t.label('Box office','BOX OFFICE',0,-1.317,3.39,min(6.77,L),.606,'f3e8ce','GothamBold','Back')
def edge(put,parts,a,b,g,entry):
 L=abs(b-a)
 p=(a+b)*.5;u=(b-a)/L
 if not g.contains(S.Point(*xy(p+u*.23j))):u=-u
 if front(a,b):
  t=Site(put,parts,p,u)
  seg=1 if (kp.loc(p).real>-2.48 and kp.loc(p).real<18.7) else 0
  line=S.LineString([xy(a),xy(b)])
  glasswall(t,L,spans(line,t,L,entry),seg)
  return
 pts=breakpoints(a,b)
 for aa,bb in zip(pts,pts[1:]):
  v=(aa+bb)*.5;z=loc(v);L=abs(bb-aa)
  if L<.02:continue
  t=Site(put,parts,v,u)
  h=12.75 if z.imag>=54.2 else eave if z.imag>=south else low if z.real<-27.42 or z.real>34.23 else lobby
  brick=h==low or z.imag>54.2
  side_entry=z.real>52 and S.LineString([xy(aa),xy(bb)]).distance(entry[-1])<.08
  elevated=3.06 if side_entry else .003
  t.box('Masonry envelope',0,0,elevated,L+.077,.343,h-elevated,'bc9472' if brick else tan,'Concrete',solid=True)
  t.box('Flush coping',0,0,h-.128,L+.109,.459,.283,'ded5c1','Concrete')
  if side_entry:
   x=((complex(*entry[-1].coords[0])-v)/u).real
   for a0,b0 in [(-L/2,x-4.063),(x+4.063,L/2)]:
    t.box('Lower return',(a0+b0)/2,0,.008,b0-a0,.343,3.064,tan,solid=True)
    t.box('Split-face base',(a0+b0)/2,-.115,.008,b0-a0,.187,1.273,'ae825e','Brick')
   for j in [-1,1]:
    t.box('Entry sidelight',x+j*2.684,0,.114,2.788,.174,2.956,'334857','Glass',Transparency=.374,solid=True)
    t.box('Sidelight stile',x+j*2.684,-.043,.113,.083,.266,2.969,surround,'Metal')
    t.box('Door pier',x+j*4.154,-.223,.107,.409,.787,4.161,cream,solid=True)
   t.box('Side canopy',x,-1.052,3.066,8.71,2.46,.314,'577471','Metal')
   t.box('Fascia',x,-2.216,3.056,8.823,.217,.59,'36464b','Metal')
   t.label('Side entrance','CYPRESS ROOM',x,-2.36,3.116,6.924,.458,'f1eee3',face='Back')
  else:t.box('Split-face base',0,-.115,.008,L+.048,.187,1.273,'ae825e','Brick')
  for i in range(1,math.ceil(h/1.89)):
   btm=1.54+(i-1)*1.889
   if side_entry and btm<3.07:continue
   t.box('Banding',0,-.155,btm,L+.046,.085,.081,'947454')
   t.box('Masonry return',0,-.155,btm+.086,L+.035,.064,.053,'d0b194')
  if L>3:
   for j in range(int(L/2.138)):
    t.box('Block joint',(j+.5)*2.138-L*.5,-.169,elevated+.211,.022,.019,h-elevated-.254,'ad8d6b')
  if -77<z.imag<-62 and 32<z.real<46 and L>9 and abs((u/U).imag)>.7:
   tickets(t,L)
  elif h==low and z.real<-29 and L>10:
   t.box('Service door',-2.167,-.188,.152,1.785,.076,2.568,'61462f','Metal')
   t.box('Lock stile',-2.167,-.231,.168,.047,.062,2.512,'41332a','Metal')
  elif L>27 and abs((u/U).imag)>.85:
   for i in range(round(L/10.8)):
    t.box('Expansion joint',L*((i+.5)/round(L/10.8)-.5),-.168,1.312,.06,.03,h-1.427,'766352')
