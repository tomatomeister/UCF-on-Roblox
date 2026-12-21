"""Addition Financial Arena. Visitor routes, entry hall and concourse.

The public entrance diagram fixes the southeastern route. The two lifts,
stair runs and the service points follow the visitor maps at section scale.
Room dimensions and finishes are photo estimates.
"""
from math import ceil
import shapely as S
from shapely.affinity import translate
from commons_geometry import Site,xy
from arena_bowl import floor_z,level,rail_segment,perimeter,rim,basis,portals,extra,cut_rows,offset,face,portal_half
from arena_rig import lamp,wash
import knights_plaza as plaza
import arena_shell
from arena_concessions import booth as counter,eastreturn
import details
sand='c7ad8c'
ivory='ede3d1'
tile='d6cec2'
dark='25292c'
trim='aaa8a0'
bronze='947552'
amber='dca753'
light='ffefce'
h=level-floor_z
stairx=(-17.336,15.56)
entrance_z=14.554
stair_start=-73.49
run=.323
pause=1.985
stair_top=stair_start+40*run+pause
width=3.784
deckedge=-65.219
liftx=(-6.424,6.407)
lifty=-62.365

def plaque(s,x,y,z,w,text,back=False,ht=.718):
 s.box('Arena wayfinding',x,y,z,w,.117,ht,'252629','Metal')
 s.box('Guide accent',x,y,z,w,.148,.046,'c89c50','Metal')
 s.label('Visitor sign',text,x,y+(.077 if back else -.077),z+.073,w-.355,ht-.119,'fbf3dd',face='Front' if back else 'Back')
def suspend(s,x,y,z,w,a,b=None,ceiling=6.536):
 plaque(s,x,y,z,w,a)
 if b:s.label('Return sign',b,x,y+.077,z+.074,w-.355,.595,'faf3dc')
 for d in [-1,1]:
  if ceiling-z-.661>.019:s.cylinder('Sign wire',x+(w/2-.278)*d,y,z+.661,.038,ceiling-z-.661,dark)
def strip(s,x,y,z,w=1.922,power=.593):
 s.box('Recess',x,y,z+.026,w+.122,.374,.061,'5d574f','Metal')
 e=s.box('House light',x,y,z,w,.219,.054,'fff3da','Neon',CastShadow=False)
 if power:lamp(e,power,32,(1,.936,.857))
def pendants(s,x,y,z,w,power,soffit):
 strip(s,x,y,z,w,power)
 for dx in [-.377*w,.377*w]:
  s.cylinder('Strip support',x+dx,y,z+.065,.028,soffit-z-.063,trim)
def column(s,x,y,z,high,r=.407):
 s.cylinder('Arena column',x,y,z,2*r,high,'e1d7c6','Concrete',solid=True)
 s.cylinder('Column foot',x,y,z,2*r+.103,.371,'645d53','Metal',solid=True)
 for b in [.388,.464,high-.356,high-.215]:
  s.cylinder('Column trim',x,y,z+b,2*r+.069,.063,'aca69b','Metal')
def tilegrid(t,x,y,w,d,step,z=floor_z):
 # Narrow grouted joints are decorative and stay below the door rails.
 for a,k in [(1,w),(1j,d)]:
  n=round(k/step)
  for j in range(n+1):
   p=complex(x,y)+a*k*(j/n-.5)
   t.box('Tile grout',*xy(p),z-.014,.016,d if a==1 else w,.018,'ab9e8c','SmoothPlastic',axis=a,CastShadow=False)
