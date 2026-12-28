"""Floor 2 study furniture. Coordinates are the visitor map lib2.png crop
(155,1220)-(1305,2195). Lifts, shell and the continuous accessible center
aisle take precedence over icons near the plan edges. See hitt-commons.json.
"""
from math import pi
from random import Random
from commons_geometry import polar,xy

ash='bc9469';steel='747474';ink='323239'; flax='d9bb75'; paper='f0efdf'
red='944337'; mustard='b7a342'; grey='697474'

def place(s,x,y,a=0):
 return s.child((x-505)/18.6,(1749-y)/19.2,polar(a))

def chair(t,x,y,u,col=grey,swivel=False):
 q=t.child(x,y,u)
 q.box('Commons chair',0,0,.433,.473,.473,.062,col,'SmoothPlastic',solid=True,cls='Seat')
 q.rod('Back', (0,-.19,.459),(0,-.268,.896),.057,col,'SmoothPlastic',False,.464)
 q.rod('Rim',(-.208,-.268,.897),(.208,-.268,.897),.056,col,'SmoothPlastic')
 if swivel:
  q.cylinder('Chair swivel',0,0,.079,.067,.357,ink)
  for k in range(4):
   v=polar(k*pi/2+.76)*.287
   q.rod('Caster arm',(0,0,.096),(*xy(v),.039),.053,ink)
 else:
  for a in (-1,1):
   q.rod('Front leg',(.213*a,.211,.022),(.18*a,.154,.459),.034,steel)
   q.rod('Back leg',(.211*a,-.227,.022),(.181*a,-.172,.463),.034,steel)
  for i in range(3):q.box('Chair slot',0,-.235-.014*i,.672+.059*i,.239,.034,.018,'525452')

def computer(t,x,y):
 t.box('Monitor base',x,y,.782,.294,.219,.024,ink,'Metal')
 t.box('Stem',x,y,.801,.053,.054,.246,ink,'Metal')
 t.box('Monitor',x,y,.956,.565,.058,.342,ink)
 t.box('Monitor glass',x,y-.032,.978,.527,.016,.294,'243e4d','Glass')
 t.box('Keyboard',x,y-.31,.781,.433,.147,.022,ink)
 t.ball('Mouse',x+.28,y-.305,.797,.072,.11,.039,ink,'SmoothPlastic')

def bench(t,n=3,both=True,pc=False):
 # The long groups on the map are banks of separate paired worktops.
 w=1.241*n
 d=1.376 if both else .731
 for i in range(n):
  x=(i-(n-1)/2)*1.241
  t.box('Laminate top',x,0,.724,1.233,d,.054,paper if not pc else 'b99d79','SmoothPlastic',solid=True)
  for k in ((1,-1) if both else (1,)):
   if pc:computer(t.child(x,0,k),0,-.132 if both else .143)
   chair(t,x,-k*(d*.5+.317),k,(red,grey,mustard)[(n+i+k)%3] if not pc else '474948',pc)
 for x in (-w/2+.078,w/2-.078):
  t.box('End panel',x,0,.046,.057,d-.033,.683,steel,'Metal')
 t.box('Apron',0,0,.609,w-.129,.149,.12,steel,'Metal')
 if both:
  t.box('Power strip',0,0,.775,w-.146,.119,.039,'76756b','Metal')
  for j in range(n):t.box('Power tap',(j-(n-1)/2)*1.241,0,.797,.189,.116,.041,ink)

def study_pod(t,pc):
 # Y-shaped work cluster. Each of three occupants faces a different direction.
 t.cylinder('Service hub',0,0,.02,.343,.929,steel)
 t.cylinder('Cable chase',0,0,.698,1.364,.072,'a18a6b' if pc else 'cccbbf','SmoothPlastic')
 for i in range(3):
  q=t.child(0,0,polar(i*2*pi/3))
  q.box('Petal',0,-.662,.719,1.165,.635,.058,'bf9c72' if pc else 'd9d7cb','SmoothPlastic',solid=True)
  q.box('Pedestal',0,-.54,.028,.103,.127,.703,steel,'Metal')
  q.box('Foot',0,-.54,.024,.652,.244,.054,steel,'Metal')
  if pc:computer(q,0,-.487)
  chair(q,0,-1.272,1,'46484a' if pc else '417089',pc)
  q.rod('Desk spine',(0,0,.791),(.891,-.511,.791),.052,'665e4d')
  if pc:
   q.rod('Frosted partition',(0,0,1.059),(.905,-.523,1.059),.484,'cfbf94','SmoothPlastic',False,.028)

