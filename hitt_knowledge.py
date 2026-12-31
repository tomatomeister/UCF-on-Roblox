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

def commons_seat(t,x,y,u,col=grey,swivel=False):
 # Borrelli pp. 2–3. Keep the same Seat footprint, pivot and facing as
 # the visitor-plan chairs. The two types have different frames and backs.
 q=t.child(x,y,u)
 shell='252428'
 back,colour={grey:('Slate weave','47585a'),mustard:('Wine weave','6d3940'),red:('Rust weave','913c29')}[grey if swivel else col]
 pad='4a2d33' if swivel else ('a7b128' if col!=red else '55262a')
 q.box('Commons chair',0,0,.433,.473,.473,.062,pad,'SmoothPlastic',solid=True,cls='Seat')
 q.rod('Waterfall edge',(-.201,.222,.456),(.201,.222,.456),.071,pad,'SmoothPlastic')
 if swivel:
  q.cylinder('Chair swivel',0,0,.085,.058,.351,shell)
  for j in range(5):
   a=q.child(0,0,polar(j*2*pi/5+.5))
   a.rod('Caster arm',(0,0,.149),(0,.303,.088),.036,shell,'Metal',False,.048)
   a.rod('Roller',(-.019,.301,.055),(.019,.301,.055),.074,shell,'SmoothPlastic')
  q.rod('Mesh back',(0,-.222,.493),(0,-.316,.991),.026,'29282b','Fabric',False,.46,Transparency=.33)
  q.rod('Head rail',(-.232,-.316,.986),(.232,-.316,.986),.037,shell)
  q.rod('Lumbar',(-.219,-.256,.66),(.219,-.256,.66),.038,shell,'SmoothPlastic',False,.049)
  for k in (-1,1):
   q.rod('Mesh frame',(k*.22,-.214,.449),(k*.238,-.317,.99),.034,shell)
   q.rod('Elbow',(k*.21,-.06,.427),(k*.267,-.045,.64),.032,shell)
   q.box('Arm rest',k*.266,-.03,.628,.056,.338,.036,shell,'SmoothPlastic')
 else:
  # Inclined center with turned-in wings and an exposed silver seat rail.
  q.rod(back,(0,-.221,.48),(0,-.293,.921),.049,colour,'SmoothPlastic',False,.363)
  q.rod('Upholstered roll',(-.21,-.293,.918),(.21,-.293,.918),.047,colour,'SmoothPlastic')
  q.rod('Seat rail',(-.213,-.206,.434),(.213,-.206,.434),.031,'b3aaa1')
  for k in (-1,1):
   a=q.child(k*.204,.021,polar(k*.31))
   a.rod('Curved edge',(-k*.086,-.223,.476),(-k*.079,-.297,.916),.056,colour,'SmoothPlastic',False,.082)
   q.rod('Front leg',(.219*k,.226,.022),(.187*k,.174,.459),.026,'b7b5ac')
   q.rod('Back leg',(.226*k,-.262,.022),(.187*k,-.177,.46),.028,'b7b5ac')
   q.rod('Tubular return',(.203*k,-.21,.425),(.192*k,.191,.425),.033,'c2bfb4')

def workstation(t,x,y):
 # The LCD is angled back on a riser above the keyboard tray.
 t.box('Monitor base',x,y,.779,.361,.208,.025,'272628','Metal')
 t.rod('Riser',(x,y+.02,.8),(x,y+.079,1.043),.044,ink,'Metal',False,.108)
 def panel(name,dx,dz,w,h,d,c,m='SmoothPlastic',front=0):
  z=.883+dz
  a=y+.167*dz-front
  t.rod(name,(x+dx,a,z),(x+dx,a+.167*h,z+h),d,c,m,False,w,overlap=0)
 panel('Monitor',0,0,.555,.358,.054,'1d1d21')
 panel('Monitor glass',0,.027,.514,.306,.016,'b9d2d3',front=.033)
 panel('Desktop menu',0,.295,.512,.033,.016,'33627c',front=.038)
 panel('Login panel',-.052,.081,.288,.169,.016,'e1e2d8',front=.038)
 panel('Account',.161,.126,.076,.076,.016,'ac763e',front=.038)
 t.box('Keyboard',x,y-.319,.781,.432,.163,.022,'16171b')
 t.box('Key field',x-.053,y-.32,.8,.294,.119,.015,'383739','Metal')
 t.ball('Mouse',x+.287,y-.312,.801,.072,.11,.04,ink,'SmoothPlastic')