def front(s):
 # Sightlines through the glazing are open all the way up to the gallery.
 p=Site(s.put,s.parts,plaza.O,plaza.U)
 for x in [-16.089,-9.33,-3.76,1.648,5.92,10.273,15.351,21.943,29.28,36.193]:
  y=30.621 if x<-3 else 29.076
  column(p,x,y,floor_z,entrance_z,.384)
 for x in [-.616,3.742,8.093,12.381,18.749]:
  t=p.child(x,28.449-.017*(x-8))
  t.box('Rubber mat',0,.147,.147,2.871,2.065,.026,'383736','Fabric')
  for j in [-1,1]:
   t.box('Entrance guard',j*1.374,.151,.167,.039,1.932,.016,'908b7c','Metal')
 tilegrid(p,9.24,33.681,54.126,7.361,1.061)
 plaque(p,8.949,29.528,2.994,21.612,'T H A N K   Y O U   F O R   S U P P O R T I N G      U C F   B A S K E T B A L L',True,.852)
 for x in [-13.411,-3.805,5.822,15.44,25.065,34.679]:
  p.box('Lobby joist',x,33.692,13.831,.221,9.631,.562,'bfb8ad','Metal')
  p.cylinder('Luminaire wire',x,34.61,8.963,.037,5.103,'787269')
  p.cylinder('Drum shade',x,34.61,8.951,.974,.414,'b1a589','Metal')
  f=p.cylinder('Suspended lamp',x,34.61,8.901,.838,.088,'f9ecd1','Neon')
  lamp(f,1.221,46)
 for x in [-23.465,-12.312,-1.241,9.012,19.861]:
  wash(s,x,-72.644,4.888,.749,29)
 # Keep the masked side volume behind the ticket windows separate.
 for x,y,len1 in [(-30.347,-67.236,29.885),(25.753,-64.017,20.004)]:
  s.box('Lobby return',x,y,.062,.253,len1,14.643,sand,solid=True)
  for z in [.462,2.843,6.746,9.913,13.22]:
   s.box('Lobby band',x,y,z,.304,len1,.094,'9a7e5c')
 for side in [-1,1]:
  for j in range(3):
   t=s.child(-30.108 if side<0 else 25.54,-72.143+j*3.019,side*1j)
   t.box('Exhibit case',0,0,.881,1.131,.139,1.818,trim,'Metal')
   t.box('Poster',0,.084,.943,1.011,.041,1.701,'2a2d33','SmoothPlastic')
   t.label('Exhibit','UCF',0,.122,1.719,.97,.652,'d4ac60')
   t.label('Event type',['KNIGHTS','ORLANDO','ARENA'][j],0,.122,1.288,.96,.344,'ede4d1')
 # Counter on the east side of the lobby, with a lowered end.
 counter(s.child(23.792,-66.512,-1j,floor_z),'GUEST SERVICES',5.336,True)

def slab(s,x,X,y,Y,z=level,color='c5b59d'):
 assert X>x and Y>y
 s.box('Concourse floor',(x+X)/2,(y+Y)/2,z-.257,X-x,Y-y,.257,color,'Marble',solid=True)
west=-48.28
east=43.079
north=34.537
south=-51.958
def floor_shape():
 # A broad rectangular slab on either side of the arena would extend out
 # over the lower rows. Trim all eight sides against the cross aisle.
 octagon=S.Polygon([xy(p) for p in perimeter(rim-.007)])
 suites=S.box(20.3,-21.459,34.028,21.459)
 plate=S.box(west,south,east,north).difference(octagon.union(suites))
 assert plate.intersection(S.Polygon([xy(p) for p in perimeter(rim-.01)])).area<.001
 return plate
