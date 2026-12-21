"""Student Union rotunda, folded stair, barrel rails and circular roof.

No image assets. The inlay is a hand-drawn model interpretation. The
glass, brass stanchions, galleries and stair forms follow the public views.
"""
from math import acos,ceil
import numpy as np
import union_inlay
from tension import triangle
from union_space import *

second,third=floors[1:]
radii=(9.49,8.71)
away=polar(215*pi/180)
offset=10.79
sc=atrium+offset*away
su=away*1j
radius=2.336
run=4.13
dome=7.56
def opening(index):return S.Point(*xy(atrium)).buffer(radii[index-1],quad_segs=16)
def stair_hole():
 local_hole=S.box(-radius,-run,radius,0).union(S.Point(0,0).buffer(radius,quad_segs=12))
 return world(local_hole,sc,su)
def guard(s,i):
 # A semicircular stair return projects into the gallery opening.
 r=radii[i-1];mid=215*pi/180
 theta=acos((offset**2+r*r-(radius+.015)**2)/(2*r*offset))
 start,end=mid+theta,mid+2*pi-theta
 n=60
 def band(title,R,z,w,h,c,mat='SmoothPlastic',**kw):
  s.ring(title,0,0,z,R,w,h,c,mat,n,start,end,**kw)
 band('Cantilever',r+.084,-.455,.369,.47,white)
 band('Plaster reveal',r-.107,-.164,.06,.177,stone)
 band('Fascia shadow',r-.134,-.048,.091,.06,'897d72')
 if i==1:
  band('Rail kerb',r,.006,.168,.107,'504748')
  band('Rail safety',r,.018,.076,1.081,steel,Transparency=1,solid=True,CastShadow=False)
  for h in (.249,.455,.664,.873,1.099):
   band('Stainless balcony rail',r,h,.061 if h<1 else .098,.044 if h<1 else .077,'9a9d9c','Metal')
  for j in range(31):
   a=start+(end-start)*j/30
   s.cylinder('Roundel post',*xy(polar(a)*r),0,.061,1.156,steel)
 else:
  band('Gallery parapet',r+.02,0,.26,1.09,white,solid=True)
  band('Gallery rail base',r+.02,1.08,.315,.047,'cbc5bb')
  band('Gallery handrail',r+.01,1.167,.104,.082,steel,'Metal')
  for j in range(30):s.cylinder('Gallery clip',*xy(polar(start+(end-start)*j/29)*r),1.09,.05,.103,steel)
 for j in range(28):
  a=start+(end-start)*(j+.5)/28
  disk(s,*xy(polar(a)*(r+1.85)),-.225,.113,j%3==1)