def bench(t,n=3,both=True,pc=False,*,study=False):
 seat=commons_seat if study else chair
 display=workstation if study else computer
 # The long groups on the map are banks of separate paired worktops.
 w=1.241*n
 d=1.376 if both else .731
 for i in range(n):
  x=(i-(n-1)/2)*1.241
  t.box('Laminate top',x,0,.724,1.233,d,.054,paper if not pc else 'b99d79','SmoothPlastic',solid=True)
  for k in ((1,-1) if both else (1,)):
   if pc:display(t.child(x,0,k),0,-.132 if both else .143)
   seat(t,x,-k*(d*.5+.317),k,(red,grey,mustard)[(n+i+k)%3] if not pc else '474948',pc)
 for x in (-w/2+.078,w/2-.078):
  if study:
   for k in (-1,1):
    t.rod('Table leg',(x,k*(d/2-.048),.039),(x,k*(d/2-.094),.725),.044,'9b978c')
   t.rod('Foot rail',(x,-d/2+.068,.104),(x,d/2-.068,.104),.044,'9b978c')
  else:t.box('End panel',x,0,.046,.057,d-.033,.683,steel,'Metal')
 if study:t.box('Table edge',0,0,.699,w-.015,d-.018,.026,'706550','Metal')
 t.box('Apron',0,0,.609,w-.129,.149,.12,steel,'Metal')
 if both:
  t.box('Power strip',0,0,.775,w-.146,.119,.039,'76756b','Metal')
  for j in range(n):t.box('Power tap',(j-(n-1)/2)*1.241,0,.797,.189,.116,.041,ink)

def study_pod(t,pc):
 # Three radial privacy screens and a frosted inverted reflector at
 # the computing pods. Non-PC pods use the open group tables on lib2.
 t.cylinder('Service hub',0,0,.02,.237,.929 if pc else .73,steel)
 t.cylinder('Cable chase',0,0,.698,1.364,.072,'a18a6b' if pc else 'cccbbf','SmoothPlastic')
 if pc:
  t.cylinder('Uplight mast',0,0,.766,.088,1.833,'706c5f')
  t.cylinder('Reflector socket',0,0,2.434,.17,.192,'635e58')
  t.ball('Bowl',0,0,2.764,1.442,1.442,.364,'dbd4c2','SmoothPlastic',Transparency=.143)
  t.cylinder('Diffuser',0,0,2.764,1.451,.042,'fff5dc','Neon')
 for i in range(3):
  q=t.child(0,0,polar(i*2*pi/3))
  q.box('Petal',0,-.662,.719,1.165,.635,.058,'896649' if pc else 'e3e0d4','SmoothPlastic',solid=True)
  q.box('Pedestal',0,-.54,.028,.103,.127,.703,steel,'Metal')
  q.box('Foot',0,-.54,.024,.652,.244,.054,steel,'Metal')
  if pc:workstation(q,0,-.515)
  commons_seat(q,0,-1.272,1,(grey,red,mustard)[i],pc)
  q.rod('Desk spine',(0,0,.791),(.891,-.511,.791),.052,'665e4d')
  if pc:
   r=q.child(0,0,polar(-pi/6))
   r.rod('Mast fork',(0,0,2.517),(.312,0,2.683),.032,steel)
   r.cylinder('Screen post',1.132,0,.034,.059,1.439,steel)
   r.cylinder('Glide',1.132,0,.02,.172,.028,steel)
   r.box('Privacy panel',.577,0,.218,1.075,.038,1.193,'c39542' if i else '887e91','SmoothPlastic',Transparency=.115)
   for h in (.18,1.409):r.box('Screen rail',.563,0,h,1.131,.05,.043,'877e6f','Metal')

