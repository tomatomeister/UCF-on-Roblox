"""Public event rooms. Clear interior dimensions in UCF's room schedule.
Ballrooms are shown in the empty configuration used in the photo gallery.
Door positions, furniture, wall details and operable divisions are illustrative.
"""
from union_space import *
from random import Random
import union_inlay
from shapely.affinity import scale

def coffer(s,w,d,h,style,lit):
 # Each bay has a recessed white center and a stepped border.
 ceiling='f3eee5' if style!='Pegasus' else 'f1f2f2'
 gap={'Pegasus':.55,'Key West':.42,'Cape Florida':.56}[style]
 W,D=w-gap*2,d-gap*2
 s.box('Ceiling well',0,0,h,w+.003,d+.003,.093,ceiling,'SmoothPlastic')
 wash(s,0,0,h-gap-.069,W*.941,D*.911,.455 if style!='Key West' else .381,33 if style!='Key West' else 17)
 for reverse in (False,True):
  a,b=(d,w) if reverse else (w,d)
  t=s.child(0,0,1j if reverse else 1)
  for sign in (-1,1):
   outer=sign*(b-gap)*.5
   c='8e6e58' if style=='Pegasus' else 'e7cda2' if style=='Key West' else 'dcc1a0'
   t.box('Recessed beam',0,outer,h-gap,a,gap+.007,gap,c,'SmoothPlastic')
   t.box('Painted edge',0,sign*(b*.5-gap),h-gap+.012,a-gap*1.8,.117,.085,'f3ebda' if style!='Pegasus' else '4e4139','SmoothPlastic')
   # Recessed coves have broad white stepped faces and shadow reveals in
   # the reference images. Keep the measured clear ceiling plane unchanged.
   t.box('Coffer shadow reveal',0,sign*(b*.5-gap-.09),h-gap+.16,a-gap*1.9,.082,.145,'796d61' if style=='Pegasus' else 'c5b196','SmoothPlastic')
   t.box('Coffer stepped lining',0,sign*(b*.5-gap-.23),h-.31,a-gap*2.0,.26,.157,'f1ede5','SmoothPlastic')
   t.box('Coffer inner moulding',0,sign*(b*.5-gap-.38),h-.14,a-gap*2.2,.15,.09,'e4dcd0','SmoothPlastic')
   if style=='Pegasus':
    t.box('Dark beam lower face',0,outer,h-gap-.029,a,gap+.021,.031,'403c39','SmoothPlastic')
    t.box('Continuous recessed cove',0,sign*(b*.5-gap-.28),h-.147,a-gap*2.32,.154,.034,'fff8ec','Neon')
   elif style=='Cape Florida':
    t.box('Cape cove light strip',0,sign*(b*.5-gap-.27),h-.13,a-gap*2.3,.104,.027,'fff3df','Neon')
    for off in (-.25,0,.25):disk(t,a*off,outer,h-gap,.105,lit and off==0)
   else:
    for off in (-.3,0,.3):disk(t,a*off,outer,h-gap,.078,lit and off==0)
 # Reflected ceiling grid. Light fixtures share a small number of light sources.
 # Photographed acoustic panels use a small square grid rather than the
 # previous six oversized divisions. 0.61 m is a nominal tile module.
 nx,ny=max(2,round(W/.61)),max(2,round(D/.61))
 for k in range(1,nx):
  s.box('Grid tee',W*(k/nx-.5),0,h-.024,.017,D,.018,'c3c3bd','Metal')
 for k in range(1,ny):
  s.box('Grid tee',0,D*(k/ny-.5),h-.024,W,.017,.018,'c3c3bd','Metal')
 if style=='Cape Florida':
  for y in (-.288,-.144,0,.144,.288):
   t=s.box('Linear light',0,D*y,h-.053,W*.541,.29,.033,'ffefde','Neon')
   if y==0 and lit:lamp(t,.79,39,'fff5e5')
 elif style=='Key West':
  for x in (-.30,0,.30):
   for y in (-.32,0,.32):
    t=s.box('Flush square ceiling light',x*W,y*D,h-.038,.59,.59,.032,'fff8e8','Neon')
    if x==0 and not y and lit:lamp(t,.58,29)
  for x in (-.39,.39):
   for y in (-.19,.19):disk(s,x*W,y*D,h-.035,.093,False)
 else:
  for side in (-1,1):
   for y in (-.272,0,.272):disk(s,side*W*.306,y*D,h-.026,.093)
  if lit:lamp(s.box('Cove light',0,0,h-.153,.081,.081,.043,white,Transparency=1),.87,46,'fff9f0')
 for side in (-1,1):
  s.box('Vent rim',side*.336*W,.341*D,h-.034,.518,.531,.034,'c7c4b9','Metal')
  for i in range(4):
   s.box('Vent fin',side*.336*W,D*.341+(i-1.5)*.098,h-.045,.431,.029,.03,'686860','Metal')
