"""John C. Hitt Library. South end anchored to the legacy entrance.
Local y follows the building from the pond to the north connector.
Public visitor maps set the floors and relative program. Room envelopes are estimates.
"""
import math,shapely as S
from commons_geometry import Site,xy,polar,site_polygon
from details import kit,staircase
import library_rooms
from random import Random
from math import pi
O=-160-209j
U=complex(.866025403784,-.5)
key='a308490548'
story=3.7
grade=.149
south_height=15.99
north_height=11.32
stone='e4d2b4'
brick='814333'
steel='40494c'
oak='b48558'
bronze='3e342e'
white='f5efe4'
def local(q):return (q-O)/U
def point(x,y):return O+U*complex(x,y)
def rect(x,y,X,Y):return site_polygon(O,U,[(x,y),(X,y),(X,Y),(x,Y)])
def first(g):return g.intersection(rect(-36,30.66,37,110.01))
def fifth(g):return g.intersection(rect(-37,-7,37,44.16))
def terrain_cut(g):return first(g).buffer(-.085,join_style=2)
def roof(put,parts,fill,g):
 lower=g.difference(fifth(g)).difference(skylight()).difference(rect(-5.376,96.746,6.121,109.963))
 fill(lower,north_height,.227,'8b8780','Concrete',.06)
 fill(lower,north_height-.227,.046,'e5e1d8','SmoothPlastic',.06)
 fill(fifth(g),south_height,.214,'958f81','Concrete',.075)
 fill(fifth(g),south_height-.214,.05,'e3ded6','SmoothPlastic',.075)
 s=Site(put,parts,O,U)
 from hitt_program import raised
 raised(s)
 s.box('Penthouse',.81,26.45,south_height-.08,26.45,11.33,2.659,brick,'Brick')
 s.box('Plant cap',.81,26.45,south_height+2.54,26.88,11.76,.246,'c6b793')
 for i in range(-4,5):
  s.box('Louver',.81+2.97*i,20.708,south_height+1.32,2.22,.224,.753,'61574d','Metal')
 # Return where the fifth floor stops above the link.
 s.box('Upper gallery return',.85,44.081,11.02,58.55,.235,4.796,brick,'Brick',solid=True)