def deck(s,fill):
 slab(s,-24.536,24.282,stair_top,south)
 last=-24.536
 for x in stairx:
  a=x-width/2-.12;b=x+width/2+.12
  slab(s,last,a,deckedge,stair_top)
  rail_segment(s,last+.073,a-.103,deckedge+.121,level)
  s.box('Balcony reveal',(last+a)/2,deckedge,level-.792,a-last,.217,.797,'ac865c','Metal')
  s.box('Fascia rim',(last+a)/2,deckedge-.139,level-.205,a-last,.098,.135,'e3d1a4','Metal')
  last=b
 slab(s,last,24.282,deckedge,stair_top)
 rail_segment(s,last+.087,24.194,deckedge+.121,level)
 s.box('Balcony reveal',(last+24.282)/2,deckedge,level-.796,24.282-last,.217,.801,'ac865c','Metal')
 for x in [-24.416,24.132]:
  rail_segment(s.child(x,deckedge,1j),.091,6.481,0,level)
 # Preserve small chamfers bordering the two-storey club.
 i=len(s.parts)
 plate=floor_shape()
 fill(arena_shell.trans(translate(plate,*xy(offset))),level-.006,.251,'c5b59d','Marble',.001)
 for part in s.parts[i:]:part['Name']='Concourse floor'
 # The open gallery above the lobby has a view over the lower level.
 for x in [-24.416,24.132]:
  rail_segment(s.child(x,stair_top,1j),0,south-stair_top+.181,0,level)
 for a,b in [(-48.201,-24.416),(24.132,43.041)]:
  rail_segment(s,a,b,south+.119,level)
  s.box('Gallery fascia',(a+b)/2,south,level-.687,b-a,.153,.691,'a58362','Metal')
 for x in [-6.818,6.818]:
  s.box('Portal ceiling',x,-43.796,level+2.512,2.729,2.358,.122,'827c71')
 for i,pairs in portals.items():
  for x in pairs:
   q,_=basis(s,i,rim+extra*cut_rows+.066)
   t=q.child(x,0)
   pair=('202  /  203' if x<0 else '201  /  202') if i==0 else ('208  /  209' if x<0 else '207  /  208')
   plaque(t,0,-.107,level+2.496,3.213,pair)
   for side in [-1,1]:
    t.box('Portal strip',side*1.278,1.807,level,.058,3.682,.052,'edc575','Neon')
   wash(t,0,-.45,level+2.024,.531,19)
 # Ceiling and integrated light strips in the entrance gallery.
 for n,x in enumerate([-20.755,-12.59,-4.458,3.826,11.936,20.216]):
  for j,y in enumerate([-60.724,-54.663,-48.445,-42.851]):
   if j==0 and min(abs(x-i) for i in stairx)<3.2:continue
   strip(s,x,y,level-.321,3.825,.938)
 for y in [-55.583,-47.321,-40.067]:
  for x in [-21.155,-10.75,10.719,21.172]:column(s,x,y,floor_z,h-.24)
 s.box('Concourse canopy',0,-56.655,14.306,48.938,12.085,.192,'dfd3c2','Concrete')
 for x in [-21.02,-9.161,0,8.397,20.996]:
  strip(s,x,-54.422,14.237,3.524,.884)
  strip(s,x,-61.536,14.237,3.532,.936)
 for x in [-22.229,-10.841,10.78,22.213]:
  column(s,x,-57.817,level,7.683,.329)
 tilegrid(s,0,-55.668,32.381,15.166,1.431)
 tilegrid(s,0,-54.344,27.372,16.335,1.371,level)
def stairs(s,x):
 q=s.child(x,stair_start)
 dh=h/40
 for r in range(40):
  y=run*(r+.5)+(pause if r>=20 else 0)
  z=floor_z+dh*(r+1)
  q.box('Grand stair',0,y,z-.296,width,run+.009,.296,'c3b5a3','Concrete',solid=True)
  q.box('Brass stair edge',0,y-run/2+.031,z-.016,width-.101,.05,.022,'927955','Metal')
  if r%3==0 or r in (19,20,39):
   for d in [-1,1]:q.cylinder('Stair baluster',d*(width/2-.081),y,z-.076,.043,1.103,'b5aea4')
  if r in [0,20]:
   for d in [-1,1]:
    a=width/2-.081
    for higher in [.507,1.015]:
     q.rod('Handrail',(a*d,y-run*.5,z+higher-.091),(a*d,y+run*19.5,z+higher-.091+dh*20),.061,'ad895b','Metal')
    q.rod('Side beam',(a*d,y-run*.5,z-.282),(a*d,y+run*19.5,z-.282+dh*20),.328,'a59277','Concrete',False,width=.181,solid=True)
    q.rod('Stair glass',(a*d,y-run*.5,z+.306),(a*d,y+run*19.5,z+.306+dh*20),.768,'a0bbb7','Glass',False,width=.058,solid=True,Transparency=.723)
 landing=20*run+pause/2
 q.box('Stair landing',0,landing,floor_z+h/2-.286,width,pause+.027,.286,'bfaf98','Concrete',solid=True)
 for d in [-1,1]:
  a=(width*.5-.081)*d
  q.box('Landing glass',a,landing,floor_z+h/2,.063,pause,.971,'a0bbb7','Glass',solid=True,Transparency=.725)
  q.rod('Landing rail',(a,landing-pause/2,floor_z+h/2+1.058),(a,landing+pause/2,floor_z+h/2+1.058),.065,'ad895b')
  for y in [landing-pause/2,landing+pause/2]:
   q.box('Newel',a,y,floor_z+h/2-.044,.133,.111,1.109,'aa8959','Metal')
  # Side guards along the cut in the upper floor.
  rail_segment(s.child(x+d*(width/2+.118),deckedge,1j),0,stair_top-deckedge,0,level)
 # Enclose the low under-stair wedge so no visitor can become trapped.
 q.box('Stair foot',0,3.593,floor_z-.017,width,5.225,.436,'87796b',solid=True)
 for side in [-1,1]:
  q.box('Under stair return',side*(width/2-.164),4.715,floor_z,.121,2.899,1.478,'ab9377',solid=True)
 q.box('Midlanding support',0,6.232,floor_z,width-.181,.233,h/2-.319,sand,solid=True)
 plaque(q,0,8.412,level+2.079,4.164,'CONCOURSE')
 for dx in [-1.83,1.83]:q.cylinder('Sign hanger',dx,8.412,level+2.725,.03,entrance_z-level-2.734,trim)