def screen(s,x,y,z,w,h):
 s.box('Screen housing',x,y,z+h,w+.21,.328,.232,'292827','Metal')
 s.box('Screen surround',x,y,z,w,.106,h,'201f24')
 s.box('Projection surface',x,y-.066,z+.107,w-.183,.044,h-.204,'edecdf','SmoothPlastic')
 s.rod('Screen weight',(x-w*.52,y,z),(x+w*.52,y,z),.092,'211e1d')
def room_wall(s,L,H,style,entries,main=False,feature=False):
 # Origin on the interior wall face, viewer in local -y.
 low=1.411 if style!='Key West' else .841
 high=H-1.18
 dark=style=='Pegasus'
 upper='2d2b2c' if dark else 'ecddc7'
 lower='bfa781' if dark else 'd5b893' if style=='Cape Florida' else 'e5d1af'
 w=2.458
 def panel(a,b):
  if b<=a:return
  x=(a+b)*.5
  s.box('Ballroom perimeter',x,.093,0,b-a,.186,H,lower,'SmoothPlastic',solid=True)
  s.box('Acoustic field',x,-.012,low,b-a,.038,high-low,'c7b594' if dark else 'f2e7d5','SmoothPlastic')
  s.box('Upper wall',x,-.014,high,b-a,.039,H-high,upper,'SmoothPlastic')
  s.box('Wall base',x,-.018,.023,b-a,.052,.128,'363232' if dark else '998878')
  s.box('Dado',x,-.034,low-.034,b-a,.062,.077,'463636' if dark else 'faf6e9')
  if style=='Cape Florida':
   N=max(1,round((b-a)/5.8))
   for j in range(N):
    X=a+(j+.5)*(b-a)/N
    for z in (1.55,4.21):
     if b-a<1.2:continue
     s.box('Acoustic shadow',X,-.095,z,(b-a)/N*.805,.13,1.459,'948475')
     s.box('Acoustic panel',X,-.153,z+.042,(b-a)/N*.798,.125,1.438,'c1b9b0','Fabric')
  if dark:
   # Dark upper acoustic panels and full-height pilasters with slender gold
   # edges appear in the Pegasus event photos, dividing the tan wall fields.
   s.box('Pegasus charcoal upper wall',x,-.045,H*.57,b-a,.081,H*.43,'2f2d2e','Fabric')
   s.box('Pegasus gold dado',x,-.067,H*.57-.065,b-a,.086,.061,'b6a06d','Metal')
   if b-a>3.2:
    count=max(1,round((b-a)/7.2))
    for j in range(count+1):
     xx=a+.16+(b-a-.32)*j/count
     if feature and abs(xx)<L*.145:continue
     s.box('Pegasus dark pilaster',xx,-.095,0,.29,.179,H-.085,'2e2c2e','Fabric')
     for off in (-.135,.135):s.box('Pilaster gold reveal',xx+off,-.19,.039,.029,.033,H-.13,'b4a18a','Metal')
  elif style=='Key West' and b-a>4.0:
   for j in range(max(1,round((b-a)/5.5))):
    xx=a+(j+.5)*(b-a)/max(1,round((b-a)/5.5))
    s.box('Key West wall pilaster',xx,-.077,0,.425,.158,H-.013,'e5d4b7','SmoothPlastic')
    s.box('Key West plinth',xx,-.162,.017,.46,.056,.13,'b7a185','SmoothPlastic')
  if dark and b-a>3.7:
   for k in range(round((b-a)/6)):
    X=a+(k+.5)*(b-a)/round((b-a)/6)
    if feature and abs(X)<L*.146:continue
    s.box('Sconce',X,-.169,3.61,.648,.224,1.154,'cfbd94','Metal')
    for shift in (-.19,0,.19):s.cylinder('Sconce prism',X+shift,-.35,3.78,.112,.862,'ffefca','Neon')
 last=-L/2
 for x in sorted(entries):
  panel(last,x-w*.5)
  s.box('Lintel',x,.093,2.382,w,.186,H-2.382,lower,'SmoothPlastic',solid=True)
  open_pair(s,x,.079,.012,2.37,'bd8c5c',w)
  exit_light(s,x,-.083,2.596)
  last=x+w*.5
 panel(last,L/2)
 if main:
  title={'Pegasus':'140    PEGASUS GRAND BALLROOM','Key West':'218    KEY WEST BALLROOM','Cape Florida':'316    CAPE FLORIDA BALLROOM'}[style]
  sign(s,title,0,.233,2.749 if dark else 2.42,5.744,.373 if dark else .254,True)