def column_table(t):
 # A continuous radiused walnut counter with a deep bronze apron.
 t.box('Column',0,0,0,.846,.846,3.444,'755436','Marble',solid=True)
 t.box('Column foot',0,0,.012,.877,.877,.114,'392d26','Metal')
 t.box('Bronze sleeve',0,0,.121,.86,.86,.739,'644832','Metal')
 t.cylinder('Yellow halo',0,0,2.865,3.473,.335,'ae801a','SmoothPlastic')
 t.cylinder('Drum underside',0,0,2.855,3.456,.024,'a17941','Metal')
 t.cylinder('Drum suspension',0,0,3.19,1.294,.254,'988358')
 t.cylinder('Wraparound table',0,0,.721,2.323,.058,'533020','Wood',solid=True)
 t.cylinder('Counter edging',0,0,.69,2.319,.036,'49301d','Wood')
 for i in range(4):
  u=t.child(0,0,polar(i*pi/2))
  u.rod('Table brace',(0,-.429,.413),(0,-.932,.713),.046,'514334','Metal',False,.076)
  if i==1:
   u.box('Pier sconce',0,-.443,2.17,.406,.079,.239,'a07948','Metal')
   b=u.box('Amber diffuser',0,-.487,2.201,.367,.069,.176,'ffe3a7','Neon')
   b['Children']=[dict(ClassName='PointLight',Name='Wall wash',Properties=dict(Range=7.2,Brightness=.64,Color=[1,.72,.37]))]
  workstation(u,0,-.62)
  u.box('Mouse mat',.29,-.918,.78,.189,.187,.016,'ce8d38','SmoothPlastic')
  commons_seat(u,0,-1.413,1,swivel=True)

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
    # Split the former single-color blocks into varied book sets.
    for h in range(12):
     y=-.715+.13*h
     u.box('New books',0,y,.129+r*.381,.596,.126,rng.uniform(.222,.335),rng.choice(palette),'SmoothPlastic')
     if (h+r)%3==1:u.box('Catalog strip',0,y,.178+r*.381,.601,.092,.038,'ebe5d5')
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
 for x,y in [(614,399),(699,367),(761,349)]:bench(place(s,x,y,pi/2),study=True)
 bench(place(s,810,343,pi/2),4,False,study=True)
 for x,y in [(583,655),(710,533),(1103,262)]:
  bench(place(s,x,y,pi/4 if x<1000 else -pi/4),study=True)
 for x,y in [(566,123),(558,178),(576,230),(595,288),(636,254),(679,279),(717,246),(862,257),(902,221),(945,240)]:
  study_pod(place(s,x,y),False)
 for x,y in [(553,818),(620,719),(655,677),(730,599),(764,557),(849,489),(888,446),(970,374),(1006,331)]:
  study_pod(place(s,x,y,pi/4),True)
 for x,y in [(672,742),(783,624),(900,512),(1017,403)]:
  bench(place(s,x,y,pi/4),4,False,True,study=True)
 for x,y in [(565,714),(760,487),(873,363)]:
  column_table(place(s,x,y,pi/4))
 # Study bar against the diagonal wall. Segmented at the map's breaks.
 for x,y in [(718,767),(792,692),(865,619)]:
  bench(place(s,x,y,pi/4),3,False,study=True)
 # Four independent round-ended tables to a cluster, plus the diagonal
 # two-place group between the first two clusters (visitor map 201A).
 for x,y,n in [(627,519,4),(707,442,4),(1024,237,4),(671,481,2)]:
  t=place(s,x,y)
  t.cylinder('Table link',0,0,.713,.429,.061,'493421','Wood')
  for j in range(n):
   q=t.child(0,0,polar(j*2*pi/n+pi/4))
   q.cylinder('Study petal',0,-.468,.716,.658,.064,'795237','Wood',solid=True)
   q.box('Study return',0,-.306,.717,.317,.291,.062,'795237','Wood',solid=True)
   q.cylinder('Table stem',0,-.468,.036,.085,.688,steel)
   q.cylinder('Pedestal shoe',0,-.468,.023,.546,.033,'585251')
   commons_seat(q,0,-1.183,1,(red,grey)[j%2])
 commons_finishes(s)

