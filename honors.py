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
  # UCF garden panorama: slender, low black metal benches without backs.
  t=scene.child(x,y+s*.232,s)
  for j in (-1,0,1):
   t.box('Garden bench seat',j*.781,0,.473,.774,.537,.052,'303b34','Metal',solid=True,cls='Seat',CanTouch=False)
  for j in range(8):t.box('Slat',0,(j-3.5)*.067,.524,2.362,.049,.023,'424a42','Metal')
  for i in (-1,1):
   t.box('Rounded lip',0,i*.267,.458,2.364,.037,.081,'313d36','Metal')
   t.box('Bench foot',i*.818,0,.106,.311,.393,.044,'343939','Metal')
   t.box('Support',i*.818,0,.143,.134,.138,.311,'303735','Metal')
   t.box('Cross rail',i*.818,0,.433,.091,.491,.047,'252d26','Metal')
 # The north edge follows the mapped footway w334882426 to the
 # garden entrance. The narrow walk meets the winding path at its west end.
 # Poured panels share the garden's concrete finish and remain flush.
 start=complex(-214.713,27.729)
 end=complex(-164.63,27.52)
 axis=(end-start)/abs(end-start)
 run=scene.child(*xy(start),axis)
 length=abs(end-start)
 run.box('Garden approach',length/2,0,.025,length,2.29,.11,'c9bdaa','Concrete',solid=True)
 for i in range(1,20):
  run.box('Garden approach joint',i*length/20,0,.134,.026,2.236,.015,'958e7e')
 for side in (-1,1):
  run.box('Garden walk edging',length/2,1.162*side,.053,length,.123,.093,'b8997e','Concrete')
 # A winding garden path, with a continuous level walkway on the building side.
 curve=[(-212,26),(-208,24.6),(-205,22),(-201,20),(-196,19.6),(-191,21.8),(-187,23),(-183,22.5),(-178,20),(-175,20.5),(-173,22.3),(-169,23.6),(-164,25.8)]
 path=LineString(curve)
 paving=path.buffer(2.16,quad_segs=5).intersection(site).difference(pond.buffer(.58))
 # Fit the opening between the two walks at the entrance rather than
 # leaving the transition as an exposed wedge of turf.
 landing=LineString([(-214.06,27.718),(-211.95,26.23),(-209.33,25.13)])
 paving=paving.union(landing.buffer(1.172,quad_segs=6).intersection(site)).difference(pond.buffer(.58))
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
  if i==0:florida.tree(scene.child(x,y),7.881,5.979,'Date1',950)
  elif i==3:florida.tree(scene.child(x,y),10.24,11.375,'Oak2',953)
  else:florida.tree(scene.child(x,y,polar(i*1.73)),6.4+.44*i,4.7,'Fan'+str(i%2+1),950+i)
 for x,y,s in [(-203,23.48,-1),(-196,21.47,-1),(-187,21.13,1),(-179,22.53,-1),(-169,25.42,-1)]:bench(x,y,s)
 for i in range(225):
  q=complex(rng.uniform(-207,-164),rng.uniform(15.5,25.74))
  a=Point(*pair(q))
  if path.distance(a)<2.46 or pond.distance(a)<.39 or not site.contains(a):continue
  bed(q,rng.uniform(.36,.89))
 # Broad pebble inlay crosses the walk, narrow dry creek through planting.
 creek=LineString([(-191,15),(-191.8,17),(-190.7,19),(-189.1,20.8),(-188.6,22.4),(-189.2,24),(-191,25.5),(-191.4,26.9)])
 # A pale curb follows the stone channel through the concrete walk.
 # Round the control points without changing the accessible path.
 points=[complex(*p) for p in creek.coords]
 smooth=[points[0]]
 for a,b in zip(points,points[1:]):smooth.extend([a*.74+b*.26,a*.26+b*.74])
 creek=LineString([xy(p) for p in smooth+[points[-1]]])
 for side in (-1,1):
  curb=creek.offset_curve(.567*side,quad_segs=3).intersection(paving)
  for rail in getattr(curb,'geoms',[curb]):
   pts=[complex(*p) for p in rail.coords]
   for a,b in zip(pts,pts[1:]):
    if abs(a-b)>.016:edge(a,b,.094,.108,.026,'d0c4ad','Concrete')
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
 # Annotated Guide pp. 4, 6, 14–15. Small patches with low leaves and
 # irregular upright flowers stay off the walking surface. Locations estimated.
 blooms=random.Random(781)
 for i,(x,y) in enumerate([(-207.27,20.85),(-200.53,23.185),(-195.42,16.473),
                            (-191.859,24.688),(-186.524,19.462),(-180.587,24.568),(-175.725,17.336)]):
  for j in range(4):
   q=complex(x,y)+polar(j*2.399+i)*(.26*math.sqrt(j))
   a=Point(*xy(q))
   if not site.contains(a) or path.distance(a)<2.41 or pond.distance(a)<.64:continue
   for k in range(7):
    v=polar(k*2.399+j)*blooms.uniform(.123,.32)
    blade((*xy(q),.085),(*xy(q+v),blooms.uniform(.213,.394)),.038,.098,blooms.choice(['648336','557335','7b963f']))
   purple=i%2==1
   h=blooms.uniform(.654,.872) if purple else blooms.uniform(.37,.517)
   tip=q+polar(1.725*j+i)*.113
   scene.rod('Flower stem',(*xy(q),.088),(*xy(tip),h),.019,'70853b')
   if purple:
    for k in range(9):
     v=polar(2.4*k)*(.105-.008*k)
     z=h+.019*k
     scene.rod('Agapanthus',(*xy(tip),h),(*xy(tip+v),z),.018,'869342')
     scene.ball('Agapanthus florets',*xy(tip+v),z,.064,.061,.064,blooms.choice(['8876c9','7971bf','7565ad']),'SmoothPlastic')
   else:
    for k in range(9):
     u=polar(2*math.pi*k/9)
     blade((*xy(tip),h),(*xy(tip+.098*u),h+.021),.024,.043,'f3bd28' if k%2 else 'f8d449')
    scene.ball('Daisy center',*xy(tip),h+.023,.069,.068,.031,'76432c','SmoothPlastic')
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