def plank_finish(s,fill,outline,z,width,colors,seed):
 """Stagger neutral wood-look planks in the photographed finish family.
 Exact installed plank dimensions and color lot are not documented.
 """
 rng=Random(seed)
 x,y,X,Y=outline.bounds
 rows=max(1,round((X-x)/width))
 pitch=(X-x)/rows
 for row in range(rows):
  a=x+row*pitch
  start=y-rng.uniform(.08,1.9)
  while start<Y:
   end=start+rng.uniform(1.45,2.42)
   shape=S.box(a+.005,max(y,start)+.005,a+pitch-.005,min(Y,end)-.005)
   if shape.is_valid and shape.area>.012:
    color=rng.choice(colors)
    if outline.covers(shape):
     p=shape.bounds
     if min(p[2]-p[0],p[3]-p[1])>.015:
      s.box('Staggered wood plank',(p[0]+p[2])/2,(p[1]+p[3])/2,z-.017,p[2]-p[0],p[3]-p[1],.017,color,'WoodPlanks')
    else:
     strip=outline.intersection(shape)
     if strip.area>.022:floor(s,fill,strip,z,.017,color,'WoodPlanks','Staggered wood edge plank',False,.015)
   start=end


def feature_emblem(s,y,z):
 # The empty Pegasus ballroom photo shows a gold Pegasus silhouette on
 # a charcoal feature panel. Narrow horizontal bands preserve the curved
 # silhouette at wall scale, including pieces too small for wedge parts.
 # The matte gold finish follows the even color of the photographed relief.
 shape=scale(union_inlay.shapes(),xfact=.55,yfact=.55,origin=(0,0))
 xmin,ymin,xmax,ymax=shape.bounds
 pitch=.022
 bands=[]
 for j in range(round(ymin/pitch),round(ymax/pitch)+1):
  h=j*pitch
  for segment in S.get_parts(shape.intersection(S.LineString([(xmin-.01,h),(xmax+.01,h)]))):
   if segment.geom_type!='LineString' or segment.length<.015:continue
   bands.append(s.box('Pegasus feature emblem',segment.centroid.x,y,z+h-pitch/2,segment.length,.027,pitch+.001,'d1a345','SmoothPlastic',Reflectance=.055))
 bands[0]['Children']=[dict(ClassName='IntValue',Name='EmblemPieceCount',Properties=dict(Value=len(bands)))]


