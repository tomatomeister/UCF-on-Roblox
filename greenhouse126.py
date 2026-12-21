"""Arboretum greenhouse. The mapped footpath ends on the northwest gable."""
import math,random
from district import axes
from details import kit
key='a2852180376'
def create(put,parts,g):
 o,axis,length,width=axes(g)
 u=axis*1j if axis.imag>0 else -axis*1j
 p,sign,*_=kit(put,parts,o,u)
 iron='353932';glass='a3b9b3';brick='995d44';stone='c4b7a0'
 W=width/2;D=length/2;h=2.91;rise=2.225
 rng=random.Random(126)
 def f(*a,**kw):
  p(*a,**kw,CanCollide=False,CastShadow=False)
 p('Greenhouse paving',0,0,.016,width,length,.12,stone,'Concrete')
 p('Threshold',0,-D-.37,.026,2.19,.94,.097,'cfc7b8','Concrete')
 for side in (-1,1):
  x=side*W
  p('Brick knee',x,0,.081,.206,length,.633,brick,'Brick')
  p('Sill stone',x,0,.715,.25,length,.086,stone,'Concrete')
  p('Side glass',x,0,.8,.041,length,h-.8,glass,'Glass',Transparency=.71)
  for z in (.81,1.093,1.918,2.865):f('Side rail',x,0,z,.102,length,.051,iron,'Metal')
  for i in range(19):
   y=-D+i*length/18
   f('Side upright',x,y,.795,.092,.059,h-.77,iron,'Metal')
   if i<18:
    # Low panels hinge outward at the top edge.
    c=math.cos(.27);s=-side*math.sin(.27)
    rot=[u.real*c,u.real*s,u.imag,-s,c,0,-u.imag*c,-u.imag*s,u.real]
    f('Vent pane',x+side*.135,y+length/36,1.12,.038,length/18-.032,.81,'91a9a6','Glass',rot=rot,Transparency=.4)
    f('Vent frame',x+side*.135,y,1.12,.048,.044,.81,iron,'Metal',rot=rot)
  f('Vent lip',x+side*.241,0,1.116,.077,length,.047,iron,'Metal')
  # Sloping roof in the same local coordinates as the frame.
  slope=math.atan2(rise,W)
  c=math.cos(slope);s=side*math.sin(slope)
  rot=[u.real*c,u.real*s,u.imag,-s,c,0,-u.imag*c,-u.imag*s,u.real]
  run=math.hypot(W,rise)
  p('Glass roof',x/2,0,h+rise/2-.025,run+.073,length+.171,.05,'aab8ad','Glass',rot=rot,Transparency=.62)
  for i in range(19):
   y=-D+i*length/18
   f('Roof rafter',x/2,y,h+rise/2-.056,run+.124,.067,.112,iron,'Metal',rot=rot)
  for k in range(1,5):f('Purlin',x*k/5,0,h+rise*(1-k/5)-.052,.073,length,.09,iron,'Metal')
  f('Gutter',x,0,h-.059,.17,length+.264,.122,iron,'Metal')
  for k in range(8):
   y=-D+.74+k*(length-1.48)/7
   f('Shade strip',x*.56,y,h+rise*.44+.039,run*.774,.263,.039,'384a40','Metal',rot=rot)
  y=side*D
  gap=1.055 if side<0 else 0
  for direction in (-1,1):
   center=direction*(W+gap)/2
   p('End brick',center,y,.079,W-gap,.159,.628,brick,'Brick')
   p('End glazing',center,y,.706,W-gap,.045,h-.706,glass,'Glass',Transparency=.69)
   for z in (.684,1.193,1.861,2.479,h):f('End rail',center,y,z,W-gap,.093,.052,iron,'Metal')
  for i in range(-6,7):
   x=W*i/6
   z=2.38 if side<0 and abs(x)<gap else .69
   f('Gable muntin',x,y,z,.051,.091,h+rise*(1-abs(x)/W)-z,iron,'Metal')
  for i in range(16):
   w=2*W*(1-(i+.5)/16)
   f('Gable glass',0,y,h+i*rise/16,w,.038,rise/16,glass,'Glass',Transparency=.69)
  for k in range(4):f('Gable rail',0,y,h+k*rise/4,2*W*(1-k/4),.085,.056,iron,'Metal')
 for x in (-1.06,1.06):
  p('Entry post',x,-D,.11,.089,.156,2.32,iron,'Metal')
  p('Post shoe',x,-D,.108,.163,.245,.211,stone,'Concrete')
 p('Entry lintel',0,-D,2.388,2.19,.131,.092,iron,'Metal')
 f('Upper light',0,-D,2.48,2.09,.036,.425,glass,'Glass',Transparency=.72)
 f('Roof spine',0,0,h+rise-.048,.141,length+.338,.132,iron,'Metal')
 for i in range(16):f('Ridge finial',0,-D+i*length/15,h+rise+.081,.056,.058,.165,iron,'Metal')
 for j,label in enumerate(('161','4160')):
  f('Address plaque',-3.51+j*.66,-D-.098,2.005,.565,.083,.327,'1e2226','Metal')
  parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Address',Properties=dict(Face='Back',CanvasSize=[165,96]),Children=[dict(ClassName='TextLabel',Name='Number',Properties=dict(Text=label,TextScaled=True,TextColor3=[1,1,1],BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='GothamBold'))])]
 def pot(x,y,z,r,tall=False):
  color=rng.choice(['9f6249','ae8d66','54524c','c8b898'])
  upright=[0,-u.real,u.imag,1,0,0,0,u.imag,u.real]
  def roundel(name,z0,diameter,height,tint,mat):
   put(name,o+u*complex(x,y),z0+height/2,(height,diameter,diameter),tint,mat,u,rot=upright,Shape='Cylinder',CanCollide=False)
  roundel('Plant pot',z,r*1.59,r*1.46,color,'Concrete')
  roundel('Pot rim',z+r*1.29,r*1.83,r*.29,color,'Concrete')
  roundel('Soil',z+r*1.57,r*1.63,.024,'493832','Ground')
  kind=rng.randrange(4)
  leafColor=(('466331','547332','739443'),('506e39','749353','456135'),('345641','55715a','497053'),('608035','88974c','756942'))[kind]
  base=z+1.57*r
  for k in range(8):
   a=k*math.tau/8+rng.random()*.33
   outer=k%2==0
   angle=rng.uniform(.78,1.42) if outer else rng.uniform(.13,.74)
   if tall:angle*=.57
   t=math.sin(angle);c=math.cos(angle);v=u*complex(math.cos(a),math.sin(a))
   rot=[v.real*c,v.real*t,v.imag,-t,c,0,-v.imag*c,-v.imag*t,v.real]
   length=r*rng.uniform(1.45,2.38)*(2.4 if tall else 1)*(.81 if kind==3 else 1)
   distance=length*t*.47
   pos=o+u*complex(x,y)+v*distance
   put('Leaf',pos,base+length*c*.46,(r*.216,length,r*(.44 if tall else .76)),rng.choice(leafColor),'SmoothPlastic',u,rot=rot,CanCollide=False,CastShadow=False)
   parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
  if kind==3 and not tall:
   for k in (-1,1):
    stemHeight=r*(2.24+k*.27)
    f('Stem',x+r*k*.22,y,base,.019,.019,stemHeight,'637342')
    f('Bloom',x+r*k*.22,y,base+stemHeight-.038,.089,.089,.086,'e4a754' if k<0 else 'ddbdb1',Shape='Ball')
 for side in (-1,1):
  for k in range(5):pot(side*(1.59+.49*k),-D-.48,.065,.222,k==2)
  for y in (-2.54,2.58):
   x=side*2.36
   p('Propagation bench',x,y,.903,1.79,4.46,.076,'858a80','Metal')
   for dx in (-.76,.76):
    for dy in (-2.079,2.079):p('Bench leg',x+dx,y+dy,.126,.077,.077,.777,iron,'Metal')
   for k in range(7):
    pot(x+side*.426,y-1.88+k*.62,.979,.178,k%3==0)
    pot(x-side*.426,y-1.81+k*.62,.979,.221)
 return h+rise+.246
