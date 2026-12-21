"""Veterans Commemorative Site, south end of Memory Mall.
Pole height per UCF. Other dimensions from the OSM walk ring, aerial scale and
May 2025 panorama. The five round reliefs are simplified, without official seals.
"""
from math import pi,sin,cos,sqrt
from commons_geometry import polar,xy
import florida
brick='864c3e'
limestone='c0b7a4'
bronze='5b4331'
def bollard(s,x,y):
 s.cylinder('Brushed bollard',x,y,.116,.162,.838,'a2a29e',solid=True)
 for z,w in ((.173,.178),(.762,.176),(.887,.176),(.932,.186)):
  s.cylinder('Machined rim',x,y,z,w,.036,'777a77')
 s.cylinder('Recess',x,y,.806,.166,.052,'4b4a45')
 s.ball('Cap',x,y,.975,.185,.185,.047,'aeb0aa','Metal')
def hedge_wall(s,a,b):
 center=(a+b)*.5
 length=abs(b-a)
 t=s.child(*xy(center),axis=b-a)
 t.box('Brick border',0,0,.026,length,.404,.451,brick,'Brick',solid=True)
 for i in range(3):
  t.box('Mortar',0,0,.222+i*.085,length,.414,.016,'beab90')
 n=max(1,round(length/.896))
 for i in range(n):t.box('Seat cap',length*((i+.5)/n-.5),0,.467,length/n-.018,.503,.117,limestone,solid=True)
def stone(s,x,y):
 # The slope is assembled on a radial axis running from the pole to the front.
 t=s.child(x,y)
 t.box('Split limestone',0,0,.576,1.401,.432,.946,'baa98e','Limestone',solid=True)
 t.box('Dressed edge',0,-.15,1.256,1.41,.269,.282,'b9aa94','Limestone')
 t.rod('Memorial tablet',(-.0,-.326,.628),(.0,-.182,1.473),.164,'b9a98a','Limestone',False,width=1.369)
 t.rod('Bronze plaque',(0,-.39,.703),(0,-.277,1.39),.078,'493b31','Metal',False,width=1.014)
 t.label('Dedication','IN HONOR OF OUR VETERANS',0,-.371,1.229,.891,.092,'cfb38a',face='Back')
 for row in range(8):
  length=[.746,.622,.826,.745,.535,.741,.624,.475][row]
  t.box('Relief line',0,-.419+.008*row,.785+.049*row,length,.018,.015,'91734f','Metal')
def outer(s):
 # The southern seat wall opens both onto the east-west walk and the passage
 # through the palms. The plaques are at the ends nearest the incoming path.
 for side in (-1,1):
  angles=[-1.281+j*.998/15 for j in range(16)]
  def pt(a):return complex(side*cos(a),sin(a))*10.997
  for a,b in zip(angles,angles[1:]):hedge_wall(s,pt(a),pt(b))
  p=pt(-1.212)
  stone(s,p.real,p.imag)
  for a,b in [(pt(angles[0]),complex(2.75*side,-10.823)),
     (complex(2.75*side,-10.823),complex(2.75*side,-11.017)),
     (complex(2.75*side,-11.017),complex(20.488*side,-12.831)),
     (pt(angles[-1]),complex(22.61*side,-4.069)),
     (complex(22.61*side,-4.069),complex(20.488*side,-12.831))]:
   hedge_wall(s,a,b)
  for x,y in ((2.62,-11.089),(20.857,-12.872),(22.686,-3.796)):
   bollard(s,x*side,y)
  for j in range(4):
   x=side*(6.382+j*4.01)
   florida.plant(s,x,-9.832-.245*j,9.716+sin(j+.9*side)*.706,6.681,'Date',721+j+6*side)
  for j in range(3):
   florida.plant(s,side*(12.085+j*3.687),-5.591-j*.453,10.415+.822*cos(j+side*2),6.552,'Date',234+j+7*side)
  for x,y in [(8.748,-6.973),(16.418,-7.946)]:
   s.cylinder('Palm light',x*side,y,.067,.279,.111,'5c5853')
   s.cylinder('Lens',x*side,y,.168,.222,.033,'dfd4b7','SmoothPlastic')
  for dx in (10.775,17.865):
   # Long precast slab benches sit either side of the flag court.
   t=s.child(dx*side,-1.825-.118*(dx-10.775),complex(.995,-side*.101))
   t.box('Memorial bench',0,0,.488,2.518,.616,.158,'c9c1b5',solid=True)
   for i in (-1,1):
    t.box('Bench support',i*.911,0,.083,.291,.478,.444,'918777',solid=True)
    t.box('Bench foundation',i*.911,0,.09,.409,.531,.115,'a09586')
    t.box('Memorial seat',i*.504,0,.639,1.002,.491,.036,'c9c1b5',solid=True,Transparency=1,CastShadow=False,cls='Seat')