def ballroom(root,name,i,fill):
 x,y,W,D,h=rooms[name]
 s=root.child(x,y,z=floors[i]+.028)
 peg=i==0
 cape=i==2
 floorcol=('373536','bf9f72','393438')[i]
 s.box(name+' floor',0,0,-.03,W,D,.03,floorcol,'WoodPlanks' if i==1 else 'Fabric')
 if i==1:plank_finish(s,fill,S.box(-W/2,-D/2,W/2,D/2),.002,.18,('d5b88c','d3b488','d9be94','c9ac80','cdb18a'),218)
 # The Pegasus room opens to the east concourse. Upstairs, guests
 # approach the two pairs of doors from the atrium side of the gallery.
 room_wall(s.child(0,D/2),W,h,name,[] if peg else [-.304*W,.304*W],feature=peg)
 room_wall(s.child(0,-D/2,-1),W,h,name,[] if peg else [-.28*W,.28*W],not peg)
 room_wall(s.child(W/2,0,-1j),D,h,name,[-7.88,7.88] if peg else [],peg)
 room_wall(s.child(-W/2,0,1j),D,h,name,[])
 cols,rows=(3,3) if peg else (2,2)
 for j in range(cols):
  for k in range(rows):
   a,b=W*((j+.5)/cols-.5),D*((k+.5)/rows-.5)
   coffer(s.child(a,b),W/cols,D/rows,h,name,True)
   if i!=1:
    # Both photographs show patterned textile fields bounded by a dark
    # cross. The coarse warm-gray and mustard tile variations approximate
    # the visible carpet character, not an exact manufactured pattern.
    w,d=W/cols-(1.89 if peg else 1.38),D/rows-(1.76 if peg else 1.38)
    nx,ny=round(w/.86),round(d/.86)
    colors=('58514b','5d554f','5a524b','5f574f','574f49') if peg else ('d4a74d','d6aa51','d3a54b','d5a84e','d8ad55')
    rng=Random((i+1)*100+j*10+k)
    for u in range(nx):
     for v in range(ny):
      s.box('Woven carpet tile',a+w*((u+.5)/nx-.5),b+d*((v+.5)/ny-.5),-.011,w/nx,d/ny,.018,rng.choice(colors),'Fabric')
 if peg:
  for j in (-1,1):
   for side in (-1,1):
    s.box('Movable partition stack',W*.165*j,D*.494*side,0,1.034,.407,h-.08,'332d2e','Fabric')
    for d in (-.382,0,.382):s.box('Partition band',W*.165*j+d,D*.487*side,.017,.042,.084,h-.101,'a7a190','Metal')
  s.box('Projection backdrop',0,D/2-.103,1.391,W*.292,.134,h-1.78,'282629','Fabric')
  for x in (-W*.146,W*.146):s.box('Feature wall gold border',x,D/2-.187,1.39,.073,.046,h-1.76,'b39b71','Metal')
  feature_emblem(s,D/2-.241,3.68)
  # Photos 57/58 show the empty room with the screens retracted and the
  # feature emblem visible; retain the housings from the alternate setup.
  for x in (-W/3,0,W/3):
   size=6.399 if not x else 4.998
   s.box('Retracted screen housing',x,D/2-.395,h-1.09,size+.21,.328,.232,'292827','Metal')
   s.rod('Rolled screen edge',(x-size*.5,D/2-.565,h-1.09),(x+size*.5,D/2-.565,h-1.09),.062,'ebe9df')
   s.box('Projector',x,1.47,h-.859,.52,.61,.263,'232427','Metal')
   s.cylinder('Projector stem',x,1.47,h-.741,.114,.726,steel)
  # Stacked chairs in a holding position against the far wall.
  for k in range(5):
   x=W/2-1.21-k*.558
   for j in range(6):
    y=D/2-1.205+.05*j
    s.box('Banquet seat',x,y,.429+j*.115,.456,.44,.078,'332e30','Fabric')
    s.box('Banquet back',x,y+.202,.459+j*.115,.447,.053,.459,'443c36','Fabric')
   for a in (-1,1):s.box('Chair legs',x+a*.21,D/2-1.111,.019,.029,.424,.445,trim,'Metal')
 elif cape:
  screen(s,0,D/2-.614,2.265,6.183,3.472)
  for u,L in [(1,W),(1j,D)]:
   s.box('Room divider track',0,0,h-.371,L,.103,.059,'594c44','Metal',axis=u)
 else:
  for dx in (-1,1):
   for dy in (-1,1):planter(s,dx*(W/2-.881),dy*(D/2-.853),0,.294,1.468)
  for x in (-W*.37,0,W*.37):
   s.box('Track',x,0,h-.225,.046,D,.038,'624d3c','Metal')
  s.box('Track',0,0,h-.231,W,.053,.042,'624d3c','Metal')

