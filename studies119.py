"""Field and research structures with measured footprint axes. Coordinates in metres."""
import math
from district import axes
from details import kit
band='a2833561050'
kiosk='a619689180'
house='a319837326'
west='a542574628'
center='a542574632'
east='a542574634'
custom={band,kiosk,west,center,east}
names={kiosk:'Reflections Kiosk',west:'Ara Drive west laboratory',center:'Ara Drive center laboratory',east:'Ara Drive east laboratory'}
tan='d7d0b9'
metal='deded6'
dark='36393b'
brick='955f49'

def frame(put,parts,o,u):
 def emit(*args,**kw):
  kw.setdefault('CanCollide',False)
  put(*args,**kw)
 p,sign,*_=kit(emit,parts,o,u)
 return p,sign

def gable(p,u,w,d,h,rise,col):
 # Two planes and overlapping end courses under the metal rake.
 angle=math.atan2(rise,w/2)
 co=math.cos(angle)
 for side in (-1,1):
  si=math.sin(angle)*side
  R=[u.real*co,u.real*si,u.imag,-si,co,0,-u.imag*co,-u.imag*si,u.real]
  run=w/2/co+.62
  p('Standing seam roof',side*w*.25,0,h+rise/2,run,d+1.09,.163,col,'Metal',rot=R)
  for end in (-1,1):
   p('Rake trim',side*w*.25,end*(d/2+.56),h+rise/2-.109,run,.123,.218,metal,'Metal',rot=R)
   for j in range(22):
    p('Gable end',0,end*d/2,h+rise*j/22,w*(1-j/22),.128,rise/22+.017,metal,'Metal')
  p('Eave gutter',side*(w*.5+.46),0,h-.21,.186,d+1.12,.218,'716e66','Metal')
  for j in range(int(d/.7)):
   p('Raised seam',side*w*.25,-d/2+j*.7,h+rise/2+.153,run,.036,.061,'777771','Metal',rot=R)