def west_side(put,parts,a,b):
 # West court faces the long south wall of the projecting north wing.
 # Leave the measured threshold and the wall ends on their original lines.
 mid=(a+b)/2
 length=abs(b-a)
 if not (mid.real<-229 and 32.41<mid.imag<32.73 and length>12):return False
 s=Site(put,parts,mid,(b-a)/length if b.real>a.real else (a-b)/length)
 start=-length/2
 # Brick display wall and a pair of full-height reading bays.
 def wall(x,z,w,h):
  s.box('West masonry',x,0,z,w,.283,h,'88503b','Brick',solid=True)
 wall(0,3.23,length+.077,1.38)
 wall(0,0,length+.077,.394)
 wall(start+2.53,.394,5.06,2.836)
 s.box('Stone cap',0,0,4.401,length+.153,.459,.308,'cac0a9')
 s.box('Bronze fascia',0,-.193,4.324,length+.14,.177,.102,'554539','Metal')
 for off in [5.335,9.169,length-.248]:
  wall(start+off,.387,.514,2.849)
 for l,r in [(5.57,8.924),(9.411,length-.461)]:
  x=start+(l+r)/2
  s.box('Library light',x,0,.391,r-l,.123,2.851,'415957','Glass',Transparency=.473,Reflectance=.109,solid=True)
  for j in range(4):
   s.box('Steel stile',start+l+(r-l)*j/3,0,.334,.068,.231,2.906,'302c26','Metal')
  for z in (.379,1.125,2.668,3.16):
   s.box('West crossbar',x,0,z,r-l,.243,.073,'353530','Metal')
  s.box('Sill',x,-.061,.324,r-l+.143,.41,.087,'cfc3ab')
  s.box('Window shade',x,.156,2.846,r-l,.053,.311,'d6c7b4','Fabric')
 # Warm wall-mounted identification and bronze roundel on the solid panel.
 x=start+2.513
 s.rod('Cast roundel',(x,-.141,2.52),(x,-.202,2.52),1.261,'725632')
 s.rod('Gold face',(x,-.202,2.52),(x,-.224,2.52),1.191,'b38a48')
 s.rod('Patina',(x,-.224,2.52),(x,-.251,2.52),1.076,'604c35')
 s.label('Initials','UCF',x,-.281,2.522,.916,.48,'efd48b',face='Back')
 s.label('College lettering','BURNETT HONORS COLLEGE',x,-.197,1.509,4.477,.302,'ebd19c',face='Back')
 s.box('Name rule',x,-.177,1.248,4.373,.047,.036,'b99352','Metal')
 return True

