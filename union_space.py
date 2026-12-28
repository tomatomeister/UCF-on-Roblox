"""Student Union (52), public interior fit and shared detailing, in metres.

The long roof line and circular skylight register the floor diagrams to
the OSM shell. Reference points are in references/student-union.json.
Floor pitches and room origins are estimates. Public capacities are not
used to guess dimensions when UCF publishes a width, length or height.
"""
from math import cos,sin,pi,sqrt
import shapely as S
from shapely.affinity import affine_transform
from commons_geometry import Site, xy, polar, rgb

key='a308490528'
O=-37.95803166-10.83896315j
U=polar(-pi/6)
atrium=-6.83-3.16j
floors=(.149,4.565,8.525)
top=12.87
west=7.73
ft=.3048
#                        centre x, y       width, depth, clear height
rooms={
 'Pegasus':(-72.50,-1.40,99*ft,118*ft,22*ft),
 'Key West':(15.51,24.30,84*ft,58*ft,9*ft),
 'Cape Florida':(15.51,24.30,80*ft,58*ft,23*ft),
}
stage_top=floors[2]+rooms['Cape Florida'][4]+.42
stone='e8dfcf'
white='f5f3eb'
paper='f6f0e4'
tan='cbac84'
rose='bc8b7d'
brass='c1924c'
ink='262427'
trim='483e39'
oak='be8a56'
steel='9d9c95'
wine='713d33'
darkglass='32434e'
def rel(p):return (p-O)/U
def world(g,o=O,u=U):return affine_transform(g,[u.real,-u.imag,u.imag,u.real,o.real,o.imag])
def local(g):return world(g,-O/U,U.conjugate())
def here(put,parts):return Site(put,parts,O,U)
def room_shape(name,margin=0):
 x,y,w,d,h=rooms[name]
 return S.box(x-w/2-margin,y-d/2-margin,x+w/2+margin,y+d/2+margin)
def coords(g,x,y):return g.contains(S.Point(x,y))
def wall(s,name,a,b,z,h,c=stone,m='SmoothPlastic',depth=.17,solid=True,**kw):
 vec=b-a
 if abs(vec)<.018:return
 return s.box(name,*xy((a+b)/2),z,abs(vec)+.008,depth,h,c,m,axis=vec/abs(vec),solid=solid,**kw)
def floor(s,fill,g,z,depth,color,mat='Marble',name='Gallery floor',solid=True,precision=.032):
 start=len(s.parts)
 if g.is_empty:return
 fill(world(g,s.o,s.u),s.h+z,depth,color,mat,precision)
 for part in s.parts[start:]:
  part['Name']=name
  if not solid:part['Properties'].update(CanCollide=False,CanTouch=False,CanQuery=False,CastShadow=False)
def lamp(part,power=.55,extent=19,tone='fff2dc',name='Warm white'):
 part.setdefault('Children',[]).append(dict(ClassName='PointLight',Name=name,Properties=dict(Brightness=power,Range=extent,Color=rgb(tone))))
def wash(s,x,y,z,w,d,bright,reach,c='fff4e1'):
 panel=s.box('Recessed light field',x,y,z,w,d,.025,white,Transparency=1,CastShadow=False)
 panel['Children']=[dict(ClassName='SurfaceLight',Name='Indirect spill',Properties=dict(Face='Bottom',Brightness=bright,Range=reach,Angle=147,Color=rgb(c),Shadows=False))]
def disk(s,x,y,z,r=.095,lit=False):
 s.cylinder('Downlight rim',x,y,z-.029,2*r+.038,.031,'b9b6aa','Metal')
 p=s.cylinder('Diffuser',x,y,z-.036,r*2,.022,'fffaec','Neon')
 if lit:lamp(p,.53,20,'ffefd7')
def sign(s,words,x,y,z,w,h=.32,rev=False,bg=ink,c='fff8e3',name='Direction'):
 u=-1 if rev else 1
 s.box(name,x,y,z,w,.058,h,bg,'SmoothPlastic')
 s.label(name+' lettering',words,x,y-.038*u,z+h*.179,w*.92,h*.64,c,face='Front' if rev else 'Back')
def exit_light(s,x,y,z,rev=False):
 sign(s,'E X I T',x,y,z,.55,.225,rev,'17634c','eeffdf','Egress')