def meeting_room(root,x,y,u,w,d,h,label,board=0):
 # Door and transom on local -y. The foyer is at least 2 m wide.
 t=root.child(x,y,u,floors[1])
 t.box('Meeting carpet',0,0,0,w,d,.023,'66594d','Fabric')
 t.box('Acoustic ceiling',0,0,h+.023,w,d,.114,'ebe6d9','SmoothPlastic')
 t.box('Screen wall',0,d/2+.064,0,w,.128,h,'eee6d0','SmoothPlastic',solid=True)
 for sign_ in (-1,1):
  t.box('Meeting wall',sign_*(w/2+.063),0,0,.126,d+.249,h,'ddd1bc','SmoothPlastic',solid=True)
  t.box('Wainscot',sign_*(w/2-.027),0,0,.081,d,.882,'bd9164','Wood')
  t.box('Entrance return',sign_*(w/4+.55),-d/2-.063,0,w/2-1.1,.126,h,'e8dcc3','SmoothPlastic',solid=True)
 t.box('Door lintel',0,-d/2-.063,2.362,2.2,.126,h-2.36,'eee6d1',solid=True)
 open_pair(t,0,-d/2-.056,.024,2.34,width=2.2)
 sign(t,label,0,-d/2-.158,2.45,min(w-.2,4.288),.252)
 screen(t,0,d/2-.241,.925,min(w*.65,3.024),1.497)
 for k in (-1,1):
  lamp(t.box('Frosted panel',k*w*.212,.084,h-.026,w*.252,1.16,.044,'fffaea','Neon'),.55,17)
 if board:
  a=board*.35+.12
  b=t.child(0,.23,1 if w>d else 1j)
  b.box('Board table',0,0,.724,a,1.136,.081,'b58048','Wood',solid=True)
  for sign_ in (-1,1):
   b.box('Pedestal',a*.362*sign_,0,.022,.22,.871,.709,'564132','Wood')
   for j in range(board//2):task_chair(b,(j-(board//2-1)/2)*.70,sign_*1.013,sign_)
 else:
  for row in range(max(1,int((d-2.26)/1.813))):
   for dir in (-1,1):
    W=w*.5-1.228
    a,b=dir*(W/2+.893),d*.5-1.83-row*1.813
    t.box('Seminar table',a,b,.729,W,.558,.069,'cfb284','Wood',solid=True)
    for dx in (-1,1):t.box('Seminar leg',a+dx*(W*.5-.187),b,.021,.077,.512,.711,'383636','Metal')
    for j in range(max(1,int(W/.78))):task_chair(t,a-W/2+.429+j*.78,b-.669,-1)
def task_chair(s,x,y,d):
 s.box('Seminar chair',x,y,.443,.482,.46,.074,'504b49','Fabric',axis=-d,cls='Seat',solid=True,CanTouch=False)
 s.box('Chair back',x,y+d*.228,.517,.469,.061,.419,'514c49','Fabric')
 s.cylinder('Seat stem',x,y,.02,.073,.426,'333133')
 s.cylinder('Pedestal base',x,y,.021,.463,.054,'454442')
def events(root,fill):
 for i,name in enumerate(rooms):ballroom(root,name,i,fill)
 # 219 adjoins the upper food seating, 220–222 line the north corridor.
 for x,y,u,w,d,h,name,b in [
  (.438,40.817,1,28,24,9,'220    SAND KEY',False),
  (12.597,40.817,1,50,24,9,'221    GARDEN KEY',False),
  (25.666,40.817,1,34,24,9,'222    PENSACOLA',18),
  (37.062,33.532,-1j,25,22,9,'223    CEDAR KEY',False),
  (37.062,24.083,-1j,35,22,9,'224    EGMONT KEY',False),
  (37.062,15.802,-1j,17,22,9,'225    SIESTA KEY',12),
  (-3.771,21.238,1j,26,15,11,'219    SANIBEL',14)
 ]:meeting_room(root,x,y,u,w*ft,d*ft,h*ft,name,b)
