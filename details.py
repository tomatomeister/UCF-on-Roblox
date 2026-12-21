"""Architectural kit. Horizontal coordinates in metres, positive local depth into building."""
import math
from shapely.geometry import Point,LineString,Polygon
cream='f1ead8'; wood='a66d45'; dark='24343d'; gold='ffc453'; blue='315d75'; sage='477765'
def kit(put,parts,o,u,h=0):
 def place(label,x,y,z,w,d,height,color=cream,mat='SmoothPlastic',**kw):
  put(label,o+u*complex(x,y),h+z+height/2,(w,height,d),color,mat,u,**kw)
 def sign(text,x,y,z,w,rev=False):
  place('Sign',x,y,z,w,.09,.64,dark)
  face='Front' if rev else 'Back'
  # A SurfaceGui fills the face using the default canvas.
  props={'Face':face,'CanvasSize':[int(w*150),96]}
  parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Wayfinding',Properties=props,Children=[dict(ClassName='TextLabel',Name='Text',Properties=dict(Text='  '+text+'  ',TextScaled=True,TextColor3=[1,.84,.48],BackgroundTransparency=1,Position={'UDim2':[[.055,0],[.065,0]]},Size={'UDim2':[[.89,0],[.87,0]]},Font='GothamBold'))])]
 def light(x,y,z=3.23):
  place('Light',x,y,z,1.5,.41,.06,'fff3d4','Neon',CanCollide=False)
  parts[-1]['Children']=[dict(ClassName='PointLight',Name='Warm white',Properties=dict(Brightness=.42,Range=22,Color=[1,.91,.79]))]
 def chair(x,y,side=1,color=blue):
  place('Chair',x,y,.15,.54,.54,.36,color,'SmoothPlastic')
  place('Back',x,y+.23*side,.46,.54,.09,.52,color,'SmoothPlastic')
 def table(x,y,w=1.8):
  place('Oak',x,y,.73,w,.85,.08,'d7ad7a','Wood')
  for a in [-1,1]:
   place('Frame',x+a*(w/2-.14),y,0,.09,.67,.73,dark,'Metal')
   chair(x,y+.87*a,a)
 def lift(x,y,n,count,title):
  place('Lift surround',x,y,0,3,.7,3.27,dark,'Metal')
  for a in [-1,1]:place('Brushed steel',x+a*.52,y-.36,.02,1,.1,2.5,'888d8b','Metal')
  sign(f'{title}  •  {n}',x,y-.44,2.58,2.86)
  for j in (-1,1):
   if 1<=n+j<=count:
    place('Lift'+str(j),x+j*1.27,y-.42,1.25,.21,.12,.26,gold,'Neon')
    parts[-1]['Children']=[dict(ClassName='ProximityPrompt',Name='Lift',Properties=dict(ActionText='Floor '+str(n+j),ObjectText=title+' • Elevator',KeyboardKeyCode='E' if j==1 else 'Q',MaxActivationDistance=10,RequiresLineOfSight=False,HoldDuration=.2))]
 return place,sign,light,table,chair,lift

def tower(put,parts,fill,g):
 o=351.3566835+509.6536464j
 u=complex(.509,.861);u/=abs(u)
 P=lambda x,y:o+u*complex(x,y)
 def slab(x,y,w,d,h):
  z=P(x,y);put('Slab',z,h-.12,(w,.24,d),'e2d4bf','Concrete',u)
 p,sign,lamp,table,chair,lift=kit(put,parts,o,u)
 p('Portico',0,-1.63,3.32,10.9,3.7,.27,'618f85','Metal')
 for x in [-4.62,4.62]:
  p('Pier',x,-2.92,0,.59,.59,3.36,'b48570','Brick')
  p('Foot',x,-2.92,0,.92,.92,.63,'95624c','Brick')
  p('Vertical trim',x,-.2,3.6,.45,.5,22.5,'fbdfba')
 sign('TOWER   III',0,-3.54,3.16,6.6)
 import residence
 residence.interior(put,parts,fill,g,staircase)
