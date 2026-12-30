"""Burnett interior registered to the 2009 symposium program p.18.
Use the 2025-30 strategic plan for current uses. See references/honors-rooms.json.
Metres east/north above the finished floor. Office fronts mark private space.
"""
from commons_geometry import Site,polar,xy
from math import pi
from union_space import broadleaf
from union_dining import chair as seminar_chair

cream='e8dece'; wood='96643e'; dark='353638';trim='68513e'
metal='767977';gold='ceaa64';maple='d1aa7e'
left=-214.22
bay=7.765
end=left+6*bay
front=31.917
return_y=33.64

def wall(s,a,b,tone=cream):
 v=b-a
 t=s.child(*xy((a+b)/2),v)
 t.box('Honors partition',0,0,0,abs(v)+.021,.146,3.821,tone,solid=True)
 t.box('Rubber base',0,0,.023,abs(v)+.024,.172,.134,'665950')
 t.box('Wall head',0,0,3.456,abs(v)+.026,.174,.069,'c1b8aa')

def portal(s,x,y,w,axis=1):
 t=s.child(x,y,axis)
 t.box('Door head',0,0,2.452,w+.09,.156,1.374,cream,solid=True)
 for k in (-1,1):
  t.box('Oak jamb',k*w/2,0,0,.089,.212,2.479,trim,'Wood')
 t.box('Oak lintel',0,0,2.392,w+.094,.218,.094,trim,'Wood')
 t.box('Saddle',0,0,.003,w,.182,.019,'a89e88','Metal')

def plaque(t,x,y,title,w=.78,z=1.388,h=.326):
 t.box('Room plaque',x,y,z,w,.058,h,'353434','Metal')
 t.box('Brass key',x-w*.44,y-.038,z+.022,.034,.019,h-.044,gold,'Metal')
 t.label('Room name',title,x+.027,y-.054,z+.061,w-.137,h-.122,'f8efd7',face='Back')

def closed(t,x,y,name=None):
 t.box('Office frame',x,y,.014,1.282,.089,2.39,trim,'Wood')
 t.box('Office door',x,y-.053,.033,1.116,.045,2.296,wood,'Wood')
 t.box('Vision frame',x+.291,y-.086,1.084,.276,.043,.984,trim,'Wood')
 t.box('Vision panel',x+.291,y-.11,1.121,.22,.026,.903,'495553','Glass')
 t.box('Kick plate',x,y-.086,.052,1.081,.02,.202,'918b78','Metal')
 t.box('Lockset',x+.442,y-.082,.898,.104,.059,.293,metal,'Metal')
 t.box('Handle',x+.376,y-.141,1.016,.203,.087,.036,'b4b4ad','Metal')
 if name:plaque(t,x-.998,y-.022,name,.657)

def light(s,x,y,axis=1,lit=True):
 t=s.child(x,y,axis)
 t.box('Troffer',0,0,3.675,1.432,.646,.098,'bdbbb2','Metal')
 o=t.box('Diffuser',0,0,3.662,1.349,.561,.021,'fff6e6','Neon')
 if lit:o['Children']=[dict(ClassName='PointLight',Name='Interior fill',Properties=dict(Range=20,Brightness=.59,Color=[1,.962,.898]))]

def board(t,x,y,w=3.16):
 t.box('Whiteboard surround',x,y,.849,w,.063,1.396,metal,'Metal')
 t.box('Dry erase',x,y-.042,.89,w-.076,.028,1.318,'ebece5','SmoothPlastic')
 t.box('Marker tray',x,y-.089,.833,w,.151,.041,metal,'Metal')
 for j,c in enumerate(('3f6379','9f463e','2f3638')):
  t.box('Marker',x-.199+j*.153,y-.116,.877,.127,.022,.022,c)

def desk(t,x,y,w,d=.641,col=maple):
 t.box('Seminar top',x,y,.728,w,d,.048,col,'Wood',solid=True)
 t.box('Table edge',x,y,.698,w-.012,d-.012,.031,dark)
 for f in [-1,1]:
  a=x+f*(w/2-.135)
  t.box('T leg',a,y,.064,.073,.103,.64,'595956','Metal')
  t.box('Glide',a,y,.025,.081,d-.049,.061,'484948','Metal')