def leaf(s,x,y,z,w=.923,h=2.23,coat='bc8857',glass=False):
 """Fixed leaf for an unmodeled office, or for a folded side of an open aisle."""
 s.box('Door stop',x,y,z,w+.106,.119,h+.05,trim,'Metal',solid=True)
 s.box('Book-matched door',x,y,z+.017,w,.16,h,coat,'Wood',solid=True)
 for d in (-1,1):
  s.box('Kickplate',x,y+d*.087,z+.045,w-.048,.025,.183,'88847e','Metal')
  s.box('Panic rail',x,y+d*.108,z+.95,w-.043,.062,.076,trim,'Metal')
  if glass:
   s.box('Vision frame',x,y+d*.089,z+1.18,.223,.033,.84,trim,'Metal')
   s.box('Vision panel',x,y+d*.108,z+1.229,.174,.018,.735,darkglass,'Glass')
def open_pair(s,x,y,z,h=2.3,coat='c59b72',width=2.36,lit=True):
 """A framed opening with both leaves parked along the door returns."""
 t=s.child(x,y,z=z)
 for side in (-1,1):
  t.box('Strike jamb',side*width/2,0,0,.082,.236,h,'493e37','Metal',solid=True)
  b=t.child(side*(width/2-.075),.545,1j)
  leaf(b,0,0,0,1.015,h-.05,coat,True)
 t.box('Door head',0,0,h,width+.095,.229,.084,'4b443e','Metal',solid=True)
 if lit:exit_light(t,0,.122,h+.14,True)
def planter(s,x,y,z=0,r=.415,tall=1.64,decor='594741'):
 s.cylinder('Planter foot',x,y,z,1.69*r,.084,ink,solid=True)
 s.cylinder('Plant pot',x,y,z+.076,1.91*r,.56,decor,'Concrete',solid=True)
 s.cylinder('Pot rim',x,y,z+.568,2*r,.084,'75665c')
 s.cylinder('Bark',x,y,z+.62,1.88*r,.046,'3e352c','Ground')
 for i in range(4):
  d=polar(1.16+2*pi*i/4)
  p=complex(x,y)+d*r*.28
  q=complex(x,y)+d*r*(.41+i*.14)
  a=z+.557+tall*(.93-.119*i)
  s.rod('Indoor cane',(*xy(p),z+.525),(*xy(q),a),.046,'725032','Wood')
  for j in range(4):
   v=polar(2.142*i+pi*j/2)
   c=q+v*r*.43
   s.ball('Foliage',*xy(c),a-.091*j,r*1.67,r*.75,.53,('4a623b','526640','364e36','5c754a')[j],'Grass',axis=v)
def lamp_grid(s,area,ceiling,pitch=6.3):
 """Flush ambient fill only where there is an actual ceiling."""
 x,y,X,Y=area.bounds
 for i in range(1+int((X-x)/pitch)):
  for j in range(1+int((Y-y)/pitch)):
   a,b=x+2.72+pitch*i,y+2.46+pitch*j
   if coords(area,a,b):disk(s,a,b,ceiling,.141,True)

def broadleaf(s,x,y,z,r=.31,height=1.63,tone='9e876e',seed=7,solid=False):
 """Branched indoor planting, with individual inclined leaf blades."""
 import random
 rng=random.Random(seed)
 t=s.child(x,y,z=z)
 base=r*1.38
 t.cylinder('Pot foot',0,0,0,r*1.56,base*.18,'393b35',solid=solid)
 t.cylinder('Stoneware',0,0,base*.13,r*1.91,base*.81,tone,'Concrete',solid=solid)
 t.cylinder('Rolled lip',0,0,base*.91,2*r,base*.112,tone)
 t.cylinder('Potting soil',0,0,base,.895*2*r,.029,'44382a','Ground')
 for i in range(3):
  turn=rng.uniform(0,1)+i*2*pi/3
  v=polar(turn)
  h=(height-base)*(1-.171*i)
  a=v*r*.178
  b=v*r*(.45+i*.199)
  t.rod('Cane',(*xy(a),base),(*xy(b),base+h),max(.017,.075*r),'65513c','Wood')
  for j in range(7):
   u=polar(turn+j*2.4)
   f=.975-j*.093
   q=a+(b-a)*f
   p=q+u*r*(.751+.058*j)
   elev=base+h*f
   lift=r*(.53-j*.115)
   tone=('527341','48663d','395737','77924e','355536')[(2*j+i)%5]
   obj=t.rod('Leaf',(*xy(q),elev),(*xy(p),elev+lift),max(.03,r*.139),tone,'Grass',False,r*.452)
   obj['Children']=[dict(ClassName='SpecialMesh',Name='Leaf blade',Properties=dict(MeshType='Sphere'))]