def pair(z):return (z.real,z.imag)
def commons(put,parts,fill,g,k,name):
 from cmath import exp
 o,u={'88':(52-697j,.98+.20j),'95':(-190+35j,1),'1':(-223-320j,.866-.5j)}[k]
 u/=abs(u)
 p,sign,lamp,table,chair,lift=kit(put,parts,o,u,.15)
 ceiling={'88':8,'95':4,'1':5}[k]
 fill(g,ceiling,.21,'ece9de','Concrete',.32)
 def fits(x,y,r):return g.contains(Point(*pair(o+u*complex(x,y))).buffer(r))
 for x in range(-80,81,10):
  for y in range(-90,91,10):
   if fits(x,y,2):
    p('Pendant',x,y,ceiling-.42,2,.7,.4,dark,'Metal')
    lamp(x,y,ceiling-.49)
    parts[-1]['Children'][0]['Properties'].update(Range=min(59,ceiling*4.6),Brightness=.69)
 if k=='88':
  # Painted maple deck. Inlaid lines never catch the avatar's feet.
  def stripe(x,y,w,d,c=cream):p('Paint',x,y,.112,w,d,.017,c,CanCollide=False)
  p('Maple',0,0,.03,19,33,.06,'e3b574','WoodPlanks')
  stripe(0,0,15.3,.085)
  for s in (-1,1):
   stripe(7.6*s,0,.09,28.7)
   stripe(0,14.3*s,15.3,.09)
   p('Key',0,11.38*s,.091,4.85,5.73,.016,dark,CanCollide=False)
   for t in (-1,1):stripe(2.44*t,11.38*s,.09,5.8)
   stripe(0,8.5*s,4.95,.09)
   p('Pad',0,15.6*s,0,1.2,.8,2.2,dark,'Fabric')
   p('Bracket',0,14.41*s,2.17,.31,2.75,.32,'8b9496','Metal')
   p('Glass board',0,13.05*s,2.95,1.83,.08,1.08,'b9dee0','Glass',Transparency=.35)
   p('Rail',0,13.05*s,2.87,1.87,.16,.1,dark)
  for y,r,n,z,c in [(0,1.8,24,.12,cream)]+[(s*y,r,n,z,c) for s in (-1,1) for y,r,n,z,c in [(8.5,1.79,24,.12,cream),(12.75,.24,12,3.05,'ef5328')]]:
   for j in range(n):
    v=exp(2j*math.pi*j/n)
    put('Rim' if z>3 else 'Paint',o+u*(y*1j+r*v),z+.15,(.065,.04,2*r*math.tan(math.pi/n)+.005),c,'SmoothPlastic',u*v,CanCollide=False)
 if k=='88':
  for x in range(-32,38,5):
   for y in range(-40,39,7):
    if (abs(x)<14 and abs(y)<21) or not fits(x,y,3.6):continue
    p('Rubber',x,y,.01,4.8,5.3,.085,'384148','Pebble')
    if x<0:
     for t in (-1,1):
      p('Rack',x+t,y+1,.1,.13,.16,2,'292d2e','Metal')
      p('Rack foot',x+t,y+.7,.1,.205,1.52,.078,'232527','Metal',CanCollide=False)
      for j in range(6):p('Adjustment',x+t,y+.906,.73+j*.17,.051,.026,.044,'a6a3a1','Metal',CanCollide=False)
      p('Plate',x+1.23*t,y+1,1.22,.18,.5,.5,'265795','Metal',Shape='Cylinder')
      for j,c in enumerate(['2962a1','3b865d','a19f98']):
       p('Collar',x+(1.345+.051*j)*t,y+1,1.47,.046,.46 if j<2 else .18,.46 if j<2 else .18,c,'Metal',Shape='Cylinder',CanCollide=False)
     p('Bar',x,y+1,1.43,3.06,.08,.08,'bcc2bd','Metal',Shape='Cylinder')
     p('Bench',x,y+.5,.1,.62,1.83,.48,'20252f','Fabric')
    else:
     for i in (-1.26,0,1.26):
      p('Treadmill',x+i,y,.1,.97,2,.21,dark)
      p('Belt',x+i,y,.31,.77,1.94,.04,'65686b')
      p('Upright',x+i,y+.81,.26,.17,.17,.99,'838a8c','Metal')
      p('Console',x+i,y+.81,1.25,.84,.44,.16,dark)
      p('Readout',x+i,y+.58,1.31,.41,.04,.07,'7adcc7','Neon')
  sign('FREE WEIGHTS     /     COURT     /     CARDIO',0,17,3.7,8,True)
 elif k=='95':
  sign('LEARNING LAB',7,1,2.7,4,True)
  for x in (-12,-8,-4,4,8,12,16,20):
   if not fits(x,2,2.8):continue
   table(x,2,2.5)
   if x>0:
    for s in (-1,1):
     p('Monitor',x+s*.53,2,.81,.77,.09,.55,dark)
     p('Keyboard',x+s*.53,1.75,.82,.52,.18,.04,'71808d')
   else:
    for j in range(4):p('Book',x+.48,2,.82+j*.07,.32,.45,.07,[sage,blue,wood,gold][j])
  p('Whiteboard',13,5.66,.86,5,.11,1.98,'faf8ef')
  for x in (-36,-30):
   for y in (-12,-7,1):
    if fits(x,y,3):table(x,y,2.7)
 else:
  sign('MILLICAN HALL    /    INFORMATION',0,6,2.8,6)
  p('Reception',0,6,0,6,1,1.1,wood,'Wood')
  p('Quartz',0,6,1.1,6.2,1.15,.11,cream,'Marble')
  for x in (-12,12):
   for y in (-10,0,10):
    for t in (-1,1):
     p('Settee',x,y+2*t,0,4,.9,.49,sage,'Fabric')
     p('Back',x,y+2.41*t,.49,4,.16,.65,sage,'Fabric')
    p('Coffee table',x,y,.03,2,.98,.47,wood,'Wood')
