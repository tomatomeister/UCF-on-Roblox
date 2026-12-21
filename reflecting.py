"""Reflecting Pond in Millican's local frame. Pond dimensions and depth range from UCF.
The stepped section, contours, fountain pattern and the precise offset are interpretive.
"""
from math import pi,cos,sin
from random import Random
from commons_geometry import Site,xy,polar,site_polygon
import millican as mh
import forecourt
import shapely as S

R=182*.3048/2
length=120*.3048
X=-.56
start=24.35
Y=start+length-R
F=42.12
datum=.245
# Water falls on a native Roblox 4-stud terrain boundary in Play.
surface=-4/3.57-datum
steps=8
section=3.33
edge=start-section
N=80
def basin():
 pts=[(X-R,edge),(X+R,edge)]
 for i in range(N+1):
  q=complex(X,Y)+polar(i*pi/N)*R
  pts.append(xy(q))
 return site_polygon(mh.O,mh.U,pts)
def managed(q):
 a=mh.local(q)
 if abs(a.real)>38:return False
 return -.5<a.imag<24.8 or 54<a.imag<102 or (a.imag<82 and abs(a-(X+1j*Y))<42 and a.imag>23)
def crown_exclusion(q):
 a=mh.local(q)
 return (abs(a.real)<38 and -.4<a.imag<102) or (20<a.imag<74 and abs(a-complex(X,Y))<34.8)

def build(put,parts,areas,fill):
 s=Site(put,parts,mh.O,mh.U)
 # Center of the low point is illustrative. Depth at the outer floor is 18 inches.
 # The covered perimeter slab extends under the earth to close every seam.
 z=surface-.4572
 floor=s.child(X,F)
 floor.box('Pool subfloor',0,0,surface-1.2192-.18,57.4,44,.18,'689fa8',solid=True)
 floor.box('Still surface',0,0,surface-.08,56.05,38.69,.08,'75bfc7','SmoothPlastic',Reflectance=.097,CastShadow=False)
 # Shallow shelf around the central sump. The floor steps are submerged.
 void=basin()
 for r,h in [(9.62,0),(8.71,.19),(7.91,.381),(7.26,.5715)]:
  inner=S.Point(*xy(floor.o)).buffer(r,quad_segs=14)
  fill(void.difference(inner),z-h,.203,'76b1ba','SmoothPlastic',.025)
  void=inner
 # Coping follows the same analytic curve as the terrain cut.
 base=surface-1.27
 for x in (X-R,X+R):
  s.box('Pool return',x,(edge+Y)/2,base,.313,Y-edge+.047,.134-base,'b7a38e',solid=True)
  s.box('Stone coping',x,(edge+Y)/2,.088,.391,Y-edge+.066,.087,'d4c1a9',solid=True)
 s.ring('Curved basin wall',X,Y,base,R,.33,.125-base,'b9a690',n=N,end=pi,solid=True)
 s.ring('Pond coping',X,Y,.068,R,.361,.1,'d8c3a8',n=N,end=pi,solid=True)
 s.ring('Limestone lower step',X,Y,surface-.12,R-.178,.444,.317,'ad9f87',n=N,end=pi,solid=True)
 s.ring('Coping shadow',X,Y,surface+.24,R-.17,.049,.103,'726454',n=N,end=pi)
 # The inner ledge drops below the path. Break the higher seat wall at all paths.
 s.ring('Seating ledge',X,Y,surface+.16,R-.171,.632,.503,'bba68e',n=N,end=pi,solid=True)
 s.ring('Sunlit ledge',X,Y,surface+.645,R-.235,.582,.077,'cdb899',n=N,end=pi,solid=True)
 for i in (1,-1):
  x=X+i*(R+1.408)
  s.box('Circumference walk',x,(Y+17.6)/2,-.026,2.804,Y-17.53,.142,'ccbfab','Pavement',solid=True)
  s.box('Pond approach',X+i*17.12,19.018,.002,23.56,4.195,.119,'bfae9c','Pavement',solid=True)
 s.ring('Circumference walk',X,Y,-.034,R+1.39,2.801,.15,'ccbfab','Pavement',n=N,end=pi,solid=True)
 for i in range(1,N):
  angle=pi*i/N;q=polar(angle)
  if not i%2:
   s.box('Control joint',X+(R+1.471)*q.real,Y+(R+1.471)*q.imag,.108,2.49,.022,.017,'9f917c',axis=q)
 for a,b in [(0,.418),(.559,1.489),(1.617,2.578),(2.722,pi)]:
  count=round((b-a)*R/1.38)
  s.ring('Curved seat back',X,Y,-.131,R+2.721,.333,.557,'ae9f87',n=count,start=a,end=b,solid=True)
  s.ring('Curved seat cap',X,Y,.409,R+2.707,.413,.078,'cabea7',n=count,start=a,end=b,solid=True)
 # Broad steps and cantilevered central platform. The two halves descend toward the water.
 depth=section/steps
 for i in range(steps):
  h=.12-(.12-surface-.058)*(i+1)/steps
  for direction in (-1,1):
   x=X+direction*(R+5.755)/2
   w=R-5.715
   y=edge+(i+.5)*depth
   s.box('Pond step',x,y,base,w,depth+.003,h-base,'a28f7a',solid=True)
   s.box('Nosing',x,y+.5*depth-.031,h-.051,w,.096,.056,'d9c7af')
   s.box('Riser shadow',x,y+.5*depth+.006,h-.127,w,.018,.067,'685746')
 s.box('Landing foundation',X,edge-.12,base,2*R,.264,.121-base,'b3a18a',solid=True)
 s.box('Dais support',X,23.181,base,10.61,4.581,surface+.32-base,'6b6758',solid=True)
 s.box('Pond dais',X,23.874,surface+.268,11.492,5.85,.124-surface-.268,'e5e0d4',solid=True)
 s.box('Dais paving',X,23.837,.122,11.396,5.64,.024,'b99880','Pavement')
 s.box('Portico walk',X,10.63,.022,10.95,20.84,.106,'b8a693','Pavement',solid=True)
 s.box('Terrace walk',X,17.855,.016,61.19,6.185,.106,'bcac9a','Pavement',solid=True)
 for i in (-1,1):
  s.box('Paving band',X+5.35*i,10.58,.128,.305,20.82,.023,'88614c','Brick')
  s.box('Clay band',X+17.45*i,20.526,.122,23.81,.348,.026,'9d725a','Brick')
  s.box('Outer terrace',X+28.087*i,8.04,.018,4.337,16.147,.106,'c4b6a4','Pavement',solid=True)
 for j in range(9):
  s.box('Pavement joint',X,2.345+j*2.25,.124,10.338,.027,.016,'867768')
 for j in range(-11,12):
  if abs(j)>2:s.box('Pavement joint',X+j*2.57,17.75,.118,.028,5.11,.016,'8d7b6b')
 mh.landscape(put,parts,areas,fill)
 forecourt.make(s,areas,fill)
 spray(floor)

