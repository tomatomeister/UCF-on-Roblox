"""Regional facade, roof and public-space details. Uses source polygon axes and setbacks."""
import math,cmath
import shapely as s
from details import pair,kit
from residence import joinery
def lake(name):
 return name.startswith('Lake Claire ') and name.split()[-1].isdigit()
def axes(g):
 corners=[complex(*xy) for xy in list(g.minimum_rotated_rectangle.exterior.coords)[:4]]
 e,f=(corners[1]-corners[0]),(corners[2]-corners[1])
 if abs(f)>abs(e):e,f=f,e
 return sum(corners)/4,e/abs(e),abs(e),abs(f)
def pale_hip(put,g,height,shade='d3cbbd',sun='e9e2d5'):
 o,u,L,D=axes(g)
 run=D/2+.46
 rise=run*.29
 length=math.hypot(run,rise)
 v=run/length;t=rise/length
 for j in range(4):
  a=u*1j**j
  depth=(L if j%2 else D)/2+.46
  span=(D if j%2 else L)+.92
  c=o-a*1j*(depth-run*.5)
  z=height+.175+rise*.5
  col=shade if j%2 else sun
  mid=span-2*run
  if mid>.015:
   put('Hip center',c,z,(mid+.009,.164,length),col,'Concrete',a,rot=[a.real,a.imag*t,a.imag*v,0,v,-t,-a.imag,a.real*t,a.real*v],CanCollide=False)
  for sign in (-1,1):
   # Local Y runs up the slope, Z points toward the ridge centre.
   back=-sign*a
   up=a*1j*v
   R=[-t*back.imag,up.real,back.real,up.real*back.imag-up.imag*back.real,t,0,-t*back.real,-up.imag,-back.imag]
   put('Hip facet',c+a*(span-run)*.5*sign,z,(.164,length,run+.008),col,'Concrete',cls='WedgePart',rot=R,CanCollide=False)
  put('Eave',o-a*1j*(depth-.075),height,(span,.27,.22),'eee3ce','Concrete',a,CanCollide=False)
 put('Ridge',o,height+rise+.213,(max(.18,L-D),.113,.201),'efe6d6','Concrete',u,CanCollide=False)

def hip(put,g,height):
 o,u,L,D=axes(g)
 # Straight courses terminate at the hips. Narrow courses avoid stair-stepped roof edges.
 run=D/2+.52;rise=run*.345
 for j in range(4):
  a=u*1j**j
  span=(L if j%2==0 else D)+1.04
  depth=(D if j%2==0 else L)/2+.52
  n=22;d=run/n
  for i in range(n):
   inset=(i+.5)*d;c=o-a*1j*(depth-inset)
   ang=math.atan(.345);v=math.cos(ang);t=math.sin(ang)
   put('Clay hip',c,height+.18+inset*.345,(span-2*inset,.16,d/v+.072),('ac6e50' if j%2 else 'b67859'),'Concrete',a,rot=[a.real,a.imag*t,a.imag*v,0,v,-t,-a.imag,a.real*t,a.real*v],CanCollide=False)
  put('Eave',o-a*1j*(depth-.12),height,(span,.28,.29),'f6e6cd','Concrete',a,CanCollide=False)
 put('Ridge',o,height+rise+.23,(max(.2,L-D),.18,.24),'9d6045','Concrete',u,CanCollide=False)