def shell(put,parts,a,b,g,entry):
 u=(b-a)/abs(b-a);p=(a+b)/2
 if g.contains(S.Point(*xy(p+.484j*u))):u=-u
 s=Site(put,parts,p,u)
 w=abs(b-a)
 v=local(p);south=v.imag<44.21
 H=south_height if south else north_height
 openings=[]
 for d in entry:
  r=(complex(d.x,d.y)-p)/u
  if abs(r.imag)<.53 and abs(r.real)<w/2+.15:openings.append(r.real)
 def strips(l,r,radius=1.232):
  for x in sorted(openings):
   if x-radius>l+.03:yield l,x-radius
   l=max(l,x+radius)
  if r>l+.03:yield l,r
 # The south stair drum protrudes through its cornice.
 drum= -17.03<v.real< -10.58 and v.imag<-.23
 if drum:
  s.box('Stair drum',0,0,-.04,w+.039,.286,17.773,brick,'Brick',solid=True)
  s.box('Bullnose cap',0,.08,17.69,w+.19,.491,.211,'c2af94')
  return
 pond_face=v.imag<1 and w>10
 connector=v.imag>93 and ((-6.2<v.real<5.31 and v.imag<111) or (v.real< -5.63 and v.imag<106))
 archive=(v.imag>120 or v.imag>=108.76 and v.real>5.18) and not connector
 if connector:
  # The north entry is a glazed corner with a taller central volume.
  for l,r in strips(-w/2,w/2):
   s.box('Connector safety glass',(l+r)/2,0,0,r-l,.165,3.025,'4c8096','Glass',solid=True,Transparency=.45,Reflectance=.134)
  s.box('Connector curtain wall',0,0,3.025,w+.045,.176,H-3.025,'48809a','Glass',solid=True,Transparency=.35,Reflectance=.161)
  n=max(1,round(w/1.23))
  for k in range(n+1):
   x=w*(k/n-.5)
   z=3.015 if any(abs(x-d)<1.344 for d in openings) else 0
   s.box('Connector mullion',x,.087,z,.073,.236,H-z,'aabac0','Metal')
  for h in (3.025,3.653,5.35,7.33,9.19,11.056):
   s.box('Connector transom',0,.099,h,w+.07,.194,.096,'b7bcb7','Metal')
  # Dark aluminum pressure caps over the glass and graduated spandrels.
  # Set the reveals just in front of each slab line, preserving sightlines.
  for z in (3.676,7.337,10.993):
   s.box('Spandrel frit',0,.102,z-.42,w,.052,.39,'5e7880','Glass',Transparency=.176)
   s.box('Spandrel bead',0,.194,z-.43,w,.073,.048,'9aafb1','Metal')
  for k in range(n+1):
   x=w*(k/n-.5)
   base=3.07 if any(abs(x-d)<1.344 for d in openings) else .11
   s.box('Pressure cap',x,.208,base,.041,.042,H-base,'536566','Metal')
  s.box('Slab closure',0,.114,H-.205,w+.071,.429,.198,'b6c1c2','Metal')
  if openings:
   x=openings[0]
   s.box('Projecting portal',x,1.497,3.219,7.45,3.14,.285,'8c8b86','Metal')
   s.box('Portal lip',x,3.075,3.421,7.65,.131,.091,'c8cdc4','Metal')
   s.box('Letter support',x,3.072,3.466,6.974,.066,.055,'798184','Metal')
   s.label('Entrance letters','John C. Hitt Library',x,3.179,3.487,6.98,.596,'fffaf0')
   for dx in (-3.58,-2.39,-1.19,0,1.19,2.39,3.58):
    s.box('Aluminum soffit joint',x+dx,1.532,3.207,.025,2.971,.018,'565e5e','Metal')
   for dx in (-3.69,3.69):
    s.box('Canopy return',x+dx,1.532,3.226,.112,3.081,.277,'c4cbcb','Metal')
   for side in (-1,1):
    s.box('Portal post',x+side*2.1,.186,.11,.16,.216,3.13,'c4c8c3','Metal')
   for dx in [-2.865,0,2.865]:s.cylinder('Portal lamp',x+dx,2.34,3.169,.262,.052,'fff4d4','Neon')
  return
 # The fourth-floor reading room has windows around three sides. Keep the upper
 # glass transparent so both the interior view and the campus panorama are real.
 if archive and w>9:
  s.box('Archive backing',0,0,-.059,w+.04,.265,7.514,'a36c53','Brick',solid=True)
  s.box('Low bookcase wall',0,-.082,7.439,w+.029,.295,.771,'b07851','Wood',solid=True)
  s.box('North gallery glass',0,0,8.195,w+.064,.125,2.823,'9cb8c1','Glass',Transparency=.689,Reflectance=.081,solid=True)
  s.box('Window head',0,0,11.013,w+.153,.396,.322,'d1c9be',solid=True)
  n=max(1,round(w/1.71))
  for i in range(n+1):
   x=w*(i/n-.5)
   s.box('Reading room divider',x,0,8.074,.074,.231,3.065,'827e76','Metal')
   if not i%3:
    s.box('Window column',x,-.121,7.457,.399,.473,3.645,'af7654','Wood')
  s.box('Window sill',0,-.174,8.142,w+.056,.475,.082,'cba882','Wood')
  s.box('Ribbon light',0,-.638,10.728,w,.092,.049,'fff0ca','Neon')
  s.box('Upper rail',0,0,10.48,w,.193,.067,'8a8582','Metal')
  return
 # Construct the actual opening through both wythes. A fifth-floor reader looks
 # through the sunshades instead of facing the back of a decorative window.
 gallery=south and w>9
 fullHeight=11.918 if gallery else H
 def masonry(left,right,bottom,top):
  if right-left<.03 or top-bottom<.03:return
  x=(left+right)*.5
  s.box('Brick envelope',x,0,bottom,right-left+.019,.245,top-bottom,brick,'Brick',solid=True)
  s.box('Interior lining',x,-.171,bottom,right-left,.101,top-bottom,'d7d1c1','Concrete')
 if gallery:
  s.box('Clerestory header',0,0,15.239,w+.039,.47,H-15.239,'d3c3ac',solid=True)
  s.box('Gallery safety sill',0,-.131,11.422,w+.011,.427,.534,'e0d1b8',solid=True)
  s.box('Clerestory glass',0,.027,11.927,w+.017,.069,3.346,'c8dde0','Glass',solid=True,Transparency=.819,CastShadow=False)
  n=max(1,round(w/1.91))
  for i in range(n+1):
   s.box('Glass jamb',w*(i/n-.5),-.045,11.88,.071,.197,3.445,'5a544b','Metal')
 if pond_face:
  # The south canopy is directly visible through the glazed vestibule.
  for l,r in strips(-w/2,w/2):
   if v.real< -13:
    masonry(l,r,-.075,3.02)
    continue
   center=local(s.loc(l,0)).real
   end=local(s.loc(r,0)).real
   lo,hi=sorted((center,end))
   if lo<6.75:
    gap=min(hi,6.75)-lo
    x=(l+.5*gap if center<end else r-.5*gap)
    s.box('Lobby glazing',x,0,-.065,gap,.132,3.23,'a1bcc3','Glass',Transparency=.808,solid=True)
    if hi>6.75:masonry(l+gap if center<end else l,r if center<end else r-gap,-.075,3.035)
   else:masonry(l,r,-.075,3.035)
  masonry(-w/2,w/2,3.021,fullHeight)
  return
 s.box('Roof rim',0,.036,H-.153,w+.12,.594,.236,'c7ae93')
 if gallery:
  s.box('Projecting fifth floor',0,.555,11.329,w+.084,1.73,.61,stone)
  s.box('Gallery glass',0,.938,11.929,w,.086,3.374,'486270','Glass',Reflectance=.145,Transparency=.565)
  n=max(1,round(w/1.91))
  for i in range(n+1):s.box('Vertical fin',w*(i/n-.5),1.175,11.704,.13,.769,3.742,stone)
  s.box('Overhang',0,.793,15.218,w+.564,2.065,.702,stone)
 n=max(1,round(w/6.09))
 for j in range(n):
  x=w*((j+.5)/n-.5);width=w*.699/n
  L=x-w/(2*n);R=x+w/(2*n)
  for k,h in enumerate([1.03,4.72,8.42]):
   lower=[-.075,3.063,6.83][k];upper=[3.063,6.83,fullHeight][k]
   if w<3.03 or (k==0 and any(abs(x-door)<width*.5+1.414 for door in openings)):
    for l,r in (strips(L,R) if k==0 else [(L,R)]):masonry(l,r,lower,upper)
    continue
   left=x-width/2;right=x+width/2
   masonry(L,R,lower,h)
   masonry(L,left,h,h+1.921)
   masonry(right,R,h,h+1.921)
   masonry(L,R,h+1.921,upper)
   s.box('Window bank',x,.017,h,width,.096,1.933,'607c8b','Glass',Reflectance=.141,Transparency=.628,solid=True)
   for offset in (-.498,-.244,0,.244,.498):s.box('Sash bar',x+width*offset,0,h,.069,.325,1.923,bronze,'Metal')
   for offset in (0,1.871):s.box('Sash rail',x,0,h+offset,width+.023,.335,.063,bronze,'Metal')
   s.box('Brick sill',x,.189,h-.112,width+.12,.353,.126,'9c6550','Brick')
   s.box('Wood sill',x,-.157,h-.068,width+.08,.342,.106,'b99267','Wood')