def create(put,parts,i,g):
 o,v,L,D=axes(g)
 if i==band:
  u=v if v.imag>0 else -v
  p,sign=frame(put,parts,o,u)
  # The enclosed northern end is approximately four elevenths of the roof area.
  room=L*4/11
  p('Rehearsal slab',0,0,.027,L,D,.129,'bfb9ac','Concrete',CanCollide=True)
  p('Band store',(L-room)/2,0,.15,room,D,7.19,brick,'Brick',CanCollide=True)
  p('Canopy roof',0,0,7.33,L+1.41,D+1.39,.28,'bcbdb8','Metal',CanCollide=True)
  for side in (-1,1):
   p('Band fascia',0,side*(D/2+.68),7.22,L+1.49,.16,.387,'eeece3','Metal')
   p('Canopy return',side*(L/2+.68),0,7.23,.15,D+1.43,.381,metal,'Metal')
   p('Band pilaster',L/2-1,side*(D/2+.05),.149,1.52,.21,7.15,'716d68','Metal')
  for j in range(5):
   x=-L/2+.46+j*(L-room-.8)/4
   p('Band beam',x,0,6.92,.276,D+.81,.429,'716e6a','Metal')
   for side in (-1,1):
    y=side*(D/2-.37)
    p('Band pier',x,y,.154,.447,.451,6.84,'9e9d96','Metal',CanCollide=True)
    p('Pier base',x,y,.151,.719,.729,.651,'aba59a','Concrete')
    for k in range(6):p('Knee brace',x,y-side*.084*k,5.48+k*.231,.433,.49+k*.162,.261,'878b89','Metal')
   for y in (-7,0,7):p('Rehearsal light',x,y,6.844,.24,1.97,.072,'ffefd8','Neon')
  for j in range(11):p('Canopy joist',-room*.5,-D/2+1.42+j*(D-2.84)/10,7.163,L-room,.089,.17,'888887','Metal')
  for y in (-9.2,8):
   p('Band doorway',L/2-room-.063,y,.167,.148,2.31,2.59,'403d39','Metal')
   p('Door stile',L/2-room-.156,y,.164,.067,.067,2.58,metal,'Metal')
  sign('Band Practice Facility',(L-room)/2,-D/2-.123,4.877,10.38)
  for x in (L/2-room+1.5,L/2-3):
   p('Facade light',x,-D/2-.126,2.797,.369,.257,.181,dark,'Metal')
  return 7.61
 if i==kiosk:
  # Broad shaded frontage set back from the point of the mapped kiosk.
  p,sign=frame(put,parts,o,-1)
  p('Kiosk slab',0,0,.025,8.62,6.23,.126,'c6bead','Concrete',CanCollide=True)
  p('Kiosk core',0,1.08,.14,5.24,3.15,3.16,brick,'Brick',CanCollide=True)
  p('Reflections canopy',0,-.16,3.29,8.41,5.91,.186,'847b69','Metal')
  for x in (-3.81,3.81):p('Kiosk pier',x,-2.61,.138,.636,.789,3.69,brick,'Brick',CanCollide=True)
  p('Cream fascia',0,-2.99,2.713,7.19,.163,.69,'eee6ce')
  sign('Reflections',0,-3.103,2.743,4.243)
  parts[-1]['Properties']['Transparency']=1
  label=parts[-1]['Children'][0]['Children'][0]['Properties']
  label['TextColor3']=[.52,.336,.115]
  p('Serving glass',0,-.574,1.079,4.78,.167,1.69,'263739','Glass')
  for x in (-1.2,0,1.2):p('Serving frame',x,-.691,1.083,.065,.074,1.68,dark,'Metal')
  p('Service ledge',0,-.83,1.017,4.981,.619,.091,'bcb7ab','Metal')
  for x in (-3.21,3.21):p('Litter bin',x,-3.48,.107,.465,.48,.936,'38373a','Metal')
  return 3.83
 # Metal-clad laboratory row. Long roof ridges are perpendicular to the principal gables.
 u=-1 if i in (center,east) else 1j
 w,d=(D,L) if i in (center,east) else (L,D)
 p,sign=frame(put,parts,o,u)
 h,rise=(3.22,1.57) if i==center else (4.29,2.45) if i==east else (3.53,2.36)
 p('Blockwork',0,0,0,w,d,h,tan,'Concrete',CanCollide=True)
 gable(p,u,w,d,h,rise,'88847a')
 def front(u2,W,Z):
  F,_=frame(put,parts,o,u2)
  def face(name,x,z,b,t,col,dist=.077,depth=.113):
   F(name,x,-Z/2-dist,z,b,depth,t,col,'Metal')
  return face
 f=front(u,w,d)
 if i==center:
  put('Circular grille',o-u*1j*(d/2+.179),4.221,(.216,.937,.937),dark,'Metal',u*1j,Shape='Cylinder',CanCollide=False)
  put('Grille inset',o-u*1j*(d/2+.302),4.221,(.058,.773,.773),'aeada4','Metal',u*1j,Shape='Cylinder',CanCollide=False)
  f('Center doorway',1.99,.096,1.52,2.916,'514d46')
  f('Vertical light',4.37,1.046,.856,1.864,'344449')
 elif i==east:
  f('Loading opening',0,.039,4.27,4.88,'4b4643')
  f('Loading seam',0,.045,.071,4.83,'222325',.153)
  f('Loading canopy',0,4.87,5.7,.193,'494d4f',1.61,3.29)
  f('Service door',4.25,.611,1.274,2.71,'474342')
  for j in range(4):f('Steps',4.25,.087,2.04,.549-j*.134,'acaba4',.242+.38*j,.411)
  for x in (-6.24,0,6.24):
   for j in range(6):f('Upper louver',x,(5.52 if x==0 else 4.45)+j*.111,1.47,.087,'2a3031',.154)
  south=front(1j,d,w)
  for x in (-8.4,-2.9,2.8,8.36):
   south('Roller door',x,.052,4.67,3.38,'c3c3bb')
   for j in range(9):south('Roller seam',x,.33+j*.339,4.62,.019,'92948f',.159)
 else:
  north=front(-1,d,w)
  for j in range(7):
   x=-9.8+j*2.89
   north('Lab window',x,1.23,1.99,1.236,'293534')
   north('Window bar',x,1.23,.034,1.236,'151f21',.16)
  north('Double entry',-11.959,.084,1.71,2.38,'625f54')
  north('Overhang',0,2.975,d+.216,.245,'e2ddd0',.751,1.55)
  north('Entry path',0,.021,d,.115,'c6bfae',1.13,2.27)
 return h+rise+.17

def portico(put,parts,a,b):
 mid=(a+b)/2
 if mid.imag<583 or abs(b-a)<23:return
 p,_=frame(put,parts,mid,-1)
 ivory='f4efe4'
 for x in (-10.95,-6.57,-2.19,2.19,6.57,10.95):
  put('Portico shaft',mid-x+2.48j,3.48,(6.48,.525,.525),ivory,'Concrete',rot=[0,-1,0,1,0,0,0,0,1],Shape='Cylinder',CanCollide=False)
  for z in (.096,6.647):p('Column block',x,-2.48,z,.752,.786,.294,ivory,'Concrete')
 p('Portico slab',0,-1.41,.037,24.23,3.11,.141,'c9c1ac','Concrete')
 p('Entablature',0,-1.416,6.904,24.63,3.16,.596,ivory,'Concrete')
 p('Portico coping',0,-1.45,7.477,24.92,3.53,.179,'78665b','Metal')
 for x in (-4.06,4.06):
  p('Dormer',x,1.383,7.61,1.86,2.25,1.58,ivory,'Concrete')
  p('Dormer pane',x,.234,8.037,1.027,.09,.984,'3a4646','Glass')
  p('Dormer cap',x,1.394,9.18,2.036,2.64,.181,'897871','Metal')