def stairs(root,fill):
 # Local +y looks in toward the atrium, local x runs across the two flights.
 s=root.child(*xy(sc),su)
 for i,(lo,hi) in enumerate(zip(floors,floors[1:])):
  t=s.child(0,0,z=lo)
  rise=hi-lo
  step=rise/24
  tread=run/12
  for sign in (-1,1):
   cx=sign*radius*.5
   for j in range(12):
    y=-run+(j+.5)*tread
    h=(j+1 if sign<0 else 24-j)*step
    t.box('Tread',cx,y,h-.178,radius+.014,tread+.006,.178,'b69a87','Marble',solid=True)
    t.box('Brass trim',cx,y+sign*(tread/2-.029),h+.001,radius-.18,.049,.018,'856749','Metal')
    t.box('Stair cheek',sign*(radius-.055),y,h-.18,.163,tread+.002,1.136,white,'SmoothPlastic',solid=True)
    t.box('Newel wall',sign*.038,y,h-.176,.084,tread+.002,1.164,stone,'SmoothPlastic',solid=True)
   h0=step*.5 if sign<0 else rise+step*.5
   h1=rise*.5+step*.5
   for x in (sign*(radius-.055),sign*.068):
    t.rod('Stair coping',(x,-run,h0+.887),(x,0,h1+.887),.204,white,'SmoothPlastic',False,.169)
    t.rod('Stair handrail',(x,-run,h0+1.041),(x,0,h1+1.041),.087,steel)
    for k in range(4):
     h=h0+(h1-h0)*k/3
     t.cylinder('Railing clip',x,-run+run*k/3,h+.89,.045,.149,steel)
  z=rise*.5
  semi=S.Point(0,0).buffer(radius,quad_segs=12).intersection(S.box(-3,-.01,3,3))
  floor(t,fill,semi,z,.216,'af907b',name='Half landing',precision=.009)
  for dz,w,h,c,m,col in [(-.237,.18,1.275,white,'SmoothPlastic',True),(1.036,.214,.058,stone,'SmoothPlastic',False),(1.136,.094,.095,'a5a6a5','Metal',False)]:
   t.ring('Stair return',0,0,z+dz,radius-.049,w,h,c,m,24,0,pi,solid=col)
  for j in range(9):
   v=polar(j*pi/8)*(radius-.048)
   t.cylinder('Return clip',*xy(v),z+1.076,.044,.092,steel)
  # Upper guard separates the unoccupied part of the opening from the gallery.
  t.ring('Stairwell edge',0,0,rise-.206,radius+.052,.163,1.276,white,'SmoothPlastic',24,0,pi,solid=True)
  t.ring('Stairwell rail',0,0,rise+1.088,radius+.052,.092,.085,steel,'Metal',24,0,pi)
  for k in (-1,1):
   t.box('Stairwell guard',k*(radius+.048),-run*.5,rise-.12,.162,run,1.19,white,solid=True)
   t.rod('Stairwell rail',(k*(radius+.039),-run,rise+1.131),(k*(radius+.039),0,rise+1.131),.094,steel)
 t=s.child(0,0,z=third)
 t.box('Top rail',-radius*.5,-run,0,radius,.185,1.08,white,solid=True)
 t.rod('Upper cap',(-radius,-run,1.114),(0,-run,1.114),.085,steel)
 # Protect the underside of the upper run at ground level.
 s.box('Stair string wall',radius*.5,-run*.5,.149,radius,run,1.492,white,'SmoothPlastic',solid=True)
 s.ring('Stair plinth',0,0,.149,radius-.049,.18,(second-floors[0])*.5-.224,white,'SmoothPlastic',24,0,pi,solid=True)
 s.ring('Stair foot',0,0,.149,radius-.043,.211,.148,'51443d','Granite',24,0,pi)

def seal(s,fill):
 # Thin non-colliding inlay over the structural floor. All markings are
 # generated as geometry or text. Separate from any official identity asset.
 s.cylinder('Terrazzo field',0,0,.002,20.95,.025,'e1d5bd','Marble',Reflectance=.082)
 s.ring('Border of atrium',0,0,.005,10.845,.824,.029,'393433','Granite',n=64)
 for k in (-1,1):
  for j in (-2.47,2.47):
   s.box('Terrazzo divider',j,k*6.59,.024,.018,7.123,.016,'a49480','Metal')
   s.box('Terrazzo divider',k*6.59,j,.024,7.121,.019,.016,'a49480','Metal')
 t=s.child(0,0,polar(pi/2))
 t.cylinder('Inscription surround',0,0,.024,18*ft,.018,ink,'Granite')
 t.cylinder('Inscription ground',0,0,.04,18*ft-.104,.019,'e1d5bd','Marble')
 t.cylinder('Medallion',0,0,.058,4.245,.019,'302c30','Granite')
 union_inlay.draw(t,fill)
 # A shallow gravity curve between each pair of gold standards.
 for i in range(12):
  a,b=(polar(pi*j/6)*3.151 for j in (i,i+1))
  t.cylinder('Stanchion foot',*xy(a),.026,.339,.056,brass)
  t.cylinder('Stanchion stem',*xy(a),.061,.051,.907,brass)
  t.ball('Finial',*xy(a),.976,.125,.125,.126,'e1bc6a','Metal')
  def at(f):return *xy(a+(b-a)*f),.92-.89*f*(1-f)
  for j in range(6):
   t.rod('Braided cord',at(j/6),at((j+1)/6),.037,'332324','Fabric')
  t.box('Cord guard',*xy((a+b)*.5),.041,abs(b-a),.064,.78,'241d1c',axis=(b-a)/abs(b-a),solid=True,Transparency=1,CastShadow=False)