def column_table(t,workstations=True):
 t.box('Column',0,0,0,.676,.676,3.444,'97826d',solid=True)
 t.cylinder('Yellow halo',0,0,3.046,3.677,.273,'d1a631','SmoothPlastic')
 t.cylinder('Drum underside',0,0,3.037,3.58,.023,'edd69f','SmoothPlastic')
 t.cylinder('Wraparound table',0,0,.719,2.302,.06,ash,'Wood',solid=True)
 for i in range(4):
  u=t.child(0,0,polar(i*pi/2))
  if workstations:computer(u,0,-.592)
  chair(u,0,-1.413,1,'3f4140',True)

def stacks(s):
 # Six long diagonal aisles of Curriculum Materials, rather than six short
 # units in the center of the carpet. Keep books aligned to the shelf faces.
 rng=Random(202612)
 palette=('784439','465c60','395876','b58a4f','5c6748','b69370','814f48','756076','655449')
 for i in range(6):
  t=place(s,306+21.95*(i-2.5),511-21.62*(i-2.5),pi/4)
  length=13.016 if i not in (0,5) else 12.651
  t.box('Curriculum stacks',0,0,.024,.578,length,1.756,'534435','Wood',solid=True)
  for a in (-1,1):
   t.box('End cap',0,a*length/2,.022,.662,.094,1.815,'af895d','Wood')
   t.box('Stack guide',0,a*(length/2+.069),1.273,.568,.037,.374,'374249')
   t.label('Collection','Curriculum\nMaterials',0,a*(length/2+.11),1.341,.504,.244,paper,face='Front' if a>0 else 'Back')
  for j in range(10):
   t.box('Stack upright',0,(j/9-.5)*length,.081,.683,.039,1.716,'9e8869','Metal')
  for row in range(5):
   z=.104+.339*row
   t.box('Shelf',0,0,z,.673,length,.038,'bca687','Metal')
   # A shared solid through the opaque center gives both faces real depth.
   # Alternate narrow volumes with sets. Standalone volumes share a
   # single deeper body across both faces of the opaque bookcase.
   for j in range(36):
    x=(j/36-.5)*length
    pitch=length/36
    w=rng.uniform(.072,.162)
    for y,d in ((x+w/2,w),(x+w+(pitch-w)/2,pitch-w)):
     h=rng.uniform(.207,.294)
     t.box('Library spines',0,y,z+.039,rng.uniform(.618,.647),d-.009,h,rng.choice(palette),'SmoothPlastic')
    if j%2==row%2:t.box('Call numbers',0,x+w/2,z+.081,.65,w-.022,.039,'e9e1cc')
    if j%4==i%4:t.box('Spine title',0,x+w+(pitch-w)/2,z+.209,.651,pitch-w-.037,.017,'cbb57e')
  t.box('Top cap',0,0,1.782,.694,length+.123,.069,'c3a378','Wood')
 # Wall study counter and the south-facing carrel pairs.
 bench(place(s,235,365,pi/4),6,False,True)
 for x,y in [(194,550),(236,592),(260,616),(284,640),(309,665),(354,712)]:
  bench(place(s,x-11,y+12,-pi/4),2 if x in (194,354) else 1)
 # Two short serpentine runs between the Commons and circulation.
 for j,(x,y) in enumerate([(785,147),(814,190)]):
  t=place(s,x,y,-.338)
  for k in range(-2,3):
   u=t.child(.106*(1-abs(k)),k*1.598,polar(.118 if k>=0 else -.118))
   u.box('Book display',0,0,.017,.549,1.603,1.27,ash,'Wood',solid=True)
   for r in range(3):
    for h in range(4):
     u.box('New books',0,-.59+.394*h,.129+r*.381,.596,.372,.312,rng.choice(palette))
    u.box('Book ledge',0,0,.096+.381*r,.673,1.607,.033,'e2d4b3')
  t.box('End plate',0,-4.018,.543,.518,.069,.638,'21577a')
  t.label('Display title',('Graphic\nNovels','New\nBooks')[j],0,-4.074,.701,.466,.318,paper,face='Back')