def apartments(put,parts,a,b,g):
 c=(a+b)/2;L=abs(b-a);u=(b-a)/L
 if not g.contains(s.Point(*pair(c+u*.31j))):u=-u
 p,F,*_=joinery(put,parts,c,u,0)
 n=max(1,round(L/4.33))
 if n%2==0 and L>25:n+=1
 pitch=L/n
 for j in range(n):
  x=(j+.5)*pitch-L/2
  portal=L>25 and j==n//2
  white=abs(j-n//2)==1
  if white:F('Ivory brick',x,-.22,.15,pitch,.28,10.86,'e4dccb','Brick')
  for f in range(3):
   h=f*3.7
   if portal:
    F('Breezeway shade',x,-.186,h+.036,3.51,.18,3.18,'322e29')
    if f:
     F('Gallery wall',x,-.36,h+.02,3.66,.25,1.14,'884b37','Brick')
     F('Rail',x,-.39,h+1.21,3.61,.12,.09,'ada695','Metal')
    continue
   if f==2 and not white:F('Upper render',x,-.19,h,pitch,.19,3.66,'e2d7bf')
   w=min(2.41,pitch*.66)
   F('Window frame',x,-.392,h+1,w+.19,.086,1.91,'644537')
   F('Tinted window',x,-.451,h+1.09,w,.053,1.73,'425560','Glass')
   F('Sash',x,-.49,h+1.08,.072,.05,1.75,'b5ae99','Metal')
   F('Horizontal sash',x,-.49,h+2.28,w,.052,.054,'bebbb1')
   F('Lintel',x,-.383,h+3.04,pitch,.1,.1,'a2785e','Brick')
   if white and f:
    for side in [-1,1]:
     for r in [-1,1]:F('Brick inset',x+side*.132,-.376,h+.15+r*.131,.211,.052,.209,'aa6e4f','Brick')
def rwc(put,parts):
 # Faceted rotunda beside the north-facing lobby.
 origin=86-660j
 for j in range(24):
  r=cmath.exp(1j*j*math.pi/12);c=origin+r*7.72
  _,F,*_=joinery(put,parts,c,r*1j,0)
  F('Rotunda panel',0,0,.36,2.08,.25,10.93,'445461' if j%6<4 else 'b7986d','Glass' if j%6<4 else 'Concrete')
  F('Rotunda rib',1.01,-.17,.46,.094,.109,10.92,'c4bdad','Metal')
  for h in [1.34,2.79,4.31,5.84,7.37,8.9,10.43]:F('Rail',0,-.16,h,2.05,.082,.056,'beb9ac','Metal')
  F('Overhang',0,1.32,11.24,2.57,5.48,.49,'636666','Metal')
def stripe(put,parts,g,sport):
 o,u,L,D=axes(g)
 if sport not in ('soccer','tennis','basketball','american_football') or min(L,D)<8:return
 _,F,*_=joinery(put,parts,o,u,0)
 def paint(x,y,w,d):F('Court line',x,y,.101,w,d,.024,'ece7d6')
 w=min(L-.8,23.77 if sport=='tennis' else 28 if sport=='basketball' else 109.7)
 d=min(D-.8,10.97 if sport=='tennis' else 15 if sport=='basketball' else 68)
 for side in [-1,1]:
  paint(0,d/2*side,w,.095)
  paint(w/2*side,0,.095,d)
  if sport=='tennis':
   paint(0,side*d*.375,w,.064);paint(side*w*.267,0,.064,d*.75)
  elif sport=='soccer' and w>48:
   paint(side*(w/2-14),0,.1,d*.6)
   for k in [-1,1]:paint(side*(w/2-7),k*d*.3,14,.1)
 paint(0,0,.096,d)
 if sport=='tennis':
  paint(0,0,w*.534,.067)
  F('Tennis net',0,0,.14,.048,d+.78,.87,'293732','Fabric',Transparency=.45)
  F('Net tape',0,0,1.01,.065,d+.78,.066,'f7f5e9')
 if sport=='soccer' and w>48:
  for j in range(32):
   a=cmath.exp(1j*j*math.pi/16);put('Centre circle',o+u*a*8,.113,(.093,.024,1.59),'ece7d6','SmoothPlastic',u*a,CanCollide=False)

def stadium(put,parts,fill,g):
 # Separate the outer rim from the stepped stands and preserve the mapped field.
 poly=max(s.get_parts(g),key=lambda v:v.area)
 field=s.Polygon(max(poly.interiors,key=lambda r:r.length))
 rim=s.Polygon(poly.exterior)
 q=complex(*field.centroid.coords[0])
 prev=field
 for j in range(21):
  outer=field.buffer(1.79*(j+1),quad_segs=4,join_style='round').intersection(rim)
  h=6.05+(j+1)*.474
  fill(outer.difference(prev),h,.29,'a6a59c' if j%5 else '737672','Concrete',.48)
  prev=outer
 fill(rim.difference(prev),16,.25,'b5b6af','Concrete',.24)
 for side in [-1,1]:
  p,F,_,_,_,_,_,sign,_=joinery(put,parts,q,1,0)
  for yard in range(-49,50):
   if yard%5:
    for x in (5.64,23.61):F('Hash',side*x,yard*.9144,.106,.61,.094,.024,'eee4c9')
  for mark in range(-4,5):
   F('Yard plaque',side*15.84,mark*9.144,.113,2.26,3.81,.026,'3f803f','Grass',Transparency=1)
   parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Field paint',Properties=dict(Face='Top',CanvasSize=[145,232]),Children=[dict(ClassName='TextLabel',Name='Yards',Properties=dict(Text=str(50-abs(mark)*10),Rotation=90*side,TextScaled=True,TextColor3=[.98,.96,.89],BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='GothamBold'))])]

  for y in [-54.8,54.8]:
   F('Goal post',side*2.82,y,3.08,.134,.13,6.54,'edd038','Metal')
  F('Upright',0,side*55.6,0,.19,.19,3.13,'f2c734','Metal')
  F('Crossbar',0,side*54.8,3.04,5.78,.19,.14,'f2c734','Metal')
  F('Offset',0,side*55.2,3.04,.18,.9,.18,'f2c734','Metal')
  for row in range(9):
   y=(55.55+row*1.07)*side
   F('End terrace',0,y,0,50,1.09,.61+row*.671,'a8a6a1','Concrete')
  for x in [-21,21]:
   F('Screen support',x*.48,side*94,15.6,.9,.88,6.98,'525858','Metal')
  F('Screen surround',0,side*94,18.47,28,1.24,10.68,'252929','Metal')
  F('Video screen',0,side*93.28,19.01,26.33,.17,9.22,'334148','Glass')
  sign('BOUNCE HOUSE',0,side*93.06,23.38,16,side<0)
 for j in range(6):
  for side in [-1,1]:
   y=-58+j*23.2
   p,F,*_=joinery(put,parts,q+complex(side*71,y),1j*side,0)
   F('Floodlight tower',0,0,15.7,.44,.48,12,'939793','Metal')
   for row in range(2):
    for k in range(5):F('Floodlight',k*.68-1.36,.05,26+row*.67,.596,.32,.58,'f0e8cd','Metal')
 # Four levels on the west side. The design images show open decks facing
 # the field and deep fins between two dark cores facing the entrance plaza.
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,q,1j,0)
 dark='303338'
 alloy='aeb3b3'
 pale='eee9d9'
 for floor in range(4):
  z=16.11+floor*3.84
  F('Roth deck',0,79.25,z,90,19.72,.34,'c0bfb7','Concrete')
  F('Balcony lip',0,69.42,z+.19,90.06,.29,.38,'e6e0d2','Concrete')
  F('Balcony glass',0,69.56,z+.55,89.7,.084,.79,'657777','Glass',Transparency=.34)
  for k in range(29):
   x=(k-14)*3.03
   F('Balcony post',x,69.54,z+.48,.071,.125,.98,alloy,'Metal')
   F('Sky glazing',x,73.62,z+.39,2.94,.157,3.28,'30434a','Glass')
   F('Sky jamb',x-1.49,73.6,z+.31,.137,.34,3.56,'aeaaa1','Metal')
   if floor<3:F('Suite partition',x-1.49,80.48,z+.34,.113,13.37,3.5,'605f57')
   if k%2==0:F('Suite soffit light',x,71.52,z+3.72,1.05,.114,.057,'ffedbc','Neon')
  F('Balcony rail',0,69.54,z+1.34,90,.11,.102,'525c62','Metal')
  F('West curtain wall',0,88.67,z+.33,62.6,.16,3.51,'34434f','Glass')
  F('West edge',0,88.91,z,62.7,.48,.31,'a5a39b','Metal')
  for side in (-1,1):
   F('Suite return',side*44.8,81.16,z+.28,.21,15.32,3.6,'3e474c','Glass')
 for j in range(-16,17):
  F('West sun fin',j*1.86,89.32,16.22,.179,1.26,15.21,'dcd7cb','Metal')
 for x in range(-28,29,7):
  F('West stilt',x,89.88,.08,.46,.56,16.11,'909592','Metal')
 for side in (-1,1):
  x=35.86*side
  F('Roth access tower',x,91.52,0,9.08,6.36,32.28,'696767','Concrete')
  F('Roth portal',x,94.735,.07,6.13,.28,3.54,'25363f','Glass')
  for dx in (-2.85,-1.42,0,1.42,2.85):F('Portal frame',x+dx,94.93,.07,.095,.15,3.53,'bfbdb4','Metal')
  F('Entry blade',x,95.07,3.76,12.65,3.46,.38,'c3c4c1','Concrete')
  sign('ROTH TOWER',x,96.848,3.71,6.92,True)
  parts[-1]['Properties'].update(CanCollide=False,CanQuery=False,CanTouch=False)
  F('Charcoal screen',x,93.31,16.02,15.78,3.39,15.97,dark,'Metal')
  for j in range(-3,4):
   F('Tower slit',x+j*1.86,95.026,17.98,.62,.082,10.53,'62747c','Glass')
   F('Tower blade',x+j*1.86-.41,95.279,17.73,.116,.62,11.09,'d6d3cd','Metal')
  F('Tower canopy',x,87.14,32.1,19.87,19.31,.62,pale,'Metal')
  for dx in (-7.23,7.23):F('Open frame',x+dx,92.86,.09,.473,.51,16.36,alloy,'Metal')
 F('Press roof',0,79.72,31.51,92.11,24.51,.64,pale,'Metal')
 F('Projecting fascia',0,67.51,31.32,92.33,.23,.92,'f5f2ed','Metal')

def lanes(put,parts,g):
 inner=s.Polygon(max(max(s.get_parts(g),key=lambda t:t.area).interiors,key=lambda r:r.length))
 for i in range(1,9):
  row=inner.buffer(1.12*i,quad_segs=4)
  pts=[complex(*q) for q in row.simplify(.21).exterior.coords]
  for a,b in zip(pts,pts[1:]):
   if abs(a-b)>.05:put('Track lane',(a+b)*.5,.06,(abs(b-a)+.04,.035,.089),'f9e5d7','SmoothPlastic',(b-a)/abs(b-a),CanCollide=False)