def legacy(put,parts):
 s=Site(put,parts,O,U)
 # Exterior stair drum with a horizontal cap. The walls use the mapped half-round projection.
 s.cylinder('Round stair cap',-13.792,-2.836,17.71,6.153,.276,'c5b190')
 s.cylinder('Round stair shaft',-13.792,-2.721,.016,5.963,17.742,brick,'Brick')
 # West panel, four window bays and arched opening under the projecting top story.
 for left,right in [(-28.594,-16.509),(-11.12,29.973)]:
  x=(left+right)*.5;span=right-left
  s.box('Gallery deck',x,-1.242,11.291,span,2.987,.62,stone)
  s.box('Gallery shadow line',x,-2.643,11.822,span,.216,.125,'827663')
  s.box('Windows facing the pond',x,-1.468,11.908,span,.135,3.42,'536b77','Glass',Reflectance=.118,Transparency=.614)
  s.box('Fifth floor crown',x,-1.17,15.244,span+.215,2.961,.734,stone)
  s.box('Marble lintel',x,-2.659,15.321,span+.211,.191,.155,'ebdfc8')
  n=round(span/1.88)
  for i in range(n+1):
   px=left+span*i/n
   s.box('Brise soleil',px,-1.951,11.593,.155,1.338,3.715,'f0ddc2')
   s.box('Marble foot',px,-2.58,11.502,.202,.314,.21,'c4ac8b')
  for z in (12.147,12.577,14.969):s.box('Top gallery rail',x,-2.425,z,span,.097,.082,'b7ae98','Metal')
 # Deeply shadowed window heads are separated by broad masonry piers.
 s.box('West reveal',-22.629,-.356,5.952,11.794,.288,5.365,'55362c','Brick')
 s.box('West reading window',-22.585,-.493,3.109,10.974,.152,2.694,'323f47','Glass')
 for i in range(8):
  s.box('Reading sash',-27.949+1.533*i,-.592,3.094,.085,.186,2.728,bronze,'Metal')
 for i in range(5):
  x=-7.192+7.944*i
  s.box('Alcove shadow',x,-.224,7.648,6.753,.412,3.677,'342e2a','Concrete')
  if i:
   s.box('Library bay',x,-.51,8.014,5.646,.221,2.328,'394b54','Glass',Reflectance=.15)
   for j in range(-2,3):s.box('Vertical sash',x+j*.959,-.69,8.014,.079,.194,2.328,'302e2b','Metal')
   s.box('Lower sill',x,-.625,7.893,5.734,.511,.17,bronze,'Metal')
   for z in (1.12,4.48):
    if not (i==1 and z<2):
     s.box('Recessed bay',x,-.295,z,5.702,.512,2.604,'25363d','Glass')
     for j in (-2,-1,0,1,2):s.box('Bay stile',x+j*.972,-.584,z,.079,.112,2.611,bronze,'Metal')
   if i>1:
    # Campaign banners rotate. Use original academic motifs in place of transient portraits.
    color=['485e50','8a523c','476583'][i-2]
    s.box('Library banner',x,-.778,4.297,4.48,.094,3.35,'eadfce','Fabric')
    s.box('Library print',x,-.843,4.506,4.31,.053,2.951,color,'Fabric')
    for k in range(7):
     h=1.15+.55*math.sin(k*.84+i)
     s.box('Book motif',x+(k-3)*.419,-.892,4.87,.335,.049,h,'d8b668' if k%3 else 'efdebf','Fabric')
    s.label('Banner lettering',['READ','EXPLORE','CREATE'][i-2],x,-.926,6.706,3.75,.59,'faf3df',face='Back')
  else:
   s.box('Arched recess',x,-.52,4.654,6.867,.21,3.668,'25363d','Glass')
   s.arch('Arch',x,-.88,6.951,6.979,.607,1.12,8.464,stone)
   s.box('Inset brick',x,-.794,8.458,6.979,.601,2.839,brick,'Brick')
   for k in range(-2,3):s.box('Arch sash',x+1.07*k,-.687,4.704,.084,.162,2.628,'38342f','Metal')
  for direction in (-1,1):
   px=x+direction*3.878
   s.box('Buttress',px,-.596,.024,1.106,1.191,11.332,brick,'Brick')
 # Bronze framed glass vestibule and continuous off-white fascia.
 for left,right in [(-10.74,-1.578),(1.08,6.75)]:
  x=(left+right)/2
  s.box('Library storefront',x,-.421,.193,right-left,.14,3.154,'4f6674','Glass',Transparency=.496,Reflectance=.073)
  n=round((right-left)/1.382)
  for j in range(n+1):s.box('Storefront stile',left+(right-left)*j/n,-.535,.184,.078,.126,3.198,'716b61','Metal')
  s.box('Library transom',x,-.542,2.514,right-left,.151,.096,'98998e','Metal')
 s.box('South canopy',-1.939,-2.787,3.32,18.64,5.954,.331,'b29677')
 s.box('Canopy fascia',-1.939,-5.68,3.445,18.726,.327,1.065,stone)
 for x in (-10.893,6.97):
  s.box('Canopy return',x,-2.866,3.471,.735,5.83,1.046,stone)
  s.box('Canopy pier',x,-4.41,.045,.679,.781,3.34,brick,'Brick',solid=True)
 for j in range(6):
  x=-9.558+j*3.09
  item=s.cylinder('Downlight',x,-4.178,3.274,.346,.052,'fff9de','Neon')
  if j in (1,3,5):
   item['Children']=[dict(ClassName='PointLight',Name='Entry light',Properties=dict(Brightness=.642,Range=16,Color=[1,.929,.806]))]
  s.box('Soffit joint',x-1.504,-3.172,3.304,.027,4.71,.019,'817468','Metal')
 s.box('Drip edge',-1.939,-5.836,3.43,18.741,.067,.061,'786755','Metal')
 s.box('Cap flashing',-1.939,-5.704,4.49,18.785,.388,.071,'a7977e','Metal')
 for x in (-10.893,6.97):
  s.box('Pier base',x,-4.41,.127,.779,.86,.232,'98876e')
  s.box('Pier capital',x,-4.41,3.146,.798,.902,.164,'ccbda2')
 for j in range(6):
  s.box('Fascia joint',-9.687+j*3.091,-5.843,3.499,.017,.018,.967,'ac9d87')
 for a,b in [(-10.731,-1.676),(1.196,6.761)]:
  s.box('Sill rail',(a+b)/2,-.548,.183,b-a,.176,.161,'685e53','Metal')
  s.box('Muntin',(a+b)/2,-.548,1.011,b-a,.176,.047,'796e61','Metal')
 s.label('Library name','John C. Hitt Library',-1.939,-5.879,3.579,9.08,.753,'4f463e',face='Back')
 s.box('Entrance paving',-.703,-4.11,.021,18.97,8.19,.113,'ac8467','Pavement',solid=True)
 s.box('Exterior lobby',-.239,112.638,.009,11.995,4.794,.138,'ae8064','Brick',solid=True)
 # North walk follows mapped w1366341835. A single rail lines its west side.
 t=s.child(-1.299,113,complex(5.6,.7))
 t.box('Approach paving',0,3.661,.023,4.494,7.589,.109,'b39e8d','Pavement',solid=True)
 for j in range(5):
  t.cylinder('Handrail support',-2.113,1.825+1.247*j,.111,.057,.929,'b9babc',solid=True)
 for z in (.519,1.054):
  t.rod('Stainless rail',(-2.113,1.617,z),(-2.113,7.068,z),.064,'a8aeb0','Metal',solid=True)
 t.box('Return paving',-3.449,.358,.021,5.094,2.434,.11,'b39682','Pavement',solid=True)

 north_border(t)