def west_canopy(put,parts,fill):
 # Profile informed by the circular porch, battered timber outriggers and
 # capped piers in references/95.jpg. Fit to the mapped vestibule opening.
 s=Site(put,parts,WEST,-1j)
 cx=1.62
 def front(x):
  return -2.86-math.sqrt(4.667**2-(x-cx)**2)
 edge=[complex(cx+i*.219,front(cx+i*.219)) for i in range(-12,19)]
 def patch(points,z,h,c,m):
  from shapely.geometry import Polygon
  start=len(parts)
  fill(Polygon([xy(s.loc(*xy(v))) for v in points]),z,h,c,m,.012)
  for obj in parts[start:]:
   obj['Name']='Porch soffit'
   obj['Properties'].update(CanCollide=False,CanTouch=False,CanQuery=False)
 # Fill to the two actual wall lines. No solid cap across the door trigger.
 patch([*edge,complex(edge[-1].real,-4.35),1.63-4.35j,1.63+.08j,complex(edge[0].real,.08)],4.297,.807,'ede0c2','Concrete')
 for a,b in zip(edge,edge[1:]):
  t=s.child(*xy((a+b)/2),(b-a)/abs(b-a))
  w=abs(a-b)+.017
  for z,y,d,h,c,m in [(3.461,0,.261,.127,'533d32','Wood'),(3.585,0,.196,.811,'855342','Brick'),
                      (4.386,0,.265,.083,'beaa8a','Concrete'),(4.466,-.026,.302,.084,'54483a','Metal')]:
   t.box('Curved entrance',0,y,z,w,d,h,c,m)
 # Roof outriggers, tapered supports and stone plinths. Maintain wheelchair
 # width about the main axis. The pergola ends remain clear of the path.
 for i,x in enumerate([-.838,1.822,4.855]):
  y=front(x)
  s.box('Brick plinth',x,y,.137,.587,.59,.803,'834e38','Brick')
  s.box('Cut cap',x,y,.923,.713,.719,.116,'d4c5a8')
  s.box('Timber shoe',x,y,1.031,.354,.35,.204,'403831','Metal')
  s.box('Porch column',x,y,1.183,.226,.246,2.285,'745336','Wood')
  s.rod('Angled brace',(x,y,1.277),(x,y-1.084,3.705),.161,'775336','Wood',False,.247)
  s.box('Rafter tail',x,y-.029,3.296,.226,2.915,.234,'906b45','Wood')
  s.box('Wood end',x,y-1.497,3.274,.251,.051,.265,'66452c','Wood')
  for z in (1.354,3.381):
   s.rod('Bronze stud',(x-.135,y,z),(x+.135,y,z),.049,'735e40')
 for j in range(3):
  pts=[complex(x,front(x)-.37-.381*j) for x in (-.911,.476,1.821,3.071,4.974)]
  for a,b in zip(pts,pts[1:]):
   s.box('Pergola rail',*xy((a+b)/2),3.687,abs(a-b)+.125,.132,.161,'896543','Wood',axis=(b-a)/abs(b-a))
 for y in (-.771,-2.239,-4.358,-6.388):
  lamp=s.cylinder('Recessed porch light',.273,y,3.445,.202,.052,'fff4d8','Neon')
  if y in (-.771,-4.358):lamp['Children']=[dict(ClassName='PointLight',Name='Downlight',Properties=dict(Brightness=.49,Range=14,Color=[1,.891,.727]))]
 s.box('Door head',0,-.164,3.01,2.572,.237,.421,'3b3933','Metal')
 s.label('Lobby name','BURNETT HONORS COLLEGE',0,-.304,3.214,2.381,.18,'eee4c9',face='Back')
 s.box('Threshold mat',0,-.988,.15,2.471,1.395,.029,'41413b','Fabric')
 # Continue the dark glazing at the folded corner beside the entrance.
 for j in range(4):
  x=2.112+j*.655
  s.box('Bronze window',x,-4.477,.231,.641,.087,2.939,'263738','Glass',Reflectance=.109)
  s.box('Bronze frame',x-.321,-4.556,.221,.059,.133,2.981,'292722','Metal')
 for z in (.187,1.034,2.414,3.167):
  s.box('Transom bar',3.101,-4.553,z,2.691,.127,.069,'282925','Metal')
 # Layered shade planting along the low wall, outside the path.
 rng=random.Random(95001)
 for j in range(24):
  x=5.963+rng.random()*.492
  y=-5.961-.546*j
  if j%3:shrub(s,x,y,rng,rng.uniform(.63,.954))
  else:tuft(s,x,y,.037,rng,.815)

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
 west_canopy(put,parts,fill)
 F('Terrace wall',5.44,-12.11,0,.36,14.21,.72,'83513c','Brick')
 F('Terrace cap',5.44,-12.11,.72,.47,14.32,.09,'c4b492','Concrete')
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

