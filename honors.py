"""BHC. Coordinates are east/north metres. Hardscape within the mapped garden is estimated."""
import math,random,cmath
from shapely.geometry import Point,LineString
from residence import joinery,oak,ivory,bronze,white,graphite
from details import pair,palm,kit
WEST=-229.754642+31.333678j
def garden(put,parts,fill,site,pond):
 rng=random.Random(95)
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,0j,1,0)
 def rock(x,y,z,r,c):
  F('Stone',x,y,z,r,r,r,c,'Slate',Shape='Ball')
 def beam(a,h,b,k,w,d,c,mat='Wood'):
  u=(b-a)/abs(b-a);L=math.hypot(abs(b-a),k-h);v=abs(b-a)/L;s=(k-h)/L
  put('Stem',(a+b)/2,(k+h)/2,(L,w,d),c,mat,rot=[u.real*v,-u.real*s,u.imag,s,v,0,-u.imag*v,u.imag*s,u.real],CanCollide=False)
 def edge(a,b,z,w,h,c,mat):
  put('Garden edge',(a+b)/2,z+h/2,(abs(a-b)+.035,h,w),c,mat,(b-a)/abs(b-a),CanCollide=False)
 def bed(q,r):
  for j in range(10):
   u=cmath.exp(2.4j*j);a=q+u*r*.23
   beam(a,.17,q+u*r,.32+rng.random()*r,.08,.185,rng.choice(['789447','919f46','446735','70843c']),'Grass')
 def bamboo(q):
  for j in range(7):
   t=cmath.exp(2.4j*j);a=q+.32*t;b=a+t*rng.uniform(.32,1.25);h=rng.uniform(3.4,6.6)
   beam(a,0,b,h,.078,.083,rng.choice(['bfa34f','a99142','a9a158']))
   for i in range(4):
    c=b-(b-a)*.064*i
    beam(c,h*(1-.064*i),c+cmath.exp(2.2j*i+j*1j)*.9,h*(1-.064*i)+.32,.11,.38,'698536','Grass')
  F('Bamboo crown',q.real,q.imag,4.15,2.64,2.67,2.64,'577634','Grass',Shape='Ball',Transparency=.18)
 def bench(x,y,s):
  for j in range(5):F('Slat',x,y+j*.12*s,.47,2.37,.105,.069,'42453d','Metal')
  for j in range(3):F('Back rail',x,y-.05*s,.66+.135*j,2.37,.075,.117,'393e39','Metal')
  for i in [-1,1]:
   F('Support',x+i*.94,y+.22*s,.1,.083,.46,.41,graphite,'Metal')
   F('Upright',x+i*.94,y-.05*s,.36,.068,.078,.69,graphite,'Metal')
   F('Arm',x+i*.94,y+.2*s,.70,.068,.57,.082,graphite,'Metal')
 # A winding garden path, with a continuous level walkway on the building side.
 curve=[(-212,26),(-208,24.6),(-205,22),(-201,20),(-196,19.6),(-191,21.8),(-187,23),(-183,22.5),(-178,20),(-175,20.5),(-173,22.3),(-169,23.6),(-164,25.8)]
 path=LineString(curve)
 paving=path.buffer(2.16,quad_segs=5).intersection(site).difference(pond.buffer(.58))
 fill(paving,.098,.068,'cbbca6','Pavement',.12)
 fill(site.difference(paving.union(pond.buffer(.04))),.056,.056,'53673b','Grass',.17)
 for x in [-204,-199,-194,-189,-184,-179,-174,-169,-164]:
  q=complex(x,14.52)
  edge(q-2.42,q+min(2.51,-162.95-x),0,.32,1.67,'8c5941','Brick')
  edge(q-2.42,q+min(2.51,-162.95-x),1.66,.44,.105,'cebb97','Concrete')
  F('Brick pier',x,14.52,0,.49,.49,1.89,'794732','Brick')
  F('Cap',x,14.52,1.88,.61,.61,.14,'dbceaf','Concrete')
 for x in [-205,-198,-192,-188,-182,-175,-165]:bamboo(complex(x,15.45))
 for x,y in [(-204,25.5),(-197,24.36),(-185,18),(-174,25.4)]:palm(put,complex(x,y),5.8)
 for x,y,s in [(-203,23.48,-1),(-196,21.47,-1),(-187,21.13,1),(-179,22.53,-1),(-169,25.42,-1)]:bench(x,y,s)
 for i in range(130):
  q=complex(rng.uniform(-207,-164),rng.uniform(15.5,25.74))
  a=Point(*pair(q))
  if path.distance(a)<2.55 or pond.distance(a)<.43:continue
  bed(q,rng.uniform(.32,.86))
  if i%3==0:
   for j in range(4):
    v=q+.21*cmath.exp(j*2.4j)
    F('Bloom',v.real,v.imag,.55,.18,.18,.18,['c96750','f5af63','e2c883'][i%5%3],'SmoothPlastic',Shape='Ball')
 # Broad pebble inlay crosses the walk, narrow dry creek through planting.
 creek=LineString([(-191,15),(-191.8,17),(-190.7,19),(-189.1,20.8),(-188.6,22.4),(-189.2,24),(-191,25.5),(-191.4,26.9)])
 fill(creek.buffer(.52),.115,.045,'77695c','Pebble',.09)
 for i in range(68):
  t=i*.195
  q=complex(*creek.interpolate(t).coords[0]);n=complex(*creek.interpolate(t+.02).coords[0])-q
  if not abs(n):continue
  for j in range(-2,3):
   v=q+n*1j/abs(n)*(j*.193+rng.uniform(-.027,.027))
   rock(v.real,v.imag,-.039,rng.uniform(.18,.212),rng.choice(['968577','bfad91','827b74','c5bbac']))
 rim=pond.boundary
 for i in range(54):
  x,y=rim.interpolate(i/54,normalized=True).coords[0]
  rock(x,y,-.11,rng.uniform(.32,.63),rng.choice(['887765','776e5e','afa798']))
  if i%5==0:bed(complex(x,y),.67)
 for j in range(11):
  x=-168.75+rng.uniform(-1.26,1.55);y=18.65+rng.uniform(-.81,.76)
  v=cmath.exp(j*1.8j);c=['f7a236','ed6327',white][j%3]
  beam(complex(x,y),.068,complex(x,y)+v*.41,.068,.049,.11,c,'SmoothPlastic')
  for k in [-1,1]:beam(complex(x,y),.07,complex(x,y)-v*(.14+k*.074j),.07,.032,.055,white,'SmoothPlastic')
 for j in range(3):
  for i in range(4):rock(-169.83+.46*i,16.38+j*.17,.31*j,.65,'726657')
  F('Cascade',-169.1,16.97-.13*j,.08+.27*j,.74,.18,.33,'9abec2','Glass',Transparency=.23)
 for x in [-210,-202,-193,-181,-172,-165]:
  F('Path light',x,26,.05,.16,.16,.84,bronze,'Metal')
  F('Diffuser',x,26,.89,.17,.17,.19,'ffe9bb','Neon')
 sign('MEDITATION GARDEN',-210.73,23.31,.85,3.52,True)
 for x in [-212,-209.5]:F('Sign post',x,23.31,.04,.119,.119,.92,bronze,'Metal')

