"""BHC. Coordinates are east/north metres. Hardscape within the mapped garden is estimated."""
import math,random,cmath
from shapely.geometry import Point,LineString
from residence import joinery,oak,ivory,bronze,white,graphite
from details import pair,kit
from commons_geometry import Site,xy,polar
from tower_court import shrub
from plaza_landscape import tuft
import florida
WEST=-229.754642+31.333678j
def garden(put,parts,fill,site,pond):
 rng=random.Random(95)
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,0j,1,0)
 def rock(x,y,z,r,c):
  flat=r<.25
  scene.ball('Stone',x,y,.107 if flat else z+r*.39,r*1.14,r*rng.uniform(.72,.95),
             .044 if flat else r*.64,c,'Slate',axis=polar(rng.random()*math.pi))
 def edge(a,b,z,w,h,c,mat):
  put('Garden edge',(a+b)/2,z+h/2,(abs(a-b)+.035,h,w),c,mat,(b-a)/abs(b-a),CanCollide=False)
 # bhc05: segmented yellow culms and open sprays above a dense lower border.
 scene=Site(put,parts,0j)
 def bed(q,r):
  tuft(scene,*xy(q),.056,rng,r*1.27)
 def blade(a,b,d,w,c):
  leaf=scene.rod('Leaf',a,b,d,c,'SmoothPlastic',False,w)
  leaf['Children']=[dict(ClassName='SpecialMesh',Name='Form',Properties=dict(MeshType='Sphere'))]
 def bamboo(q):
  for j in range(8):
   u=polar(j*2.4+rng.uniform(-.29,.29))
   a=q+u*rng.uniform(.13,.52)
   lean=u*rng.uniform(.45,1.48)+.35j
   h=rng.uniform(3.8,6.9)
   d=rng.uniform(.054,.098)
   def stem(t):return (*xy(a+lean*t),t*h)
   scene.rod('Golden bamboo',stem(0),stem(1),d,rng.choice(['dbad4a','b89538','c38b34','a59a45']),'Wood')
   for k in range(1,int(h/.46)):
    f=k*.46/h
    scene.rod('Node',stem(f),stem(f+.004),1.19*d,'947434','Wood')
   for k in range(4):
    t=1-.129*k
    v=polar(2.4*k+1.63*j)*rng.uniform(.62,1.02)
    root=a+lean*t
    scene.rod('Spray',stem(t),(*xy(root+v),t*h+.31),.024,'808439','Wood')
    for m in range(6):
     f=.26+.144*m
     b=root+f*v
     tip=b+v*polar((1 if m%2 else -1)*(.92-.09*m))*rng.uniform(.32,.61)
     z=t*h+.31*f
     blade((*xy(b),z),(*xy(tip),z+rng.uniform(-.26,.11)),.029,.109,
               rng.choice(['98ab42','769137','b1b752','799a49']))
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
 fill(paving,.098,.068,'c8baa8','Concrete',.12)
 for i in range(1,int(path.length/2.6)):
  t=i*2.6
  q=complex(*path.interpolate(t).coords[0])
  n=complex(*path.interpolate(t+.2).coords[0])-complex(*path.interpolate(t-.2).coords[0])
  n=2.14j*n/abs(n)
  joint=LineString([xy(q-n),xy(q+n)]).intersection(paving)
  if joint.geom_type=='LineString' and joint.length>.1:
   edge(complex(*joint.coords[0]),complex(*joint.coords[-1]),.082,.022,.019,'857968','Concrete')
 fill(site.difference(paving.union(pond.buffer(.04))),.056,.056,'53673b','Grass',.17)
 for x in [-204,-199,-194,-189,-184,-179,-174,-169,-164]:
  q=complex(x,14.52)
  edge(q-2.42,q+min(2.51,-162.95-x),0,.32,1.67,'8c5941','Brick')
  edge(q-2.42,q+min(2.51,-162.95-x),1.66,.44,.105,'cebb97','Concrete')
  F('Brick pier',x,14.52,0,.49,.49,1.89,'794732','Brick')
  F('Cap',x,14.52,1.88,.61,.61,.14,'dbceaf','Concrete')
 for x in [-205,-198,-192,-188,-182,-175,-165]:bamboo(complex(x,15.45))
 for i,(x,y) in enumerate([(-204,25.5),(-197,24.36),(-185,18),(-174,25.4)]):
  florida.tree(scene.child(x,y,polar(i*1.73)),6.4+.44*i,4.7,'Fan'+str(i%2+1),950+i)
 for x,y,s in [(-203,23.48,-1),(-196,21.47,-1),(-187,21.13,1),(-179,22.53,-1),(-169,25.42,-1)]:bench(x,y,s)
 for i in range(225):
  q=complex(rng.uniform(-207,-164),rng.uniform(15.5,25.74))
  a=Point(*pair(q))
  if path.distance(a)<2.46 or pond.distance(a)<.39 or not site.contains(a):continue
  bed(q,rng.uniform(.36,.89))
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
 # Densify the lower banks while keeping the crossing and path clear.
 bank=random.Random(158)
 for i in range(72):
  q=complex(*creek.interpolate(bank.random(),normalized=True).coords[0])+bank.choice([-1,1])*bank.uniform(.68,1.74)
  a=Point(*xy(q))
  if not site.contains(a) or path.distance(a)<2.42 or creek.distance(a)<.63:continue
  if i%3==0:shrub(scene,*xy(q),bank,bank.uniform(.53,1.13))
  else:tuft(scene,*xy(q),.057,bank,bank.uniform(.46,.93))
 for x,y in [(-193,17.3),(-189.2,19.43),(-191.4,24.67),(-184.9,19.35),(-170.8,19.6),(-166.1,18.9)]:
  for j in range(5):
   q=complex(x,y)+polar(j*2.4)*(.16*j)
   if path.distance(Point(*xy(q)))<2.32:continue
   for k in range(11):
    u=polar(k*2.4)
    blade((*xy(q+u*.035),.117),(*xy(q+u*bank.uniform(.22,.43)),bank.uniform(.21,.44)),
          .043,.14,bank.choice(['bd5037','ca6944','a44837','e48550','893b31']))
 for j in range(11):
  x=-168.75+rng.uniform(-1.26,1.55);y=18.65+rng.uniform(-.81,.76)
  v=cmath.exp(j*1.8j);c=['f7a236','ed6327',white][j%3]
  fish=scene.child(x,y,v)
  other=white if j%3!=2 else 'd75d27'
  def koi(a,b,z,l,d,h,color,theta=0):
   fish.ball('Koi',a,b,z,l,d,h,color,'SmoothPlastic',axis=polar(theta),CastShadow=False)
  koi(.11,0,.059,.389,.119,.085,c)
  koi(-.068,0,.055,.222,.061,.059,c)
  koi(.197,.004,.087,.09,.084,.028,other)
  koi(.072,-.012,.091,.073,.061,.025,other)
  for side in (-1,1):
   koi(-.183,side*.025,.056,.123,.043,.022,other,-side*.48)
   koi(.127,side*.068,.059,.089,.044,.016,c,-side*.72)
   koi(.239,side*.034,.077,.019,.016,.017,'342d23')
 for j in range(3):
  for i in range(4):rock(-169.83+.46*i,16.38+j*.17,.31*j,.65,'726657')
  F('Cascade',-169.1,16.97-.13*j,.08+.27*j,.74,.18,.33,'9abec2','Glass',Transparency=.23)
 for x in [-210,-202,-193,-181,-172,-165]:
  F('Path light',x,26,.05,.16,.16,.84,bronze,'Metal')
  F('Diffuser',x,26,.89,.17,.17,.19,'ffe9bb','Neon')
 sign('MEDITATION GARDEN',-210.73,23.31,.85,3.52,True)
 for x in [-212,-209.5]:F('Sign post',x,23.31,.04,.119,.119,.92,bronze,'Metal')