def skylight(root):
 t=root.child(*xy(atrium))
 # The lantern above the two galleries sits on a clipped rectangular drum.
 # Build the roof as sixteen glazed facets, with horizontal purlins.
 for r,w,z,h,c in [(8.92,1.34,top-.74,.43,'e7dfd2'),(8.22,.245,top-.57,1.833,'eee9dd'),(7.82,.79,top+.606,.529,'cfbfaa'),(7.53,.287,top+1.075,.245,'b3ac9b')]:
  t.ring('Light well',0,0,z,r,w,h,c,'SmoothPlastic',n=64)
 for r,z,d in [(8.32,top-.545,.115),(8.27,top-.397,.086),(7.547,top+.616,.132),(7.455,top+1.202,.115)]:
  t.ring('Light well moulding',0,0,z,r,d,.082,'fff7e7','SmoothPlastic',n=64)
 t.ring('Indirect light',0,0,top-.492,8.321,.04,.098,'fff1d3','Neon',n=64)
 z=top+1.183
 rise=1.932
 d=7.66
 def pos(point,h):
  p=t.loc(*xy(point))
  return np.array([p.real,h,-p.imag])
 for j in range(16):
  a,b=[polar(pi*k/8)*d for k in (j,j+1)]
  def pane(*args,**kw):t.put(*args,**kw,Transparency=.52,CastShadow=False,Reflectance=.075)
  triangle(pane,pos(a,z),pos(b,z),pos(0,z+rise),'Skylight panel','b3d7e6','Glass',.038)
  t.rod('Radial roof mullion',(*xy(a),z),(0,0,z+rise),.127,'ebe9e4','Metal',False,.113)
  for f in (.203,.447,.694,.943):
   k=z+rise*(1-f)
   t.rod('Skylight purlin',(*xy(a*f),k),(*xy(b*f),k),.073,'dfdfda','Metal',False,.073)
  if not j%2:
   lamp(t.cylinder('Roof cove',*xy(a*.975),z-.12,.208,.117,'ffffeb','Neon'),.415,24,'fff9ee')
 t.cylinder('Hub cover',0,0,z+rise-.23,1.485,.269,'efede5')
 lamp(t.cylinder('Oculus',0,0,z+rise-.267,1.032,.041,'fffbec','Neon'),.722,43,'eef6ff')
def colonnade(s):
 for i in range(8):
  # The stair and its swing wall replace the southwest support.
  v=polar((i*45+11)*pi/180)
  if i==5:continue
  x,y=xy(v*10.616)
  s.cylinder('Round pier',x,y,.149,.762,top-.369,white,'SmoothPlastic',solid=True)
  for f,z in enumerate(floors):
   for d,h,delta,c in [(1.127,.111,.019,'44403c'),(.994,.097,.108,'77716d'),(.899,.449,.197,'d6cdbf'),(.928,.044,.63,'eee7db'),(.821,.056,.681,'b5ab9e'),(.797,.034,.828,'a9a398')]:
    s.cylinder('Pier plinth',x,y,z+delta,d,h,c,'Marble' if f==0 else 'SmoothPlastic')
   if f<2:s.cylinder('Column capital',x,y,floors[f+1]-.552,.895,.346,'f0eddf','SmoothPlastic')
 for a in (-.62,.916,2.819):
  planter(s,*xy(polar(a)*11.079),floors[0]+.025,.553,2.236)
 # A pair of suspended display frames and a single truss at the balcony.
 side=s.child(0,0,polar(-.021))
 for h in (second-.419,second-.067):
  side.rod('Event truss',(2.692,-9.002,h),(2.692,9.002,h),.055,steel)
 for i in range(40):
  a,b=(second-.419,second-.067) if i%2 else (second-.067,second-.419)
  side.rod('Truss brace',(2.692,-9+i*.45,a),(2.692,-9+(i+1)*.45,b),.027,'b1b3b3')
 # Keep the view of the centre from the south entrance clear.
 for theta,title,sub,accent in [(1.104,'STUDENT  UNION','THE HEART OF CAMPUS','986026'),(.711,'GATHER','MEET  •  LEARN  •  CONNECT','285059'),(.337,'KNIGHTS','ORLANDO     FLORIDA','38282d')]:
  t=s.child(*xy(polar(theta)*9.212),polar(theta)*-1j,z=second)
  t.box('Balcony banner',0,0,-1.653,3.255,.038,1.513,accent,'Fabric')
  for sign in (-1,1):
   t.rod('Banner clip',(sign*1.414,0,-.367),(sign*1.414,.086,.264),.031,'ded8c8')
  t.label('Event name',title,0,-.034,-.861,2.829,.466,'fff3d9',face='Back')
  t.label('Event details',sub,0,-.034,-1.257,2.636,.213,'efd6a1',face='Back')
  t.box('Gold bar',0,-.026,-1.509,2.784,.021,.031,'efbc57','Metal')