def elevators(s):
 for x in liftx:
  q=s.child(x,lifty)
  q.box('Lift core',0,1.036,floor_z,3.915,2.521,entrance_z-.151,'c3a278',solid=True)
  for j,z in enumerate([floor_z,level]):
   _,_,_,_,_,lift=details.kit(q.put,q.parts,q.o,q.u,z)
   lift(0,0,j+1,2,'Arena')
   button=q.parts[-1]
   # Replace the kit's headline with the inset floor indicator below.
   header=q.parts[-2]
   assert header['Name']=='Sign'
   header['Name']='Lift header'
   header.pop('Children')
   header['Properties']['CanCollide']=False
   assert button['Name']==('Lift1' if not j else 'Lift-1')
   button['Children'][0]['Properties'].update(ActionText='Concourse' if not j else 'Lobby',MaxActivationDistance=9.2)
   button['Children'].append(dict(ClassName='NumberValue',Name='RiseMetres',Properties=dict(Value=h)))
   t=q.child(0,0,1,z)
   for d in [-1,1]:
    t.box('Entrance trim',1.118*d,-.391,.054,.072,.137,2.591,'b9b5ae','Metal')
    t.box('Elevator seam',.011*d,-.417,.075,.018,.019,2.431,'53575b','Metal')
   t.box('Indicator plate',0,-.473,2.612,.774,.077,.401,'1e2022','Metal')
   t.label('Floor indicator',('2' if j else '1'),0,-.528,2.654,.576,.316,'ffc46a',face='Back')
   t.box('Elevator canopy',0,-.928,3.445,3.862,1.605,.177,'927b5c','Metal')
   strip(t,0,-1.297,3.374,1.113,.39)
   t.label('Elevator direction','▲' if not j else '▼',1.27 if not j else -1.27,-.504,1.284,.183,.172,'221d15',face='Back')
   t.box('Lift sill',0,-.442,.019,2.209,.277,.036,trim,'Metal')

def upper(s):
 # Section-level positions inferred from the venue visitor map.
 for x,y,angle,name,w in [(-46.198,20.336,1j,'KNIGHTMARE SNACKS',7.47),(-46.273,0,1j,'THE BOULEVARD',7.798),(-36.734,-45.925,1,'KNIGHTS NATION GRILL',7.259),(0,-49.716,1,'THE CUBAN KITCHEN',6.624),(39.882,-41.417,-1j,'GEMINI PUB',6.435),(39.882,-30.227,-1j,'ORLANDO FRYER',5.874),(40.477,2.171,-1j,'BARLEY & BARREL',6.796),(35.225,31.848,1,'FLIPPERS PIZZERIA',6.855)]:
  q=s.child(x,y,angle,level)
  counter(q,name,w)
 eastreturn(s.child(0,0,1,level))
 for sign in [-1,1]:
  for j,y in enumerate([-44,-33,-22,-11,0,11,23]):
   x=-41.883 if sign<0 else 36.949
   if sign<0 and y>=-22:
    pendants(s,x,y,level+3.278,1.37,.693,11.243)
   elif sign<0 or y>=-22:pendants(s,x,y,level+4.173,2.116,.946,16.514)
   wash(s,x,y,level+2.932,.638,24)
  q=s.child(0,0,1,level)
  suspend(q,sign*6.818,-46.237,2.722,6.614,'COURT  •  SEATING','MAIN LOBBY',3.731)
 for x in [-45,-32.6,-19.5,19.615,32.74]:
  wash(s,x,-46.221,level+3.479,1.286,33)