def multimedia(t,n):
 # UCF 25095001 p.1. The front wall is beside the recessed entrance.
 # Mirror the equipment for paired entries. Five six-place clusters retain
 # the faculty guide capacity while leaving the entrance and middle clear.
 d=-1 if n%2 else 1
 for x,y in [(-1.888,3.337),(1.888,3.337),(-1.888,5.846),(1.888,5.846),(-d*1.888,8.21)]:
  for k in (-1,1):
   u=t.child(x,y+k*.308)
   u.box('Seminar top',0,0,.729,1.714,.608,.031,'898888','SmoothPlastic',solid=True)
   u.box('Laminate edge',0,0,.701,1.731,.614,.032,'2a2929')
   for a in (-1,1):
    u.box('Folding leg',a*.726,0,.071,.054,.067,.638,dark,'Metal')
    u.box('T foot',a*.726,0,.034,.058,.531,.057,dark,'Metal')
    task_seat(t,x+a*.414,y+k*.908,-k,'Honors classroom seat')
   task_seat(t,x+1.168*k,y,1j*k,'Honors classroom seat')
 # Narrow wood chair rail, framed art, rear writing surface and low base.
 for k in (-1,1):
  u=t.child(3.773*k,5.594,-1j*k)
  u.box('Chair rail',0,0,.847,7.528,.063,.139,'b07038','Wood')
  if k==d:
   board(u,-k*1.711,-.077,3.051)
  else:
   for j in range(4):
    x=-2.948+j*1.783
    u.box('Art frame',x,-.041,1.494,.781,.061,.639,'82512e','Wood')
    u.box('Mat',x,-.082,1.527,.709,.024,.568,'f4efe4')
    u.box('Campus print',x,-.104,1.646,.453,.019,.329,['9badb1','c7aa80','b0a897','89999c'][j])
    for a in (-1,0,1):
     u.box('Print detail',x+a*.118,-.118,1.672,.102,.015,.082+.052*((a+j)%3),['797758','985f46','595859'][a+1])
 v=t.child(-d*1.286,.132,-1)
 for k in (-1,1):board(v,k*1.214,0,1.894)
 # The wheeled display parks against the short return by the entry.
 cart=t.child(d*2.887,1.941,polar(-d*.145))
 cart.box('Mobile display',0,0,1.031,1.438,.094,.854,'242528',solid=True)
 cart.box('AV glass',0,.061,1.074,1.365,.031,.769,'383d41','Glass',Reflectance=.081)
 cart.box('Camera',0,.048,1.885,.176,.062,.077,dark)
 cart.box('Cart shelf',0,0,.796,1.186,.413,.046,dark,'Metal')
 for k in (-1,1):
  cart.box('Screen support',k*.421,0,.098,.066,.061,1.076,dark,'Metal')
  cart.box('Cart base',k*.421,0,.091,.074,.63,.064,dark,'Metal')
  for j in (-1,1):cart.ball('Wheel',k*.421,j*.265,.069,.081,.099,.098,dark,'SmoothPlastic')
 lectern=t.child(-d*2.741,1.274)
 lectern.box('Lectern',0,0,.024,1.454,.612,.857,'50362a','Wood',solid=True)
 lectern.box('Lectern top',0,0,.868,1.568,.743,.063,'372922','Wood')
 lectern.box('Monitor foot',0,0,.935,.36,.262,.036,dark)
 lectern.box('Display post',0,0,.965,.071,.081,.172,dark)
 lectern.box('Console',0,.031,1.074,.537,.072,.32,'222322')
 t.box('Projector bracket',0,5.751,3.336,.087,.082,.441,metal,'Metal')
 t.box('Projector',0,5.751,3.187,.454,.332,.171,'dfdfdc','SmoothPlastic')
 t.rod('Lens',(.095,5.589,3.263),(.095,5.537,3.263),.086,dark)
 t.box('Open leaf',d*1.697,.151,.024,1.129,.061,2.326,wood,'Wood')
 t.box('Vision panel',d*1.348,.19,1.018,.244,.027,1.09,'425153','Glass')