def corridor_end(put,parts,a,b,height,brick):
 # The glazed end of the east walk is visible at 1:06–09. Keep the
 # original two classroom-side bays on the remainder of this edge.
 if a.imag>b.imag:a,b=b,a
 length=abs(b-a)
 u=(b-a)/length
 t=Site(put,parts,a,u)
 t.box('Coping',length/2,0,height,length+.10,.53,.42,'eee5ce')
 t.box('Facade',(length+2.616)/2,0,0,length-2.536,.28,height,brick,'Brick',solid=True)
 for i in (1,2):
  x=length*(i+.5)/3
  t.box('Glazing',x,0,1.225,length*.79/3,.33,1.65,'355b6b','Glass',solid=True)
  glazing(put,parts,a+u*x,u,length*.79/3)
  t.box('Sill',x,0,1.105,length*.81/3,.46,.13,'e8dcc1',solid=True)
 t.box('End parapet',1.32,0,3.77,2.69,.28,height-3.77,brick,'Brick',solid=True)
 t.box('End sill',1.32,0,0,2.69,.31,.229,brick,'Brick',solid=True)
 t.box('East daylight',1.32,0,.209,2.6,.076,3.566,'bad1d3','Glass',
       Transparency=.752,Reflectance=.008,CastShadow=False,solid=True)
 for x in (.154,1.87,2.567):
  t.box('End mullion',x,0,.193,.068,.18,3.597,'272324','Metal')
 for i in range(8):
  t.box('End transom',1.336,0,.216+i*.502,2.542,.158,.062,'2b2624','Metal')
 return True