def north_border(t):
 # Local y follows w1366341835 outward. Planting is illustrative within
 # the two grass wedges between the archive, approach and diagonal walk.
 from tower_court import shrub
 from plaza_landscape import tuft
 from florida import tree
 rng=Random(21311)
 for side in (-1,1):
  t.box('Soldier course',side*2.097,4.65,.118,.289,5.58,.018,'915e48','Brick')
  t.box('Paver edge',side*1.932,4.65,.12,.046,5.58,.019,'cfb798','Concrete')
  for j in range(21):
   t.box('Mortar',side*2.097,1.948+j*.268,.123,.284,.016,.016,'bba087','Concrete')
 # The seat of the sloped rail is carried by stainless base plates.
 for j in range(5):
  t.cylinder('Rail shoe',-2.113,1.825+j*1.247,.138,.156,.037,'858d90')
 for y in (1.61,7.07):
  t.rod('Rail return',(-2.113,y,.52),(-2.113,y,1.053),.063,'a8aeb0')
 # Stagger the deep shrub layer, grasses, and small shade trees.
 for x,y,h,w,name in [(-7.25,4.36,6.95,4.86,'Fan2'),(-6.82,3.178,5.87,4.2,'Fan1'),(-8.17,4.86,6.14,4.41,'Fan2'),
                       (5.59,5.62,6.77,4.48,'Myrtle1'),(4.83,11.1,5.72,3.71,'Myrtle2')]:
  start=len(t.parts)
  tree(t.child(x,y,polar(y)),h,w,name,round(y*103))
  for obj in t.parts[start:]:
   if obj['Properties'].get('CanCollide'):
    obj['Properties'].update(CanCollide=False,CanQuery=False,CanTouch=False)
 # Front and back splines leave more than half a metre to the pavement.
 for a,b,c,d in [(3.04+2.71j,3.05+7.6j,7.42+2.29j,6.22+7.9j),
                 (3.4+7.63j,4.32+12.3j,6.19+7.95j,5.26+12.62j),
                 (-2.98+2.71j,-3.04+7.84j,-8.98+3.21j,-8.7+5.46j)]:
  for i in range(5):
   f=i/4
   l=a+(b-a)*f
   r=c+(d-c)*f
   n=max(2,round(abs(l-r)/.87))
   for j in range(n+1):
    v=l+(r-l)*j/n+polar(rng.random()*6.28)*rng.uniform(.04,.28)
    if j==0 or rng.random()<.24:tuft(t,*xy(v),.049,rng,rng.uniform(.47,.89))
    else:shrub(t,*xy(v),rng,rng.uniform(.61,1.18))
 # Keep a low arching border along the brick wing and clear the door.
 for j in range(11):
  shrub(t,7.65-.117*j,1.65+j*.862,rng,rng.uniform(.86,1.28))