def silent(t):
 # Current BHC 126 use supersedes the teaching arrangement on the old plan.
 # Exact desk layout unconfirmed. Quiet perimeter seating keeps the middle open.
 for side in [-1,1]:
  u=t.child(side*3.331,5.82,1j*side)
  desk(u,0,0,5.671,.808,'baa789')
  for j in range(5):
   x=(j-2)*1.103
   seminar_chair(u,x,.621,-1,'505b5a','Honors quiet seat')
   u.box('Power',x,-.291,.779,.214,.078,.049,dark)
   if j<4:u.box('Study screen',x+.552,0,.772,.046,.784,.546,'717d7b','Fabric')
 for y in (3.688,6.987):
  desk(t,0,y,2.789,1.339)
  for x in (-.695,.695):
   for k in [-1,1]:seminar_chair(t,x,y+k*.964,-k,'57565a','Honors quiet seat')
  t.box('Privacy rail',0,y,.779,2.733,.054,.427,'798785','Fabric')
 plaque(t,-1.138,.119,'SILENT STUDY',1.68,1.41,.437)

def classrooms(s):
 # 6 equal bays grouped in pairs. Each pair opens off a common recessed
 # vestibule, avoiding door swings across the continuous garden-side aisle.
 for j in range(7):
  x=left+j*bay
  wall(s,complex(x,return_y if j%2 else front),complex(x,41.405))
 for i in range(6):
  x=left+(i+.5)*bay
  n=126+i
  t=s.child(x,front)
  direction=1 if i%2==0 else -1
  a=direction*(bay/2-1.623)
  wall(t,complex(-direction*bay/2,0),complex(a,0))
  portal(t,a,.862,1.673,1j)
  plaque(t,a-.537*direction,-.116,str(n),.759,1.498,.443)
  t.box('Classroom carpet',0,4.758,.001,bay-.136,9.446,.018,'8d806b' if i else '7a7e7d','Fabric')
  # Keep the teaching wall clear of the exterior glass and mullions.
  t.box('Teaching wall',0,9.441,.022,bay-.14,.093,3.788,'e6e3d8')
  if i:multimedia(t,n)
  else:silent(t)
  for dx in (-1.889,1.889):
   for y in (2.082,5.097,8.028):light(t,dx,y,1j,y!=5.097)
  if i%2==0:
   wall(t,complex(a,1.723),complex(a+3.246,1.723))
   t.box('Entry recess',bay/2,.835,.019,3.17,1.712,.018,'d0bda2','Marble')
   t.box('Recess light',bay/2,.832,3.489,1.375,.33,.099,'fff6e7','Neon')
   # Classroom numbers read from the corridor on both sides of the recess.
   for side in (-1,1):
    plaque(t,bay/2+side*.911,1.603,('‹   '+str(n)) if side<0 else str(n+1)+'   ›',1.088,1.72,.372)
  if i==0:plaque(t,-1.05,-.114,'SILENT STUDY',1.992)
  else:
   # Pinboards in the blank runs of wall. Printed notices are illustrative.
   cx=-direction*.668
   t.box('Pinboard frame',cx,-.105,1.038,2.066,.081,1.121,trim,'Wood')
   t.box('Cork',cx,-.16,1.084,1.977,.046,1.03,'aa825f','Fabric')
   for j,c in enumerate(['e6d6af','678791','f5f0de','e6b967']):
    u=t.child(cx-.721+.472*j,-.192)
    z=1.248+.067*((i+j)%3)
    u.box('Campus notice',0,0,z,.397,.019,.576,c)
    for k in range(3):u.box('Print',0,-.014,z+.14+k*.084,.296-.041*k,.015,.02,'635246')
    u.label('Event',('UCF','HONORS','BHC','UCF')[(i+j)%4],0,-.034,z+.416,.353,.09,'342c2b',face='Back')
 wall(s,complex(end,front),complex(-165.422,front))
 wall(s,complex(end,36.21),complex(-165.422,36.21))
 for j in range(12):
  x=-216.693+j*4.328
  light(s,x,30.66)
  s.box('Floor joint',x,30.684,.003,.024,2.31,.017,'ab9c88')
 for y in (29.671,31.592):
  s.box('Hall border',-191.471,y,.003,51.58,.102,.018,'a77450','Marble')