def relief(s,index):
 # Local y points toward the outside of the fan.
 t=s.child(0,0,polar(pi+index*.286))
 # Taper each horizontal spoke toward a common central collar.
 for j in range(8):
  d=.446+j*.401
  w=min(1.167,.249*d+.123)
  t.box('Marble spoke',0,d,.159,w,.406,1.218-.01*j,'d6d4c9','Marble',solid=True)
 t.box('Relief block',0,3.741,.153,1.088,.536,.923,'cbc8be','Marble',solid=True)
 t.rod('Raked marble face',(0,3.541,1.283),(0,4.244,.426),.285,'d8d8d4','Marble',False,width=1.123,solid=True)
 center=(0,3.964,1.054)
 def lift(distance):
  return 0,center[1]+.773*distance,center[2]+.634*distance
 for j,(radius,col) in enumerate(((.435,'99968b'),(.403,'eeece2'),(.366,'b8b3a8'),(.343,'d3d3c9'),(.271,'ccc9bd'))):
  t.rod('Carved medallion',lift(-.067+j*.024),lift(.041+j*.024),radius*2,col,'Marble')
 # A star and a relief border stand in for the highly detailed individual emblems.
 def symbol(a,r,h):
  p=polar(a)*r
  _,y,z=lift(h)
  return p.real,y-p.imag*.634,z+p.imag*.773
 for j in range(5):
  a=j*2*pi/5+pi/2
  t.rod('Relief star',symbol(a,.221,.15),symbol(a+4*pi/5,.221,.15),.033,'e5e2d9','Marble')
 for j in range(12):
  t.ball('Incised dot',*symbol(j*pi/6,.301,.124),.034,.031,.032,'aaa497','Marble')
def native_flag(s,height):
 # Four by roughly seven metres, represented as folded cloth even on clients
 # unable to render the optional moving surface. Width and drape are estimates.
 t=s.child(-.111,.034,complex(-.946,.325),height-.236)
 t.box('Flag halyard',0,0,-.022,.061,.057,.044,'f2eddf','Metal',Transparency=1,CastShadow=False)
 for z in (-.021,-3.584):
  t.box('Hoist clip',0,0,z,.112,.058,.056,'a08b61','Metal')
 width=6.84
 unit=3.6/13
 n=15
 def point(x,z):
  u=x/width
  return x,.453*u*sin(1.194*x+.338*z)+.061*u*sin(x*2.29),z-.833*u**1.89+.075*u*sin(x*1.194)
 for j in range(n):
  a=width*j/n;b=width*(j+1)/n
  for i in range(13):
   blue=j<6 and i<7
   color='253e65' if blue else ('b43541' if i%2==0 else 'ece7de')
   z=-(i+.5)*unit
   t.rod('Folded cloth',point(a,z),point(b,z),unit*1.045,color,'Fabric',False,width=.068,overlap=.044)
 for j in range(9):
  count=6-j%2
  for k in range(count):
   x=(k+.5+(j%2)*.5)*width*.4/6
   z=-(.5+j)*7*unit/9
   p=point(x,z)
   t.ball('White star',*p,.101,.15,.098,'f8f6e8','SmoothPlastic',CastShadow=False)
def make(s,fill):
 # UCF's official 80 foot dimension applies to the pole, from pad to top.
 pole=80*.3048
 surface=.158
 s.cylinder('Memorial pavers',0,0,.061,21.822,.079,'c3b5a9','Pavement',solid=True)
 s.cylinder('Remembrance ring',0,0,.072,15.037,.078,'a95a42','Brick',solid=True)
 s.cylinder('Memorial floor',0,0,.085,12.732,.073,'c6baa3','Concrete',solid=True)
 s.ring('Stone band',0,0,.148,5.976,.139,.017,'aa9276',n=72)
 s.ring('Outer bronze line',0,0,.15,5.882,.051,.018,'755f46','Metal',n=72)
 # Back of the court is a low curved wall with a line of raised half domes.
 a0=.039*pi;a1=.961*pi;count=32
 for i in range(count):
  a=a0+(a1-a0)*i/count
  b=a0+(a1-a0)*(i+1)/count
  h=.895-.401*max(0,1-min(i,count-1-i)/2.5)
  s.ring('Curved wall',0,0,.097,6.242,.374,h,'854437','Brick',n=1,start=a,end=b,solid=True)
  s.ring('Burnished cap',0,0,.097+h,6.242,.381,.041,'a06449','Metal',n=1,start=a,end=b)
  if i%2==0 and 2<i<count-2:
   u=6.251*polar((a+b)*.5)
   s.ball('Silver dome',*xy(u),h+.137,.232,.232,.176,'b4b4ae','Metal')
 s.cylinder('Pole foot',0,0,surface,1.176,.217,bronze,solid=True)
 s.cylinder('Pole socket',0,0,surface+.208,.714,.624,'3b3832',solid=True)
 for j in range(8):
  s.cylinder('Flagstaff',0,0,surface+j*pole/8,.339-.0281*j,pole/8,'353434','Metal',solid=True)
 s.ball('Finial',0,0,pole+surface,.223,.223,.245,'b4a16e','Metal')
 for j in (-2,-1,0,1,2):relief(s,j)
 s.ring('Bronze circle',0,0,.497,4.431,.153,.236,bronze,'Metal',n=22,start=-2.294,end=-.846,solid=True)
 s.ring('Bronze edge',0,0,.727,4.431,.161,.026,'806147','Metal',n=22,start=-2.294,end=-.846)
 for i in range(7):
  q=polar(-2.279+i*.236)*4.431
  s.cylinder('Ring post',*xy(q),surface,.048,.408,bronze)
 for side in [-1,1]:
  for a in (.19,.73,1.157):
   bollard(s,side*cos(a)*11.549,sin(a)*11.549)
 outer(s)
 native_flag(s,pole+surface)