def skylight():
 v=polar(14*pi/180)
 return site_polygon(point(17.1,130.4),U*v,[(-7,-9.4),(7,-9.4),(7,9.4),(-7,9.4)])
def lantern(put,parts):
 t=Site(put,parts,point(17.1,130.4),U*polar(14*pi/180))
 for k in [-1,1]:
  t.box('Clerestory',k*7,0,north_height-.23,.184,19.08,1.99,'9ab9c5','Glass',Transparency=.426)
  t.box('Clerestory',0,k*9.4,north_height-.23,14.15,.193,1.99,'9ab9c5','Glass',Transparency=.426)
  for i in range(-3,4):
   t.box('Roof stile',k*7,i*2.959,north_height-.246,.239,.132,2.07,'b8bdb5','Metal')
   t.box('Roof stile',i*2.228,k*9.4,north_height-.246,.132,.244,2.07,'b8bdb5','Metal')
 t.box('Reading lantern',0,0,north_height+1.672,14.603,19.529,.183,'a5b5b6','Metal',solid=True)
 t.box('Light well',0,0,north_height+1.608,14.111,18.996,.069,'d8e0de')
 for y in (-6.22,-.104,6.015):
  t.box('Tie beam',0,y,north_height+1.043,14.259,.272,.241,'ebe8e2')