def task_seat(s,x,y,axis=1,name='Learning Lab seat'):
 # IMG_1918: black chair with a slotted back, center post and rolling base.
 u=s.child(x,y,axis)
 u.box(name,0,0,.436,.478,.452,.073,'363636','Fabric',solid=True,cls='Seat',CanTouch=name=='Learning Lab seat')
 u.cylinder('Swivel post',0,0,.099,.063,.34,'48494a')
 for k in range(5):
  v=.288*polar(k*2*pi/5)
  u.rod('Caster arm',(0,0,.128),(*xy(v),.065),.041,dark)
  if name=='Learning Lab seat':u.ball('Caster',*xy(v),.053,.077,.068,.087,dark,'SmoothPlastic')
 for side in (-1,1):
  u.rod('Chair back support',(side*.217,-.17,.444),(side*.213,-.29,.989),.037,dark)
 for i in range(6):
  u.box('Mesh rib',0,-.192-.018*i,.565+i*.071,.454,.041,.054,'464747','SmoothPlastic')

def station(t,x,i):
 # Desktops alternate between black PC cases and silver all-in-ones.
 pc=i%4!=2
 shade='28282a' if pc else 'c6c6c3'
 t.box('Monitor base',x,0,.779,.304,.217,.024,shade,'Metal')
 t.box('Display neck',x,0,.801,.067,.061,.182,shade,'Metal')
 t.box('Monitor',x,.044,.932,.591,.047,.369,shade)
 t.box('LCD',x,.078,.964,.55,.021,.318,'253e58' if i%3 else '335893','SmoothPlastic')
 t.box('Keyboard',x,.272,.777,.432,.161,.028,dark)
 t.ball('Mouse',x-.299,.264,.804,.068,.116,.044,dark,'SmoothPlastic')
 if pc:
  t.box('PC',x+.389,0,.046,.189,.437,.499,dark,'Metal')
  t.box('Vent',x+.39,.22,.089,.149,.028,.262,'454849','Metal')
 task_seat(t,x,.789,-1)