def spray(s):
 """Horizontal distributor ring, arc jets, aerated core and impact foam."""
 rng=Random(440)
 s.ring('Distributor',0,0,surface+.016,5.18,.128,.094,'9da7a1','Metal',n=60)
 s.ring('Water line',0,0,surface+.007,5.18,.198,.022,'a9d6da','SmoothPlastic',n=60)
 for k in range(12):
  q=polar(k*pi/6+.095)
  axis=s.child(0,0,q)
  axis.cylinder('Riser',5.18,0,surface-.71,.118,.791,'919995')
  axis.cylinder('Nozzle',5.18,0,surface+.084,.159,.145,'a3a79d')
  axis.box('Fountain light',5.552,0,surface+.048,.298,.245,.164,'677175','Metal')
  axis.cylinder('Lens',5.552,0,surface+.207,.195,.022,'c3e0e5','Glass')
  distance=5.427+rng.uniform(-.35,.35);height=1.57+rng.uniform(-.13,.24)
  # z is a ballistic trajectory in local metres. A sparse filament catches the sunlight.
  def point(t):
   return 5.18+t*distance,0,surface+.21*(1-t)+4*height*t*(1-t)
  for j in range(13):
   t=(j+.5)/13
   axis.rod('Arc jet',point(j/13),point((j+1)/13),.062+t*.042,'e0f9fe','SmoothPlastic',Transparency=.29+t*.24,CastShadow=False,overlap=.018)
   if j>5:
    for _ in range(2):
     x,y,z=point(rng.uniform(j,j+1)/13)
     axis.ball('Spray bead',x,rng.uniform(-.12,.12),z+rng.uniform(-.197,.16),.043,.051,.083,'e9ffff','SmoothPlastic',Transparency=.27,CastShadow=False)
  x=5.18+distance
  for j in range(6):
   v=polar(j*2.4)*(.065*j)
   axis.ball('Splash',x+v.real,v.imag,surface+.029,.347,.24,rng.uniform(.16,.42),'dcf6f4','SmoothPlastic',Transparency=.38,CastShadow=False)
  axis.ring('Foam wake',x,0,surface+.025,.572,.077,.044,'d5f2ef','SmoothPlastic',n=10,Transparency=.46,CastShadow=False)
 # Taper instead of a single uniform tube. The additional short jets sit close to the main plume.
 for i in range(7):
  q=0j if not i else polar(i*pi/3)*.655
  h=6.46 if not i else rng.uniform(2.96,4.76)
  w=.29 if not i else .145
  root=s.cylinder('Plume',*xy(q),surface,w,h*.89,'d4f1f5','SmoothPlastic',Transparency=.27,CastShadow=False)
  root['Children']=[dict(ClassName='ParticleEmitter',Name='Water mist',Properties=dict(Texture='rbxasset://textures/particles/smoke_main.dds',Rate=6,SpreadAngle=[24,24],Acceleration=[0,-24,0],Lifetime={'NumberRange':[.34,.71]},Speed={'NumberRange':[3,9]},LightEmission=.14,EmissionDirection='Right'))]
  for j in range(17):
   delta=polar(j*2.4)*rng.uniform(.07,.16)
   z=(j+.5)/17
   s.ball('Aerated column',*xy(q+delta),surface+h*z,w*1.69,w*1.33,h/6.87,'f3ffff','SmoothPlastic',Transparency=.57,CastShadow=False)
  for j in range(18):
   a=polar(j*2.4)*rng.uniform(.16,.6)
   s.ball('Water droplets',*xy(q+a),surface+h*rng.uniform(.68,1.04),.058,.062,rng.uniform(.086,.216),'f7ffff','SmoothPlastic',Transparency=.37,CastShadow=False)
  for j in range(5):
   a=q+polar(j*pi*.4)*.478
   s.ball('Foam',*xy(a),surface+.011,1.059,.67,.374,'e4f8f6','SmoothPlastic',Transparency=.38,CastShadow=False)