def wall(q,a,b,h,coat='c2a380',base=0):
 # Local -Y faces the circulation space. Tile dado and a protective bumper.
 x=(a+b)/2
 w=b-a
 if w<.04:return
 q.box('Passage liner',x,0,base-.026,w+.064,.167,h+.045,coat,'Concrete',solid=True)
 q.box('Wainscot',x,-.096,base+.112,w,.056,.952,'896b53','Brick')
 q.box('Terrazzo skirting',x,-.101,base,w,.086,.151,'52473d','Granite')
 q.box('Hand strip',x,-.122,base+1.047,w,.108,.096,'ba9f7b','Metal')
 q.box('Inlaid band',x,-.107,base+1.227,w,.076,.033,'816b48','Metal')
 n=ceil(w/3.6)
 for i in range(1,n):
  q.box('Panel reveal',a+w*i/n,-.087,base+1.283,.021,.02,h-1.277,'99836a','Concrete')

def passages(s):
 # Close the low ends of the raked seating. The four corner cuts run
 # through the same centres as the openings under the first corner rows.
 for i in range(8):
  c,u,w=face(i,10.466 if i==0 else 9.797)
  q=s.child(*xy(c),u,floor_z)
  a=-w/2;b=w/2
  if i%2:
   half=2.711
   wall(q,a,-half,3.646)
   wall(q,half,b,3.646)
   for sign in [-1,1]:
    q.box('Passage jamb',sign*(half+.08),1.486,0,.17,3.171,2.919,'ac8d6d',solid=True)
    q.box('Portal hand strip',sign*(half-.018),1.478,1.046,.07,3.097,.082,'ba9f7b','Metal')
   q.box('Passage head',0,-.006,2.583,2*half,.194,1.144,'695b4c','Metal',solid=True)
   plaque(q,0,-.154,2.677,4.946,'ARENA FLOOR',False,.473)
   q.box('Doorway top',0,1.038,2.542,half*2+.071,2.182,.14,'7d7469')
   strip(q,0,1.145,2.473,1.974,.687)
  else:
   wall(q,a,b,3.647)
   if i in [0,4]:
    for x in [-5.56,0,5.56]:
     t=q.child(x,-.119)
     t.box('Wall case',0,0,1.484,3.251,.106,1.527,'473d35','Metal')
     t.box('Panel mat',0,-.085,1.547,3.117,.078,1.413,'d5b26f','Metal')
     t.box('Panel ground',0,-.135,1.579,3.043,.038,1.348,'252327','SmoothPlastic')
     t.label('Panel type','U C F' if x==0 else 'K N I G H T S',0,-.168,1.987,2.636,.535,'ead499',face='Back')
 # The visitor route turns inside this line at the end of the east hall.
 # It stays separate from the ticket booth and service recesses.
 for a,b,y in [(-40.267,-30.323,-52.301),(25.75,49.075,-54.039)]:
  wall(s.child(0,y,-1,floor_z),-b,-a,6.48)
 wall(s.child(-40.267,0,1j,floor_z),-52.302,-47.436,6.46)
 for x in [-22.91,-6.737,8.828,21.385]:
  pendants(s,x,33.091,4.071,2.239,.617,5.165)
 for x in [-29.001,28.94]:
  for y in [-27.52,-13.39,.684,14.819,27.979]:
   pendants(s,x,y,4.127,1.817,.558,5.996)
 for x in [-14,0,14]:
  pendants(s,x,-33.126,4.083,1.972,.647,5.651)