def lab(s):
 # West bay between the existing glazing and the Reading Room passage.
 t=s.child(-243.13,32.739)
 b=t.box
 wall(t,12.994+0j,12.994+2.512j)
 wall(t,12.994+4.24j,12.994+8.61j)
 portal(t,12.994,3.376,1.728,1j)
 plaque(t.child(13.083,2.089,1j),0,0,'121',.653)
 b('Lab carpet',6.444,4.209,.002,12.846,8.36,.021,'a39f95','Fabric')
 # Painted lining on the blind lab walls, below the brick parapet. The
 # south glazed bays remain open to the court.
 b('Lab lining',6.473,8.445,.022,12.988,.104,3.777,'e6e1d7')
 b('Lab lining',.026,4.246,.023,.086,8.463,3.769,'e6e1d7')
 for y in (2.836,6.209):light(t,8.09,y,1j)
 # Desk-height windows are left unobstructed. The taller media panels
 # belong on the solid return opposite them.
 for side in (0,1):
  row=t.child(6.363,.603 if side==0 else 7.977,1 if side==0 else -1)
  for i in range(3):
   desk(row,-3.042+i*3.042,0,3.035,.831,'868079')
  for j in range(9):station(row,(j-4)*1.012,j+side)
  if side:
   for x in (-2.752,2.856):
    row.box('Media casing',x,-.387,1.893,1.646,.122,.942,'282827')
    row.box('Media glass',x,-.319,1.94,1.556,.018,.849,'222d33','Glass')
   for x in (-3.66,-1.76,.621,1.61,3.871):
    row.box('Lab notice',x,-.376,1.507,.226,.021,.306,'f8f5ea')
    for k in range(3):row.box('Notice line',x,-.356,1.563+.062*k,.17,.015,.022,'59636a')
 for i in (0,1):
  u=t.child(3.339+4.156*i,4.19)
  desk(u,0,0,2.745,1.36,'af9a81')
  for a in (-.709,.709):
   for k in (-1,1):task_seat(u,a,k*.988,-k)
 board(t.child(12.858,6.201,-1j),0,0,2.74)
 # Monitor desk faces the door. Egress aisle remains clear at the right.
 v=t.child(10.393,4.403,-1j)
 desk(v,0,0,1.92,.844,'a59382')
 v.box('Help desk panel',0,.341,.061,1.878,.083,.661,'63605a','Wood')
 v.label('Lab desk','LEARNING LAB',0,.418,.341,1.49,.189)
 v.box('Terminal',0,0,.947,.569,.059,.329,dark)
 v.box('Display neck',0,0,.777,.136,.091,.209,dark)
 task_seat(v,0,-.812)
 # Three printer housings in the far corner, wide format roll, 3D printer.
 for i in range(3):
  q=t.child(.574,6.143+.743*i,-1j)
  q.box('Printer cabinet',0,0,.045,.671,.764,.734,'d8d8d5',solid=True)
  for k in range(3):
   q.box('Paper drawer',0,.389,.087+.184*k,.632,.021,.166,'e7e6e1')
   q.box('Pull',0,.405,.194+.184*k,.313,.026,.034,metal)
  q.box('Output',0,.164,.776,.61,.387,.131,dark)
  q.box('Printer lid',0,0,.911,.679,.738,.107,'ededeb')
  q.box('Controls',-.177,.352,.986,.196,.086,.11,dark)
  q.label('Printer mode','Color' if i==1 else 'B & W',.134,.404,.921,.266,.084,'35527a')
 u=t.child(.594,4.278,-1j)
 for x in (-.627,.627):u.box('Plotter leg',x,0,.042,.076,.487,.945,metal,'Metal')
 u.box('Wide format printer',0,0,.891,1.592,.622,.412,'434243','Metal',solid=True)
 u.box('Output slot',0,.289,1.034,1.172,.069,.154,'1e1e1c')
 u.rod('Poster',(0,.347,1.067),(0,.552,.422),.029,'f3f0e5','SmoothPlastic',False,1.013)
 u.rod('Roll',(-.522,.52,.412),(.522,.52,.412),.092,'dedcce')
 u=t.child(.612,2.294,-1j)
 desk(u,0,0,1.548,.854)
 u.box('Print bed',0,0,.831,.568,.517,.062,dark,'Metal')
 for x in (-.295,.295):u.cylinder('Guide',x,0,.778,.034,.676,metal)
 u.box('Extruder bar',0,0,1.145,.664,.061,.061,metal,'Metal')
 u.box('Print head',.093,0,1.049,.124,.14,.176,dark)
 u.box('Frame top',0,0,1.431,.676,.078,.066,dark)
 u.cylinder('PLA sample',.093,0,.899,.151,.104,'74b9ae','SmoothPlastic')
 for x in (1.96,5.986,10.45):
  for y in (2.19,6.06):light(t,x,y)