def garden_passage(q):
 # Crossbar and paired door leaves at 1:06. Keep the same prompt and
 # moving hardware contract as the other entrances. Location inferred.
 frame='29262a'
 q.box('Stone threshold',0,-.282,.102,2.11,.954,.065,'c7bfb0',solid=True)
 door=q.box('Corridor garden doors',0,-.059,.169,2.01,.068,2.346,'8a9999','Glass',
            Transparency=.863,CastShadow=False,solid=True)
 fittings=[dict(ClassName='ProximityPrompt',Name='Open',Properties=dict(
  ActionText='Open',ObjectText='Meditation Garden',MaxActivationDistance=10,RequiresLineOfSight=False))]
 start=len(q.parts)
 for x in (-.974,0,.974):
  q.box('Door stile',x,-.059,.171,.079,.114,2.34,frame,'Metal')
 for z,h in [(.176,.19),(1.109,.119),(2.418,.098)]:
  q.box('Door rail',0,-.059,z,2.006,.111,h,frame,'Metal')
 for k in (-1,1):
  q.box('Panic bar',k*.487,.048,1.144,.795,.091,.072,'585559','Metal')
  q.box('Latch',k*.154,.04,1.097,.138,.097,.135,frame,'Metal')
  q.rod('Exterior pull',(k*.164,-.176,1.01),(k*.164,-.176,1.427),.036,frame)
  q.box('Closer',k*.734,.045,2.389,.344,.124,.089,'82817b','Metal')
  q.rod('Closer link',(k*.735,.103,2.441),(k*.528,.16,2.532),.024,'aeaaa1')
 fittings.extend(q.parts[start:])
 del q.parts[start:]
 door['Children']=fittings
 q.box('Transom',0,-.081,2.503,2.037,.071,.526,'657176','Glass',Transparency=.53,solid=True)
 q.box('Transom rail',0,-.056,2.501,2.125,.155,.06,frame,'Metal')
 q.box('Transom stile',0,-.056,2.507,.066,.149,.518,frame,'Metal')
 q.box('Alarm',-1.264,.235,1.197,.136,.086,.158,'96291e','SmoothPlastic')
 q.box('Pull station',-1.264,.283,1.256,.081,.017,.046,'d3c3ac','Metal')

def gallery_pair(t):
 # Two matted sepia works on the long masonry pier. The prints are
 # tonal architectural studies, not identified works.
 for k in (-1,1):
  p=t.child(.386*k,.229)
  p.box('Picture frame',0,0,1.286,.646,.043,.843,'775133','Wood')
  p.box('Ivory mount',0,.027,1.311,.592,.018,.792,'eee4ce','SmoothPlastic')
  p.box('Sepia field',0,.044,1.443,.449,.017,.492,'cbc0a6')
  for j in range(6):
   x=(j-2.5)*.066
   z=1.513+.037*((j*k+2)%4)
   p.box('Sepia study',x,.056,z,.053,.015,.161+.061*((k*j)%3),'96866e' if j%2 else 'ad9f89')
  p.box('Print rule',0,.061,1.523,.391,.015,.02,'837461')