def commons_finishes(s):
 # The band of computer stations follows the diagonal window wall.
 # Tan on the column line, quarter-turned tile across the study field.
 t=place(s,760,487,pi/4)
 s.box('Commons sand',14,67,0,25.5,42,.015,'bcaa8c','Fabric',CastShadow=False)
 for start,end,left,right in [(-10,12,1.97,7.46),(-5.48,12,7.46,11.93),
                              (-1,12,11.93,16.366),(3.4,9.94,16.366,20.7)]:
  t.box('Commons weave',(start+end)/2,(left+right)/2,.015,end-start,right-left,
        .015,'b3a463','Fabric',CastShadow=False)
 # The map marks two more bare square piers in the table field.
 for x,y in [(654,364),(531,477)]:
  q=place(s,x,y,pi/4)
  q.box('Study pier',0,0,0,.798,.798,3.438,'baa171',solid=True)
  q.box('Study plinth',0,0,.011,.81,.81,.112,'685948','Metal')
 # Suspended grid and inset lamp wells. Keep the library's own light
 # sources at their original positions below the acoustic ceiling.
 q=s.child(12.5,67)
 w,d=28.5,42
 q.box('Acoustic panels',0,0,3.414,w,d,.029,'ad9f84','Concrete')
 for k in range(int(w/1.5)+1):
  q.box('Ceiling runner',-w/2+k*1.5,0,3.386,.026,d,.036,'746853','Metal')
 for j in range(int(d/1.5)):
  yy=-d/2+1.5*j
  q.box('Cross rail',0,yy,3.39,w,.026,.028,'6d6457','Metal')
  for side in (-1,1):
   q.box('Panel seam',0,yy+.75+.234*side,3.404,w,.015,.018,'817766')
  if j%2==0:
   for k in range(1+j%4,int(w/1.5),3):
    xx=-w/2+.75+1.5*k
    q.box('Recess frame',xx,yy+.75,3.374,1.452,.505,.043,'877d69','Metal')
    q.box('Louvered light',xx,yy+.75,3.364,1.328,.362,.022,'ffefd9','Neon')
    for a in (-1,1):
     q.box('Baffle',xx+.248*a,yy+.75,3.354,.022,.371,.03,'d0cabd','Metal')