def reading(s):
 # Semicircular north bay (122) and central access, not an isolated room
 # on the long east arcade. Collaboration groups are an interpretation.
 from hitt_spaces import club,bistro
 t=s.child(-225.147,41.378)
 wall(t,-4.97+0j,-1.263+0j)
 wall(t,1.263+0j,7.101+0j)
 portal(t,0,0,2.526)
 plaque(t,0,-.14,'122    READING ROOM',2.581,2.683,.383)
 for side in (-1,1):
  for y in (1.752,4.68):
   x=side*(4.167 if y<2 else 3.265)
   t.cylinder('Lounge carpet',x,y,.001,2.78,.03,'85776c','Fabric')
   bistro(t,x,y,.501)
   for k in range(3):
    v=polar((2*k/3+.32)*pi)*side
    club(t,x+1.023*v.real,y+1.023*v.imag,1j*v,'586362' if k==0 else '957048','Reading room seat',True)
   light(t,x,y)
  broadleaf(t,side*5.843,3.21,.025,.343,1.624,'927155',58+side)
 desk(t,0,6.713,2.782,1.237)
 for x in (-.611,.611):
  for side in [-1,1]:seminar_chair(t,x,6.713+.93*side,-side,'495e5c','Reading room seat')
 light(t,0,6.16)
 # Two small support enclosures along the passage to the lab.
 for y,h in [(32.695,2.45),(36.99,4.39)]:
  x=-230.144;X=-226.885
  for a,b in [(complex(x,y),complex(X,y)),(complex(X,y),complex(X,y+h)),(complex(X,y+h),complex(x,y+h))]:wall(s,a,b)
  closed(s.child(X+.104,y+h/2,1j),0,0)
 # Restrooms directly east of passage. Only their fronts are public.
 for x in (-223.374,-218.841):
  wall(s,complex(x,front),complex(x,41.39))
 for y in (front,36.589):
  wall(s,complex(-223.374,y),complex(-218.841,y))
 wall(s,complex(-218.841,front),complex(left,front))
 for y in (34.24,38.822):
  closed(s.child(-223.467,y,-1j),0,0,'WC')
 closed(s,-216.571,front-.099)
 for y in (33.949,38.895):light(s,-225.161,y,1j)
 plaque(s,-220.967,front-.107,'‹    121    /    122',2.582,1.548,.411)
 plaque(s,-218.324,front-.109,'126 – 131   ›',2.218,2.588,.378)

def advising(t):
 # BHC strategic plan p.16: a long dark wood table with lime shell
 # chairs, a laptop, and the freestanding drop-in advising placard.
 # This movable setup is in the public meeting area. Its location is
 # illustrative because the photograph gives no office number.
 u=t.child(0,-7.96)
 desk(u,0,0,4.412,1.378,'55463d')
 for side in (-1,1):
  for i in range(4):
   x=(i-1.5)*.923
   seminar_chair(u,x,side*1.084,-side,'8eb445','Honors advising chair')
   c=u.child(x,side*1.084,-side)
   for d in (-1,1):
    c.rod('Chair arm',(d*.23,-.229,.533),(d*.293,-.197,.683),.049,'678a31')
    c.rod('Armrest',(d*.293,-.201,.683),(d*.277,.127,.682),.054,'87aa39')
  seminar_chair(u,side*2.641,0,1j*side,'8eb445','Honors advising chair')
  light(t,side*1.774,-7.835)
 for i in range(6):
  u.box('Wood grain',0,-.566+i*.224,.773,4.383,.198,.016,
        ['69594c','67594e','635548','6a5848','5b4e42','645247'][i],'Wood')
 h=u.child(.37,0,-1)
 h.box('Laptop base',0,0,.791,.339,.241,.024,'575a5e','Metal')
 h.box('Keyboard',0,-.015,.811,.291,.114,.016,'303337')
 h.rod('Laptop lid',(0,.112,.811),(0,.182,1.036),.023,'666862','Metal',False,.339)
 h.rod('Laptop screen',(0,.091,.816),(0,.162,1.023),.017,'293849','Glass',False,.311)
 u.box('Acrylic stand',0,.431,.796,.476,.177,.034,'b9c8c8','Glass',Transparency=.48)
 u.box('Placard',0,.442,.83,.429,.029,.331,'20252a')
 for side in (-1,1):
  u.box('Acrylic edge',side*.223,.441,.817,.018,.053,.352,'b3bdc2','Glass')
 for j,(text,color) in enumerate([('HONORS','efcd63'),('DROP-IN ADVISING','f9f6ef'),('BURNETT HONORS COLLEGE','b2cad0')]):
  u.label('Advising placard',text,0,.468,1.072-j*.093,.392,.066,color,face='Front')
 # Keep the middle of the approach clear and fit the two office
 # partitions from the old symposium plan to the present building shell.
 for side in (-1,1):
  wall(t,complex(side*5.711,-3.496),complex(side*5.711,0))
  wall(t,complex(side*2.107,0),complex(side*5.711,0))
  # A visitor alcove is visible through each open portal. Furnishings
  # are drawn from the campus advising photo, without staff assignments.
  q=t.child(side*3.914,-1.743,-1j*side)
  desk(q,0,.664,1.795,.709,'66594f')
  seminar_chair(q,0,1.328,-1,'50616a','Advising desk chair')
  seminar_chair(q,.612,-.132,1,'8eb445','Advising visitor chair')
  q.box('Monitor base',0,.719,.774,.326,.242,.027,'363a41','Metal')
  q.box('Monitor neck',0,.719,.797,.063,.069,.261,'363a41','Metal')
  q.box('Display',0,.719,1.006,.683,.08,.434,'282f39')
  q.box('Screen',0,.771,1.037,.634,.022,.374,'3c5866','Glass')
  q.box('Keyboard',0,.986,.78,.426,.153,.028,'353840')
  q.box('Carpet',0,0,.021,3.292,3.453,.019,'747269','Fabric')
  light(q,0,.1)
  plaque(t.child(side*2.01,-.573,1j*side),0,0,'OFFICE',.754)