def staircase(put,parts,o,u,levels,z0=0,golden=False):
 # Two 10-riser flights on either side of a central rail.
 hole=Polygon([pair(o+u*z) for z in (0j,3.6+0j,3.6+5.3j,5.3j)])
 for n in range(levels-1):
  p,sign,light,*_=kit(put,parts,o,u,z0+n*3.7)
  for j in range(10):
   for side in (0,1):
    y=.18+.36*j if side==0 else 3.42-.36*j
    h=(j+1+10*side)*.185
    p('Tread',.9+1.8*side,y,h-.19,1.8,.367,.19,'d9a72c' if golden else 'c2bfb4','Metal' if golden else 'Concrete')
    p('Nosing',.9+1.8*side,y+(.14 if side else -.14),h,1.8,.042,.018,dark if golden else gold,'Metal',CanCollide=False)
    for dx in [-.85,.85]:
     px=.9+1.8*side+dx
     p('Rail',px,y,h,.065,.37,.84,'7da3af' if golden else dark,'Glass' if golden else 'Metal',Transparency=.58 if golden else 0)
     if golden:
      p('Handrail',px,y,h+.838,.071,.374,.066,'b3b5af','Metal',CanCollide=False)
      if j%3==0:p('Handrail post',px,y,h,.079,.058,.872,'a6a9a2','Metal',CanCollide=False)
  p('Landing',1.8,4.46,1.66,3.6,1.72,.19,cream,'Concrete')
  p('Landing rail',1.8,5.25,1.85,3.6,.11,1,dark)
  for x in (.05,3.55):p('Guard',x,4.46,1.85,.09,1.7,1,dark)
  sign('STAIRS   /   '+str(n+1)+' – '+str(n+2),1.8,5.15,2.31,2.66)
 p,*_=kit(put,parts,o,u,z0+(levels-1)*3.7)
 for x in (.05,3.55):p('Guard',x,2.65,0,.08,5.3,1,dark)
 p('Guard',1.8,5.25,0,3.6,.1,1,dark)
 p('Guard',.9,.03,0,1.8,.1,1,dark)
 return hole
def palm(put,q,h):
 put('Palm',q,h/2,(.36,h,.36),'846347','Wood')
 detailed=abs(q-(233+519j))<165 or abs(q)<314
 if detailed:
  for j in range(6):
   put('Palm bark',q,h-.37*j-.1,(.48,.13,.48),'796445','Wood',CanCollide=False)
  for j in range(5):
   v=complex(math.cos(j*1.26),math.sin(j*1.26))
   put('Crownshaft',q+v*.32,h-.32,(.51,1.33,.42),'635930','Grass',v,CanCollide=False)
 for i in range(13 if detailed else 8):
  a=i*2.4+q.real*.71+q.imag*.39
  u=complex(math.cos(a),math.sin(a))
  reach=0
  level=h-.09
  lift=.33*math.cos(i*2.04)
  lengths=(.66,.73,.68,.52,.39) if detailed else (1.03,1.09,.78)
  widths=(.22,.49,.58,.39,.14) if detailed else (.36,.55,.21)
  for j,length in enumerate(lengths):
   angle=.78-1.55*j/(len(lengths)-1)+lift
   c=math.cos(angle);s=math.sin(angle)
   rot=[u.real*c,-u.real*s,u.imag,s,c,0,-u.imag*c,u.imag*s,u.real]
   dx=length*c;dy=length*s
   put('Frond',q+u*(reach+dx/2),level+dy/2,(length+.035,.066,widths[j]),['557035','58783c','3f5e36'][i%3],'Grass',rot=rot,CanCollide=False)
   reach+=dx;level+=dy