def print_zone(s):
 # Three copier symbols follow the diagonal wall behind the ring on the map.
 t=s.child(-10.817,48.675)
 t.cylinder('Print carpet',0,0,.004,8.983,.024,'aca594','Fabric')
 t.ring('Carpet ring',0,0,.029,3.968,.456,.016,'787e7b','Fabric',n=36)
 for d in (-1,1):
  u=t.child(d*3.038,d*3.038,polar(pi/4))
  u.box('Print pier',0,0,.037,.773,.781,3.377,'977d63',solid=True)
  u.box('Pier case',0,0,.253,1.057,1.048,.867,'966d45','Wood')
 for i in range(3):
  u=t.child(-2.849+(i-1)*1.219,2.849+(i-1)*1.219,polar(pi/4))
  u.box('Copier',0,0,.057,1.153,.793,1.022,'e6e5df',solid=True)
  u.box('Tray',0,-.398,.728,1.096,.189,.274,'343536')
  u.box('Scanner lid',0,0,1.064,1.18,.869,.104,'44464b')
  for j in range(3):
   u.box('Drawer',0,-.408,.117+j*.19,1.036,.053,.176,'cfceca')
   u.box('Handle',0,-.439,.18+j*.19,.297,.037,.034,'55575c')
  u.box('Controls',.326,-.445,1.149,.338,.123,.204,ink)
  u.box('Touch display',.326,-.512,1.169,.301,.021,.149,'537b95','SmoothPlastic')
 # Curved worktop with a real opening toward the study aisle.
 t.ring('Print desk',0,0,.048,1.753,.495,.917,'966640','Wood',n=14,start=pi*.411,end=1.963*pi,solid=True)
 t.ring('Print desk edge',0,0,.96,1.753,.72,.081,'dedacf','Marble',n=14,start=pi*.411,end=1.963*pi)
 for a in (pi*.591,pi*1.053,pi*1.596):
  q=t.child(*xy(1.726*polar(a)),polar(a+pi/2),.262)
  computer(q,0,0)
 t.cylinder('Print drum',0,0,2.928,4.657,.407,'554737','Wood')
 t.cylinder('Frosted lens',0,0,2.913,4.49,.032,'ebe1cb')
 for i in range(4):
  u=t.child(0,0,polar(i*pi/2))
  u.label('Print Zone','PRINT ZONE',0,-2.345,3.009,2.354,.236,'efe9d0',face='Back')

def commons(s):
 print_zone(s)
 stacks(s)
 # Map 201A. The three straight six-seat tables step north, plus a row
 # of four places and two angled banks looking across the main aisle.
 for x,y in [(614,399),(699,367),(761,349)]:bench(place(s,x,y,pi/2))
 bench(place(s,810,343,pi/2),4,False)
 for x,y in [(583,655),(710,533),(1103,262)]:
  bench(place(s,x,y,pi/4 if x<1000 else -pi/4))
 for x,y in [(566,123),(558,178),(576,230),(595,288),(636,254),(679,279),(717,246),(862,257),(902,221),(945,240)]:
  study_pod(place(s,x,y),False)
 for x,y in [(553,818),(620,719),(655,677),(730,599),(764,557),(849,489),(888,446),(970,374),(1006,331)]:
  study_pod(place(s,x,y,pi/4),True)
 for x,y in [(672,742),(783,624),(900,512),(1017,403)]:
  bench(place(s,x,y,pi/4),4,False,True)
 for x,y in [(565,714),(760,487),(873,363)]:
  column_table(place(s,x,y,pi/4))
 # Study bar against the diagonal wall. Segmented at the map's breaks.
 for x,y in [(718,767),(792,692),(865,619)]:
  bench(place(s,x,y,pi/4),3,False)
 for x,y in [(627,519),(707,442),(1024,237)]:
  t=place(s,x,y)
  for j in range(4):
   q=t.child(0,0,polar(j*pi/2+.78))
   q.ball('Study petal',0,-.472,.748,.87,.851,.079,'be946f','Wood')
   q.cylinder('Table stem',0,-.472,.032,.077,.696,steel)
   chair(q,0,-1.138,1,'705046')
 # Short bands of ochre and gray carpet tile match the design case study.
 for x,y in [(628,401),(698,371),(761,351),(624,513)]:
  t=place(s,x,y)
  for j in range(9):
   t.box('Carpet tile',.421*(j-4),0,.007,.419,4.343,.019,('a8a68b','b4ac72','ada273','c0b179','969683')[j%5],'Fabric')