def interior(put,parts,fill,g):
 from hitt_spaces import collective,sign
 from details import pair
 first_level=first(g); fifth_level=fifth(g)
 # 1 has no exterior exit. Both visitor entrances open on the second floor.
 lower=grade-story
 for poly in S.get_parts(first_level):
  for a,b in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
   a,b=complex(*a),complex(*b);w=abs(b-a)
   if w>.029:
    put('Lower wall',(a+b)/2,lower+1.841,(w+.027,story,.262),'d9d1bc','Concrete',(b-a)/w)
 core1=staircase(put,parts,point(-18,33),U,5,lower)
 core2=staircase(put,parts,point(-11,84),U,4,lower,True)
 assert first_level.covers(core1) and first_level.covers(core2)
 # Suggested public routes and core spacing are reviewed against all five plans.
 for f in range(1,6):
  top=grade+story*(f-2)
  s=Site(put,parts,O,U,top)
  slab=first_level if f==1 else fifth_level if f==5 else g
  if f>=2:slab=slab.difference(core1)
  if 2<=f<=4:slab=slab.difference(core2)
  fill(slab,top,.213,['b8b3a3','cebb9a','899899','9a9592','ac9b91'][f-1],'Marble' if f==2 else 'SmoothPlastic',.064)
  fill(slab,top-.214,.039,'ebe8df','SmoothPlastic',.064)
  p,_,light,_,_,lift=kit(put,parts,O,U,top)
  lift(6.027,40.454,f,5,'HITT')
  sign(s,'FLOOR '+str(f)+'   /   '+['COLLECTIONS','VISITOR ENTRANCES','STUDY COMMONS','SILENT STUDY','SPECIAL COLLECTIONS'][f-1],6.027,40.91,2.362,5.974,True)
  if f<=4:
   lift(-4.16,85.676,f,4,'NORTH')
   sign(s,'NORTH LIFTS   /   '+str(f),-4.16,86.064,2.351,3.72,True)
  if f==1:library_rooms.rooms(put,parts,first_level,O,U,lower)
  if f in (2,3):
   # The staff/archive wing has no public rooms on these two plans.
   s.box('Archive boundary',17.33,109.061,.021,17.94,.221,3.54,'c1ad99','Concrete',solid=True)
   s.box('Archive return',8.444,111.842,.021,.181,5.63,3.54,'c1ad99','Concrete',solid=True)
  collective(s,f)
  for x in (-23,-14,-4,6,16,25):
   for y in (5,14,23,32,41,50,59,68,77,86,95,104):
    q=S.Point(*pair(point(x,y)))
    if y>=93 and f in (2,4) and x<16:continue
    if f in (3,4) and x>4 and 8<y<37:continue
    if slab.contains(q.buffer(1.721)):
     light(x,y,3.343 if f<5 else 4.118)
     # In 201A the recessed fittings replace the surface-mounted bars.
     # Keep their existing light sources and ceiling coverage.
     if f==2 and 0<x<27 and 46<y<88:parts[-1]['Properties']['Transparency']=1
     # Commons and LibTECH share overlapping pools of light. Avoid
     # washing out the laminate and letting it spill across the LCDs.
     study=(f==2 and (41<=y<=86 or (x< -9 and y<24))) or (f==4 and 0<x<27 and 82<y<110)
     parts[-1]['Children'][0]['Properties'].update(Range=27.5 if study else 31.5,Brightness=.493 if study else 1.026,Color=[1,.939,.863])
 legacy(put,parts)
 lantern(put,parts)