def hall(root,fill):
 t=root.child(*xy(atrium))
 stairs(root,fill)
 for i in (1,2):guard(t.child(0,0,z=floors[i]),i)
 colonnade(t)
 seal(t.child(0,0,z=floors[0]),fill)
 for side in (0,1):
  # Sightline from the entry and the bright front window bays.
  for j in range(4):
   angle=(j+.5)*pi/2+side*pi/4
   x,y=xy(polar(angle)*6.7)
   carrier=t.box('Atrium daylight',x,y,second-.711+side*3.95,.029,.028,.028,white,Transparency=1,CastShadow=False)
   lamp(carrier,.891 if not side else .626,34,'fff8eb','Diffuse daylight')

def elevator(s):
 # The public plans put both lifts beside the west stair, doors facing east.
 # The two buttons share a landing center. Only the shaft model on the
 # south side serves as an interactive lift to avoid overlapping prompts.
 for i,z in enumerate(floors):
  t=s.child(-23.51,-8.91,1j,z)
  stop=(*floors,top)[i+1]-z
  t.box('Elevator core',0,.643,0,6.73,1.56,stop-.19,'dfc7a5','SmoothPlastic',solid=True)
  t.box('Elevator base',0,-.158,0,6.69,.083,.206,'393331','Granite')
  for side in (-1,1):
   x=side*1.62
   t.box('Lift surround',x,-.189,0,2.296,.151,2.624,'4b4640','Metal',solid=True)
   for k in (-1,1):
    t.box('Lift leaf',x+k*.464,-.275,.031,.911,.074,2.38,'a8a59c','Metal',solid=True)
    t.box('Lift stile',x+k*1.074,-.287,.021,.106,.134,2.48,'716d67','Metal')
   t.box('Lift header',x,-.27,2.474,2.259,.116,.122,'8d8d83','Metal')
   t.box('Threshold',x,-.384,.004,2.223,.267,.027,steel,'Metal')
   sign(t,str(i+1),x,-.273,2.748,.419,.292,False,'242321','ffcb52','Indicator')
  t.box('Call station',-.34,-.235,.942,.331,.187,.67,'766c64','Metal')
  for step in (-1,1):
   if not 0<=i+step<3:continue
   x=-1.62+step*1.27
   p=t.box('Lift'+str(step),x,-.358,1.219+.114*step,.114,.059,.118,'e6b745','Neon')
   p['Children']=[
    dict(ClassName='ProximityPrompt',Name='Lift',Properties=dict(ActionText='Floor '+str(i+1+step),ObjectText='Student Union • Elevator',KeyboardKeyCode='E' if step==1 else 'Q',MaxActivationDistance=10,RequiresLineOfSight=False,HoldDuration=.2)),
    dict(ClassName='NumberValue',Name='RiseMetres',Properties=dict(Value=abs(floors[i+step]-z)))]
  sign(t,'ELEVATORS',0,-.228,3.17,2.083,.28)