def south_study(s):
 # UCF lib2.png, southern crop (153, 2200)–(1293, 2990). Fit the
 # staggered round tables between LibTECH, the stair and the art wall.
 import hitt_spaces as kit
 from hitt_program import wall,screen,pier
 for row,(y,xs) in enumerate([(31.639,(-20.37,-14.82,-9.262)),
                             (28.104,(-20.37,-16.456,-12.535,-8.615)),
                             (24.552,(-20.37,-14.82,-9.262)),
                             (21.472,(-12.163,-7.977))]):
  for j,x in enumerate(xs):
   kit.bistro(s,x,y,.671)
   for k in range(4):
    u=polar(k*pi/2+.158*((j+row)%2))
    chair(s,x+1.041*u.real,y+1.041*u.imag,1j*u,'437a8c')
 for x,y in [(-18.48,29.891),(-6.23,29.788),(-5.933,21.64)]:
  pier(s,x,y)
 # West copiers and the pair of scanners along the approach to Print Zone.
 for x,y,r in ((-25.98,25.764,-1j),(-25.98,27.293,-1j),(-9.321,38.188,-1),(-6.372,40.558,-1)):
  q=s.child(x,y,r)
  q.box('Document station',0,0,.068,1.207,.708,.71,'dbdad2',solid=True)
  q.box('Platen',0,0,.797,1.237,.745,.094,ink)
  q.box('Scanner lid',-.187,0,.906,.864,.632,.116,'c3c2bc')
  q.box('Scanner screen',.437,.294,.942,.265,.074,.208,'3b4c54')
  for k in range(3):q.box('Paper drawer',0,.358,.137+k*.197,.98,.024,.029,'65696b')
 def front(t,w,title):
  wall(t,(-w/2,0),(w/2,0),finish='d9d5ca')
  t.box('Service door',0,-.095,.038,1.246,.068,2.374,'865c3d','Wood')
  t.box('Door lite',.31,-.148,1.113,.261,.053,1.048,'445960','Glass')
  t.box('Pull',.448,-.198,1.049,.166,.067,.039,steel,'Metal')
  kit.sign(t,title,0,-.161,2.549,min(w-.17,5.981))
 # The orange office block is staff-only. Its long west elevation is
 # marked Art Wall on the visitor map. Original color studies stand in for
 # the changing exhibition. Do not obstruct the lift landing at y=40.
 wall(s,(2.568,20.319),(2.568,37.103),finish='e7e3db')
 wall(s,(2.568,20.319),(12.733,20.319))
 wall(s,(2.568,37.103),(12.733,37.103))
 front(s.child(7.629,37.223,-1),9.947,'DOCUMENT DELIVERY  /  RESOURCE SHARING')
 wall(s,(12.733,20.319),(12.733,37.103))
 front(s.child(12.843,23.348,1j),3.769,'229')
 front(s.child(12.843,33.172,1j),6.406,'RESOURCE SHARING')
 for j in range(6):
  u=s.child(2.451,21.894+2.491*j,-1j)
  u.box('Art frame',0,0,1.059,1.608,.072,1.352,'65513f','Wood')
  u.box('Mat',0,-.046,1.105,1.519,.032,1.254,'f5efe2')
  colors=[('98775d','c3b890','73504a'),('568088','9dc2b6','25444d'),('d39650','a04833','613c43')][j%3]
  u.box('Sky',0,-.073,1.212,1.311,.024,1.033,colors[0])
  u.rod('Sun',(.287*(-1)**j,-.098,1.938),(.287*(-1)**j,-.118,1.938),.333,colors[1])
  for k in range(8):
   u.box('Silhouette',(k-3.5)*.163,-.098,1.212,.165,.021,.219+.061*((j+k*k)%5),colors[2])
  u.box('Artwork label',.964,0,1.308,.226,.027,.144,'f4f0dd')
  u.box('Gallery washer',0,-.403,3.199,.714,.148,.124,'ede4cd','Neon')
 # The short Games shelves face the café across from 229.
 wall(s,(15.313,25.817),(22.375,25.817))
 for x in (15.313,22.375):wall(s,(x,25.817),(x,32.129))
 wall(s,(15.313,32.129),(22.375,32.129))
 for j in (0,1):front(s.child(15.208,27.421+j*3.137,-1j),3.076,'227' if not j else '224')
 t=s.child(18.836,25.416)
 t.box('Games shelving',0,0,.026,6.778,.484,1.663,'66523c','Wood',solid=True)
 rng=Random(230)
 for j in range(4):
  z=.117+j*.386
  t.box('Game shelf',0,-.051,z,6.827,.571,.047,'b68e68','Wood')
  for k in range(11):
   x=(k-5)*.606
   for h in range(3):
    w=rng.uniform(.377,.551)
    t.box('Tabletop game',x,-.177,z+.053+h*.105,w,.334,.101,rng.choice(['365665','a34738','b1944b','397360','5c415b']))
    t.box('Box title',x,-.354,z+.084+h*.105,w*.617,.016,.032,'f2dbb0')
 kit.sign(t,'GAMES',0,-.107,1.732,3.485)
 # Conference 223 at the NE corner with a west-facing opening. Preserve
 # through access along y=38.8 between the lift and the north corridor.
 wall(s,(19.114,34.068),(29.683,34.068))
 wall(s,(29.683,34.068),(29.683,43.08))
 wall(s,(19.114,43.08),(29.683,43.08))
 wall(s,(19.114,34.068),(19.114,37.203),glass=True)
 wall(s,(19.114,39.341),(19.114,43.08),glass=True)
 kit.sign(s.child(18.975,38.21,-1j),'223   /   CONFERENCE',0,0,2.498,4.103)
 q=s.child(24.469,38.63)
 q.box('Conference table',0,0,.741,4.746,1.503,.079,'af835f','Wood',solid=True)
 for a in (-1,1):
  q.box('Panel',1.772*a,0,.05,.094,1.279,.69,'634937','Wood')
  chair(q,a*2.784,0,1j*a,'424445',True)
  for j in range(5):chair(q,(j-2)*.936,1.109*a,-a,'424445',True)
 screen(q,4.993,0,1.124,2.157,1j)
 screen(q,0,4.286,.949,3.266,-1,True)
 # 230 has a door on the passage opposite 224, not a blind
 # frontage facing the café. Preserve its private interior.
 wall(s,(24.277,20.302),(24.277,32.174))
 wall(s,(24.277,20.302),(30.18,20.302))
 wall(s,(24.277,32.174),(30.18,32.174))
 t=s.child(24.163,29.138,1j)
 t.box('Service frame',0,0,.034,1.522,.129,2.432,'3b3d3d','Metal')
 t.box('Service door',0,-.077,.038,1.262,.078,2.314,'896446','Wood')
 t.box('Door lite',.332,-.117,1.118,.234,.031,.971,'466473','Glass')
 t.box('Lever',.481,-.169,1.099,.171,.077,.043,'b9b7a9','Metal')
 kit.sign(t,'230',0,-.159,2.523,1.588)
 bench(s.child(23.79,22.995,-1j),3,False)
 for x in (15.021,19.211):
  kit.bistro(s,x,21.922,.601)
  for d in (-1,1):chair(s,x+d*.991,21.922,1j*d,'467786')
