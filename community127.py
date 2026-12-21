"""Community Farm and Garden. Bed groups follow Esri imagery and UCF garden photos."""
import math,random
from details import kit
import shapely as s
key='a2852180372'
o=320.91-298.97j
u=complex(.79,.613);u/=abs(u)
def pos(x,y):return o+u*complex(x,y)
def room_for_crops(q):
 v=(q-o)/u
 return -6.4<v.real<15.6 and -9.8<v.imag<9.5

def grow(put,parts,areas):
 garden=areas[key][1]
 p,sign,*_=kit(put,parts,o,u)
 rng=random.Random(127)
 def small(*args,**kwargs):
  p(*args,CanCollide=False,**kwargs)
 def leaf(x,y,z,a,length,angle,w,c):
  v=u*complex(math.cos(a),math.sin(a))
  t=math.sin(angle);co=math.cos(angle)
  rot=[v.real*co,v.real*t,v.imag,-t,co,0,-v.imag*co,-v.imag*t,v.real]
  put('Garden leaf',pos(x,y)+v*length*t*.41,z+length*co*.42,(.056,length,w),c,'SmoothPlastic',u,rot=rot,CanCollide=False,CastShadow=False)
  parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
 def bed(x,y,index):
  L=2.86;D=1.26
  for dx in (-L/2,L/2):
   for dy in (-D/2,D/2):
    q=pos(x+dx,y+dy)
    assert garden.covers(s.Point(q.real,q.imag)),(x,y)
  p('Garden soil',x,y,.018,L,D,.356,'594437','Ground')
  for side in (-1,1):
   for dx,dy,w,d in ((0,side*D/2,L+.12,.073),(side*L/2,0,.073,D)):
    p('Planter wall',x+dx,y+dy,.012,w,d,.412,'86918c','Metal')
    for j in range(4):small('Corrugation',x+dx,y+dy,.089+j*.098,w+.035,d+.035,.028,'a8b1a8','Metal')
   small('Bed tag',x+.87,y+side*.695,.177,.193,.038,.224,'bd9036','Metal')
  for dx in (-1.27,1.27):
   small('Irrigation line',x+dx,y,.375,.021,1.143,.025,'303839')
  for j in range(10):
   a=x-1.063+.531*(j%5)+rng.uniform(-.04,.04)
   b=y+(-.26 if j<5 else .26)+rng.uniform(-.06,.06)
   height=rng.uniform(.317,.642) if index%3 else rng.uniform(.62,1.03)
   palette=[('4c6526','66853b','879e37'),('375332','456840','678d54'),('496c2e','859840','9bab50')][index%3]
   for k in range(5):
    leaf(a,b,.376,k*1.256+j,height*rng.uniform(.76,1.05),.33+.219*k,.16 if index%3==0 else .233,rng.choice(palette))
   if index%3==0:
    small('Plant stake',a,b,.38,.029, .029,height+.09,'897654','Wood')
    for k in range(2):small('Fruit',a+.095*k,b-.063,.534+k*.11,.103,.113,.108,'c75c33' if k==0 else 'd8a443',Shape='Ball')
 def arch(x,y):
  # Two arched ribs running across the crop aisle, with longitudinal ties.
  for dx in (-.84,.84):
   for side in (-1,1):
    p('Arch post',x+dx,y+side*1.17,.016,.047,.049,1.66,'486550','Metal')
   for k in range(16):
    a=(k+.5)*math.pi/16
    co=math.cos(a);si=math.sin(a)
    v=u*1j
    rot=[-v.real*si,v.real*co,-v.imag,co,si,0,v.imag*si,-v.imag*co,-v.real]
    put('Arch segment',pos(x+dx,y+1.17*co),1.676+1.17*si,(.241,.046,.049),'46694f','Metal',v,rot=rot,CanCollide=False)
  for j in range(5):
   a=math.pi*j/4
   small('Trellis tie',x,y+1.17*math.cos(a),1.655+1.17*math.sin(a),1.75,.053,.047,'486854','Metal')
 for y,w in ((0,16.48),(-3.47,16.48),(-6.94,12.2)):
  small('Bed mulch',w/2-1.82,y,.007,w,3.456,.061,'917553','Ground')
 for row,n in enumerate((4,4,3)):
  for j in range(n):bed(4.28*j,-3.47*row,j+4*row)
 for x in (2.1,10.61):arch(x,1.96)
 small('Mulch walk',5.58,1.96,.009,18.45,1.644,.044,'997b55','Ground')
 for j in range(7):
  x=-1.59+2.39*j
  small('Growing row',x,5.79,.02,1.91,4.83,.141,'6f5139','Ground')
  for k in range(6):
   for side in (-1,1):
    small('Row crop',x+.426*side,3.79+k*.79,.123,.732,.343,.649,rng.choice(['59723b','798741','4f7130']),'Grass',Shape='Ball')
 # West gate and broad leaves flanking the entry.
 for side in (-1,1):
  p('Garden post',-3.51,1.96+side*1.23,.024,.189,.185,2.19,'756345','Wood')
  small('Gate rail',-3.51,1.96+side*2.54,1.223,.103,2.59,.132,'735838','Wood')
  for j in range(3):
   x=-4.72+j*.94;y=1.96+side*(1.96+.19*j)
   h=rng.uniform(1.51,2.76)
   small('Banana stalk',x,y,.02,.173,.182,h,'718042','Wood')
   for k in range(8):leaf(x,y,h-.29,k*.785+j,1.67+.157*(k%3),.58+.122*k,.54,rng.choice(['47682e','638331','87a644']))
 # UCF propagation bench photo. Position estimated along the eastern end of the walk.
 x,y=15.43,1.96
 for a in (-1,1):
  for b in (-1,1):
   p('Trestle leg',x+.37*a,y+1.33*b,.02,.105,.12,.844,'dedbd0','Wood')
  small('End brace',x,y+1.33*a,.28,.82,.078,.085,'bfbcb0','Wood')
  small('Long rim',x+.492*a,y,.818,.045,3.12,.086,'999991','Metal')
  small('End rim',x,y+1.54*a,.818,.97,.04,.086,'999991','Metal')
 for j in range(9):
  small('Wire rack',x+(j-4)*.11,y,.877,.017,3.06,.019,'535755','Metal')
 for j in range(29):
  small('Wire rack',x,y+(j-14)*.106,.892,.97,.017,.017,'666765','Metal')
 for a in (-1,1):
  cy=y+a*.998
  small('Nursery flat',x,cy,.906,.72,.91,.06,'252826','SmoothPlastic')
  for j in range(3):
   for k in range(4):
    if (j+k*a)%7==3:continue
    px=x+.222*(j-1);py=cy+.211*(k-1.5)
    for name,z,w,h,c in [('Pot',.956,.168,.146,'282e2a'),('Lip',1.088,.193,.035,'393c38'),('Compost',1.122,.153,.016,'473223')]:
     small(name,px,py,z,w,w,h,c,'Ground' if name=='Compost' else 'SmoothPlastic')
    height=rng.uniform(.07,.24)
    small('Seedling',px,py,1.13,.017,.017,height,'607237')
    for t in range(3):
     leaf(px,py,1.11+height-.035*t,j+k*1.4+t*2.2,.134,.85+.22*t,.084,rng.choice(['91b949','547633','779a36'] if a>0 else ['584337','56354a','677337']))