def garden_wall(put,parts,a,b,height,brick):
 # Camera looking east at 1:06. Full-height runs of brick interrupt
 # recessed bronze windows. Glazing widths follow the teaching bays.
 if a.real>b.real:a,b=b,a
 length=abs(b-a)
 t=Site(put,parts,a,(b-a)/length)
 masonry='796051'
 frame='292425'
 head=3.015
 t.box('Coping',length/2,0,height,length+.1,.53,.42,'eee5ce')
 t.box('Window head',length/2,0,head,length+.08,.339,height-head,brick,'Brick',solid=True)
 # Span centres are given relative to the west end of the wall.
 gaps=[(.443,6.62,False),(10.265,12.353,True),(14.074,18.202,False),
       (20.067,24.371,False),(26.462,30.793,False),(33.148,37.604,False),
       (39.56,43.641,False),(45.592,length-.383,False)]
 cursor=0
 for index,(l,r,door) in enumerate(gaps+[(length,length,False)]):
  x=(l+cursor)/2
  w=l-cursor
  t.box('Garden pier',x,0,0,w+.015,.347,head+.005,brick,'Brick',solid=True)
  t.box('Gallery brick',x,.117,.15,w+.024,.171,3.679,masonry,'Brick')
  if index in (1,4):gallery_pair(t.child(x,0))
  if w>1.5:
   t.box('Sconce back',l-.31,.217,2.528,.217,.069,.576,'615444','Metal')
   t.box('Sconce glass',l-.31,.276,2.556,.17,.098,.516,'fff3d5','Neon')
   t.box('Sconce arm',l-.31,.242,2.437,.047,.099,.166,'8d7e6c','Metal')
  if r<=l:break
  q=t.child((r+l)/2,0)
  width=r-l
  cursor=r
  for k in (-1,1):
   q.box('Recess jamb',k*(width/2-.021),-.078,.165,.074,.174,head-.155,frame,'Metal')
  q.box('Recess head',0,-.074,head-.058,width,.18,.076,frame,'Metal')
  if door:
   garden_passage(q)
   continue
  q.box('Masonry sill',0,0,0,width,.346,.277,brick,'Brick',solid=True)
  q.box('Window stool',0,.03,.262,width,.384,.05,'a9977f')
  q.box('Garden light',0,-.093,.299,width,.046,head-.293,'b2c6c4','Glass',
        Transparency=.915,Reflectance=.016,CastShadow=False,solid=True)
  cols=round(width/1.063)
  for j in range(1,cols):
   q.box('Bronze jamb',width*(j/cols-.5),-.077,.287,.056,.144,head-.276,frame,'Metal')
  for z in (.293,.977,1.712,2.421):
   q.box('Bronze sash',0,-.068,z,width,.135,.057,frame,'Metal')
  q.box('Head flashing',0,-.157,head,width+.133,.18,.054,'897e70','Metal')
 return True

def interior_windows(put,parts,a,b,height,brick):
 # BHC tour 0:54–1:10. The old applied panes had a full brick wall
 # behind them. Use the same wall path and garden bay spacing. Only
 # replace the wall spans seen from the arcade and the round lounge.
 p=(a+b)/2
 if 29.2<p.imag<29.4 and abs(a-b)>48 and p.real>-210:
  return garden_wall(put,parts,a,b,height,brick)
 if -165.3<p.real<-165.2 and 35<p.imag<36:
  return corridor_end(put,parts,a,b,height,brick)
 if not (-232.5<p.real<-217.9 and p.imag>41.7):return False
 length=abs(a-b)
 t=Site(put,parts,p,(b-a)/length)
 sill=.573
 head=3.43
 t.box('Masonry sill',0,0,0,length+.08,.28,sill,brick,'Brick',solid=True)
 t.box('Window head',0,0,head,length+.08,.28,height-head,brick,'Brick',solid=True)
 frame='262528'
 opening=length-.372
 for k in (-1,1):
  t.box('Brick reveal',k*(length+opening)/4,0,sill,(length-opening)/2+.064,.316,head-sill,brick,'Brick',solid=True)
  t.box('Lounge pier',k*(length+opening)/4,-.18,.15,(length-opening)/2+.073,.107,3.699,'e3ded5')
 t.box('Reading light',0,0,sill,opening,.083,head-sill,'92a9a6','Glass',
       Transparency=.73,Reflectance=.052,CastShadow=False,solid=True)
 cols=2
 for i in range(cols+1):
  t.box('Bronze jamb',opening*(i/cols-.5),0,sill,.075,.262,head-sill,frame,'Metal')
 for z in (sill,1.31,2.427,head-.035):
  t.box('Bronze sash',0,0,z,opening+.078,.228,.066,frame,'Metal')
 t.box('Sill',0,0,sill-.081,opening+.105,.431,.091,'cdbfae')
 return True