def sliding_glass(put,parts,panel,q,u):
 # Narrow aluminum stiles, automatic header, vision marks and lower kick.
 # Attach only moving shapes to the same panel as the original prompt.
 t=Site(put,parts,q,u)
 front=local(q).imag<2
 col='665e55' if front else '849395'
 t.box('Door operator',0,0,3.021,2.659,.431,.207,col,'Metal')
 t.box('Motion sensor',0,-.238,3.043,.226,.113,.104,'222526','Glass')
 start=len(parts)
 for x in (-1.176,0,1.176):
  t.box('Aluminum door',x,0,.134,.074,.168,2.884,col,'Metal')
 for z,h in ((.127,.173),(.975,.079),(2.39,.082),(2.922,.089)):
  t.box('Door rail',0,0,z,2.423,.172,h,col,'Metal')
 for side in [-1,1]:
  for j in range(9):
   t.box('Vision strip',.244*(j-4),side*.079,1.454,.141,.017,.045,'eee7d3','SmoothPlastic')
  for x in (-.614,.614):
   t.box('Decal backing',x,.081*side,1.541,.257,.024,.251,'353939')
   t.label('Window mark','UCF',x,.106*side,1.596,.225,.115,'efc765',face='Front' if side==1 else 'Back')
 panel['Children'].extend(parts[start:])
 del parts[start:]
 if front or local(q).imag>109:
  t.box('Entry mat',0,1.465,.151,3.51,2.478,.024,'42413d','Fabric')
  for x in [-1.746,1.746]:t.box('Mat binding',x,1.465,.163,.026,2.487,.021,'a59780','Metal')
  for j in range(16):t.box('Mat rib',0,.32+j*.151,.167,3.472,.029,.016,'555554','Fabric')