def lobby(put,parts):
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,-224+31.3j,1,0)
 for s in [-1,1]:
  F('Inlay',0,1.12*s,.151,11.1,.088,.027,'9c6746','Marble')
  plant(-4.65,1.89*s,.16,.32)
 p('Reception',1,4.16,.15,4.72,.81,1.02,oak,'Wood')
 p('Desk cap',1,4.16,1.17,4.88,.92,.094,'e8d6b4','Marble')
 for i in range(16):F('Desk slat',-1.17+.29*i,3.72,.21,.142,.062,.89,'865a39','Wood')
 p('Feature wall',1,6.5,.15,6,.22,3.6,'704233','Brick')
 sign('BURNETT HONORS COLLEGE',1,6.31,2.06,5.5)
 for i in [-1,1]:
  F('Monitor',1+i,4.16,1.27,.67,.13,.39,graphite)
  plant(1+i*2,4.16,1.28,.14)
 sofa(0,-3.4,3,'415760')
 art(1,6.72,1.21,2.2,1,['96745b','986846','c8af72','52695e'])
 for x in [-2,3,7]:
  for y in [-3,2]:light(x,y,3.38)
 sign('GARDEN   →',7.45,-1.92,2.51,2.8,True)

def court(put,parts,fill,g):
 # Retain the tapered west extension as an exterior terrace rather than an enclosed floor.
 import shapely as s
 terrace=g.intersection(s.box(-260,24,-234.12,30.1))
 fill(terrace,.126,.115,'c2b4a1','Pavement',.08)
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,WEST,-1j,0)
 F('West court',1.71,-6.81,.055,5.9,13.5,.068,'d3c4ae','Concrete')
 for j in range(1,9):F('Construction joint',1.71,-j*1.6,.124,5.8,.025,.018,'998b78')
 for off in [1.48,4.54]:
  F('Brick soldier course',off,-6.43,.125,.244,12.54,.018,'a16d50','Brick')
 for j in range(15):
  theta=(j-7)*.125
  x=1.33+3.38*math.sin(theta)
  d=3.77*math.cos(theta)+3.22
  F('Curved porch',x,-d/2,3.69,.47,d,.53,'946048','Brick')
  F('Bronze coping',x,-d/2,4.22,.49,d+.17,.151,'504841','Metal')
  F('Stone cornice',x,-d/2,3.59,.48,d+.11,.11,'d7bf99','Concrete')
 for x in [-1.02,3.63]:
  F('Porch pier',x,-5.25,0,.45,.47,3.7,'85513e','Brick')
  F('Brick base',x,-5.25,0,.64,.64,.86,'754531','Brick')
  F('Pier cap',x,-5.25,.86,.76,.76,.132,'cebc9d','Concrete')
 for j in range(6):
  x=1.69+.49*j
  F('Sidelight',x,-.2,.18,.465,.107,2.78,'273640','Glass')
  F('Frame',x-.23,-.26,.16,.055,.068,2.88,'514337','Metal')
 for y in [-.56,-1.85]:light(.33,y,3.49)
 sign('BURNETT HONORS COLLEGE',1.57,-7.13,3.56,4.9)
 sign('MAIN ENTRANCE',.04,-1.98,3.03,2.24)
 F('Honors roundel',4.12,-4.49,2.94,1.37,.105,1.37,'b88e48','Metal')
 sign('BHC',4.12,-4.57,3.34,1.23)
 F('Terrace wall',5.44,-12.11,0,.36,14.21,.72,'83513c','Brick')
 F('Terrace cap',5.44,-12.11,.72,.47,14.32,.09,'c4b492','Concrete')
 for d in [6,10.5,15,18.6]:
  plant(5.84,-d,.08,.52)
 shell=g.difference(s.box(-260,24,-234.0,30.1))
 assert shell.intersection(s.box(-254,25,-235,30)).is_empty
 return shell