def upperwalls(s):
 # Public walkways under the top seating have a continuous inner wall.
 # Keep the west and south cuts open and align the trim with the tunnel.
 t=rim+cut_rows*extra+.021
 for i in (0,5,6,7):
  c,u,w=face(i,t)
  q=s.child(*xy(c),u,level)
  a=-w/2
  if i==5:a=max(a,(north-c.imag)/u.imag)
  for x in portals.get(i,()):
   wall(q,a,x-portal_half,2.961)
   a=x+portal_half
  wall(q,a,w/2,2.961)
 # The loge and suite corridor has no opening into the private boxes.
 for i in [1,3]:
  c,u,w=face(i,rim+2.423)
  q=s.child(*xy(c),u,level)
  a=-w/2
  b=w/2 if i==1 else min(w/2,(north-c.imag)/u.imag)
  # Set back the high wall at the south corner to avoid projecting
  # through the upper stand or its view of the opposite basket.
  if i==1:
   wall(q,a,-7.445,2.121,'bba183')
   a=-7.445
  wall(q,a,b,7.876,'bba183')
  if i==1:
   width=perimeter(rim+2.423)[0].real*-1
   wall(s.child(0,c.imag-u.imag*w/2,1,level),16.72,width+.201,2.121)
   wall(s.child(16.816,0,1j,level),-44.66,c.imag-u.imag*w/2,2.121)
 # Close the returns to either end of the suite wall.
 wall(s.child(34.067,0,1j,level),-23.276,23.276,8.962,'ddd2bd')
 for y in [-23.274,23.274]:
  wall(s.child(0,y,1,level),34.065,35.424,7.311)
 # Outer gallery lining. End it at the seat rake on the north side.
 wall(s.child(west+.077,0,1j,level),south,north,9.613)
 wall(s.child(east-.077,0,-1j,level),-north,-south,9.613,'ded5c4')
 # Step the north wall down under the diagonal rake of section 211.
 # Extending the outside wall at full height would cut through its rows.
 endwall=s.child(0,north-.073,1,level)
 for x,X,h1 in [(west,-38.841,9.613),(-38.841,-36.414,4.748),
                 (-36.414,-34.081,4.023),(-34.081,-31.748,3.267),
                 (-31.748,-28.729,2.566),(23.84,east,9.613)]:
  wall(endwall,x,X,h1)
 # South side of the west corner is inaccessible behind the rake.
 for x,y,d in [(-42.631,-18.975,1),(-42.631,15.968,1),(37.42,-16.85,1),(37.42,17.592,1)]:
  q=s.child(x,y,d,level)
  suspend(q,0,0,2.787,4.603,'CONCESSIONS    ↑','MAIN LOBBY    ↑',4.824 if x<0 else 9.672)

def routes(s):
 # The red courtside route on UCF's visitor diagram runs along East Plaza,
 # turns behind the south seats and enters by the southwest corner.
 s.box('North separation',0,39.043,.034,97.783,.336,16.32,'af987a',solid=True)
 passages(s)
 upperwalls(s)
 # Divide the wing into public passages with a gap opposite the east entrance.
 for x,a,b in [(49.061,-58.731,-22.43),(49.061,-17.609,38.926),
               (32.883,-56.477,-22.575),(32.883,-17.56,35.178),(-40.267,-47.47,37.03)]:
  q=s.child(x,(a+b)/2,1j)
  q.box('Gallery wall',0,0,.058,b-a,.267,6.579,sand,solid=True)
  q.box('Gallery base',0,0,.128,b-a,.339,1.018,'745c48','Brick')
  q.box('Chair rail',0,0,1.117,b-a,.398,.103,bronze,'Metal')
 # East entrance vestibule and directional signs.
 for y in [-22.67,-17.514]:
  s.box('Vestibule',43.192,y,.045,20.66,.252,5.241,'cabb9d',solid=True)
  s.box('Vestibule rail',43.192,y,.993,20.66,.342,.149,'a58963','Metal')
 s.box('Cypress ceiling',43.383,-20.077,4.821,21.04,5.548,.246,'d3cab5',solid=True)
 for x in [34.93,40.458,46.225,51.23]:strip(s,x,-20.077,4.737,2.074,.991)
 suspend(s.child(38.387,-20.077,1j),0,0,2.853,4.417,'COURTSIDE','EAST PLAZA',4.8)
 for x in [-32.831,28.984]:
  for y in [-36,-25,-13.46,-2.78,7.928,18.67,29.354]:
   wash(s,x,y,3.648,.861,31)
 for x in [-21.609,-13.604,-6.542,0,7.571,14.71,23.25]:
  wash(s,x,33.246,3.571,.861,37)
 for x in [-19.63,-12.11,-4.73,4.19,11.85,18.536,26.922]:
  wash(s,x,-35.191,3.262,.842,33)
 for x in [-20.154,0,19.912]:
  suspend(s,x,-51.751,3.597,7.336,'COURTSIDE' if x else '←   COURT     •     EAST PLAZA   →','MAIN LOBBY')
 suspend(s,-14.627,-39.56,3.478,5.085,'COURT   ↑','←   EAST PLAZA     •     LOBBY   ↑')
 suspend(s,0,-67.414,4.362,8.714,'↑   COURT      /      ELEVATORS','EXIT    •    KNIGHTS PLAZA',14.43)
def build(s,fill):
 deck(s,fill)
 front(s)
 for x in stairx:stairs(s,x)
 elevators(s)
 upper(s)
 routes(s)