def glazing(put,parts,q,u,width):
 # Dark divided glazing uses 95.jpg as a palette reference. Garden bay
 # subdivisions are estimates. Keep the original wall and collision plane.
 pane=parts[-1]
 assert pane['Name']=='Glazing'
 pane['Properties'].update(Color=[.142,.211,.234],Reflectance=.089)
 window=Site(put,parts,q,u)
 bays=max(1,round(width/1.12))
 for i in range(bays+1):
  x=width*(i/bays-.5)
  window.box('Bronze jamb',x,0,1.218,.069,.437,1.72,'393735','Metal')
 for z in (1.237,2.418,2.877):
  window.box('Bronze sash',0,0,z,width+.065,.423,.057,'403d39','Metal')
 window.box('Head flashing',0,0,2.934,width+.137,.47,.053,'887b68','Metal')
 for i in range(bays):
  x=width*((i+.5)/bays-.5)
  window.box('Transom glass',x,0,2.476,width/bays-.072,.352,.394,'425860','Glass',Reflectance=.108)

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
 scene=Site(put,parts,0j)
 for x,y,r in [(-204,17.3,1.9),(-199,16.7,1.4),(-196,24.6,1.17),(-186,17.5,2.03),(-181,16.5,1.6),(-176,16.8,1.12),(-173.7,24.8,1.15),(-165,23,1.1)]:
  for i in range(13):
   q=complex(x,y)+polar(i*2.4)*r*math.sqrt(i/13)
   w=rng.uniform(.63,1.05)*(1.48 if i<4 else .79)
   shrub(scene,*xy(q),rng,w)
   if i in (6,9,11):
    # Low drifts of coral and russet leaves around the outer edge.
    for j in range(13):
     u=polar(j*2.4)
     a=q+u*.14
     scene.rod('Copperleaf',(*xy(a),.12),(*xy(a+u*rng.uniform(.17,.35)),rng.uniform(.37,.64)),
               .034,rng.choice(['9f4337','c46943','d3835b','832f29']),'LeafyGrass',False,.098)
 for i,(x,y,h,w,name) in enumerate([(-202,16,8.2,8,'Magnolia1'),(-194,16.1,6.2,5.6,'Myrtle1'),
                                  (-187,16,9.4,8.6,'Magnolia2'),(-179,16,6.8,6.2,'Myrtle2'),
                                  (-172.8,16.4,8.7,7.4,'Magnolia1')]):
  start=len(parts)
  florida.tree(scene.child(x,y,polar(i*2.1)),h,w,name,813+i)
  for obj in parts[start:]:
   if obj['Properties'].get('CanCollide'):
    obj['Properties'].update(CanCollide=False,CanTouch=False,CanQuery=False)