def planting(put,parts):
 rng=random.Random(8095)
 _,F,*_=joinery(put,parts,0j,1,0)
 for x,y,r in [(-204,17.3,1.9),(-199,16.7,1.4),(-196,24.6,1.17),(-186,17.5,2.03),(-181,16.5,1.6),(-176,16.8,1.12),(-173.7,24.8,1.15),(-165,23,1.1)]:
  for i in range(17):
   v=cmath.exp(i*2.4j)*r*math.sqrt(i/17)
   w=rng.uniform(.48,.93)
   F('Broadleaf',x+v.real,y+v.imag,.08,w,w,w,['455939','687b34','4d6834','809147'][i%4],'Grass',Shape='Ball')
   if i%3==0:
    for j in range(3):
     F('Blossom',x+v.real+.17*math.sin(j*2),y+v.imag+.17*math.cos(j*2),w*.89,.168,.168,.168,['e09272','cc6a64','e6b35e'][j],'SmoothPlastic',Shape='Ball')
 for x,y in [(-202,16),(-187,16),(-172.8,16.4)]:
  F('Bark',x,y,0,.35,.35,4.8,'705442','Wood')
  for j in range(12):
   u=cmath.exp(j*2.4j)
   h=4.16+.18*j
   F('Shade canopy',x+2*u.real,y+2*u.imag,h,3.25,3.25,3.25,['3e6032','547439','718d47'][j%3],'Grass',Shape='Ball')