def administration(s):
 # Short transverse hall and paired office rows per p.18. Keep office
 # assignments unnumbered where a present-day occupant cannot be confirmed.
 t=s.child(-225.176,14.378)
 for x in (-5.697,5.724):
  wall(t,complex(x,-.028),complex(x,3.892))
 for a,b in [(-5.697,-2.107),(2.107,5.724)]:
  wall(t,complex(a,3.892),complex(b,3.892))
  wall(t,complex(a,0),complex(b,0))
 for x in (-2.107,2.107):
  wall(t,complex(x,0),complex(x,3.892))
 for x in (-6.746,-3.901,3.788,7.398,10.887,14.602):
  a=-8.672 if x<0 else 5.721
  if x in (-6.746,7.398):wall(t,complex(a,3.892),complex(-5.697 if x<0 else 16.738,3.892))
  closed(t.child(x,3.998,-1),0,0)
 # West return and east offices around the garden corner.
 wall(t,-4.984+3.892j,-4.984+11.302j)
 wall(t,-8.652+11.302j,-4.984+11.302j)
 for y in (5.673,9.294):closed(t.child(-4.876,y,1j),0,0)
 wall(t,5.85+6.765j,5.85+9.104j)
 wall(t,5.85+6.765j,12.221+6.765j)
 wall(t,12.221+3.892j,12.221+8.095j)
 wall(t,5.85+9.104j,10.44+8.423j)
 closed(t.child(8.715,6.665),0,0)
 # The two chambers beside the passage already have doors at -3.901 and 3.788.
 # Paired offices open off the passage to the southern meeting area.
 for d in (-1,1):
  wall(t,complex(d*2.107,0),complex(d*2.107,-.915))
  wall(t,complex(d*2.107,-2.53),complex(d*2.107,-3.496))
  portal(t,d*2.107,-1.723,1.615,1j*d)
  wall(t,complex(d*5.731,-3.496),complex(d*.766,-3.496))
  plaque(t.child(d*1.633,-3.393,-1),0,0,'OFFICE',.921)
 portal(t,0,-3.496,1.532)
 for x,y in ((-1.971,7.667),(2.941,5.317),(2.124,10.404),(0,-1.341),(0,4.912),(0,9.452),(-1.963,14.513),(4.59,14.231),(9.12,5.415)):
  light(t,x,y)
 advising(t)
 # Wall-mounted directory avoids the former freestanding desk across the hall.
 h=t.child(-4.831,7.41,1j)
 h.box('Directory',0,0,1.013,1.724,.101,1.336,'453834','Wood')
 for j,line in enumerate(['BURNETT HONORS COLLEGE','Honors Research    107','Learning Lab    121','Reading Room    122','Silent Study    126','Classrooms    127 – 131']):
  h.label('Directory',line,0,-.077,2.112-j*.196,1.474,.12,gold if not j else 'f9f4e2',face='Back')
 for x,y in [(-4.32,10.992),(5.143,8.046)]:broadleaf(t,x,y,.023,.303,1.478,'ae9276',int(x*11))

def build(put,parts,fill,g):
 fill(g,4,.21,'ece9de','Concrete',.32)
 s=Site(put,parts,0j,1,.15)
 classrooms(s)
 reading(s)
 lab(s)
 administration(s)
