"""Third floor north. Based on the public lib3.png visitor plan.
Use local metres fitted to the lift and stair anchors. Preserve x=0 aisle.
"""
from math import pi, sin, cos
from random import Random
from commons_geometry import polar,xy
from hitt_knowledge import bench,chair
from hitt_program import wall
import hitt_spaces as kit

def stack(s,x,y,length,code,seed):
 # Open shelf ends, grouped sets, alternating label bands. The two faces
 # share book blocks to keep the budget below the floor 2 stacks.
 t=s.child(x,y)
 rng=Random(seed)
 t.box('Reference stack' if code=='TR' else 'General collection',0,0,.021,length,.512,1.714,'483f35','Metal',solid=True)
 for d in (-1,1):
  q=t.child(d*length/2,0,d*1j)
  q.box('Stack end',0,0,.021,.632,.089,1.795,'ac916b','Wood')
  q.box('Index',0,-.061,1.218,.537,.043,.396,'2e4654')
  q.label('Shelf class',code,0,-.095,1.296,.455,.198,'ffefc7',face='Back')
 for k in range(6):
  t.box('Steel shelf',0,0,.093+k*.337,length,.631,.037,'afa997','Metal')
 n=round(length/1.06)
 for i in range(n+1):
  t.box('Shelf upright',length*(i/n-.5),0,.056,.035,.637,1.713,'9d988f','Metal')
 for j in range(5):
  z=.132+j*.337
  for i in range(n):
   x0=(i/n-.5)*length
   pitch=length/n
   a=rng.uniform(.15,.44);b=rng.uniform(.53,.83)
   for start,end in ((0,a),(a,b),(b,1)):
    h=rng.uniform(.217,.289)
    w=pitch*(end-start)-.019
    xx=x0+pitch*(end+start)/2
    tone=rng.choice(('655544','916552','9e936f','48645c','614343','6b747d','3a475b','b29f83'))
    t.box('Bound set',xx,0,z,w,.583,h,tone,'SmoothPlastic')
    if start==a:
     t.box('Spine',xx,0,z,.063,.603,h+.008,'514f48')
     t.box('Call label',xx,0,z+.042,.059,.607,.057,'ece2c9')
    elif (i+j)%3==0:t.box('Gilt title',xx,0,z+h-.064,w-.024,.591,.023,'cbb683')

def ribbon(s,x,y,angle,tone):
 # Two reverse arcs forming one upholstered S in the north window bay.
 for d in (-1,1):
  v=s.child(x,y,polar(angle)*d)
  for j in range(8):
   a=(j+.5)*pi/8
   q=v.child(1.127-1.127*cos(a),1.127*sin(a),polar(pi/2-a))
   q.box('Curved plinth',0,0,.061,.438,.586,.246,'46413d','Metal')
   q.box('Ribbon seat',0,0,.304,.321,.613,.149,tone,'Fabric',solid=True,cls='Seat')
   q.box('Ribbon back',0,-.281,.432,.559,.139,.424,tone,'Fabric')
   q.rod('Piping',(-.27,-.285,.845),(.27,-.285,.845),.042,'a3879f','Fabric')

def group(s,x,y,theta=0,col='36769a'):
 t=s.child(x,y,polar(theta))
 t.box('Study square',0,0,.727,1.192,1.192,.057,'e7e3da','SmoothPlastic',solid=True)
 t.cylinder('Power port',0,0,.785,.136,.019,'444c50')
 for i in range(4):
  q=t.child(0,0,1j**i)
  q.box('Frame',.49,.49,.026,.052,.052,.701,'787c7d','Metal')
  chair(q,0,-.919,1,col)

def north(s):
 # South to north, row lengths follow the narrowing east edge.
 for i in range(9):
  stack(s,8.03+1.75*i,55.61+2.03*i,9.74,'NK' if i<4 else 'N',i)
 for i,x in enumerate([5.89,8.048,9.976]):
  stack(s,x,49.45+i*1.975,6.39 if i==0 else 7.771,'TR',24+i)
 for title,x,y,w in [('READY REFERENCE',6.16,49.45,4.71),('GENERAL COLLECTION',8.45,55.61,5.372)]:
  kit.sign(s,title,x,y,1.826,w)
 # Offset the staggered west desks and round tables to preserve the spine.
 for i,y in enumerate((43.7,47.1,51.2,55.8,60.2,64.4,68.7,73.2)):
  if i in (2,4,7):
   kit.bistro(s,-3.55,y,.735)
   for j in range(5):
    a=polar(j*2*pi/5+.67)
    chair(s,-3.55+1.088*a.real,y+1.088*a.imag,1j*a,'769196')
  else:group(s,-4.16,y,(i%2)*pi/4)
 # The western department suite is staff-only. Face the corridor with
 # the plan's 326–330 office sequence. No invented private interiors.
 wall(s,(-8.31,48.53),(-8.31,68.42),finish='c8bbab')
 wall(s,(-8.31,68.42),(-18.58,78.69),finish='c8bbab')
 wall(s,(-18.58,78.69),(-24.24,73.03))
 wall(s,(-24.24,73.03),(-29.01,68.26))
 wall(s,(-29.01,68.26),(-18.14,57.39))
 wall(s,(-18.14,57.39),(-8.31,48.53))
 for i in range(5):
  t=s.child(-8.19,66.502-i*3.784,1j)
  t.box('Office surround',0,0,.023,1.326,.114,2.359,'554b45','Metal')
  t.box('Office door',0,-.067,.023,1.182,.054,2.277,'946746','Wood')
  t.box('Vision glass',.257,-.102,1.016,.26,.031,1.053,'647682','Glass')
  t.box('Lever',.388,-.161,.982,.217,.105,.045,'b0b4b6','Metal')
  t.box('Room plate',.991,0,1.38,.526,.097,.32,'30373a')
  t.label('Room number',str(326+i),.991,-.069,1.459,.461,.163,'f6efda',face='Back')
 kit.sign(s.child(-8.145,51.411,1j),'ACADEMIC ENGAGEMENT',0,0,2.567,4.658)
 # Paired diagonal banks and the short study row between them.
 for x,y in [(5.78,88.92),(11.633,94.259)]:
  bench(s.child(x,y,polar(-pi/4)),7,True)
 bench(s.child(8.779,91.481,polar(-pi/4)),5,False)
 for x,y in [(5.349,79.834),(-3.253,90.318)]:
  bench(s.child(x,y,polar(pi/4)),4,True,True)
 for x,y,a in [(3.29,72.19,0),(7.32,74.37,0),(11.61,74.56,pi/4),(15.57,76.55,0),
               (20.71,75.62,.34),(24.49,78.79,pi/4),(16.1,81.11,.42),(10.418,79.706,0),
               (3.339,84.116,pi/4),(3.084,94.75,.267),(4.966,99.17,pi/4),(5.683,103.383,0),
               (10.124,100.846,pi/4),(15.47,97.72,.31),(18.25,94.14,pi/4),(20.032,106.088,0)]:
  group(s,x,y,a)
 for x,y in [(14.84,104.05),(18.543,101.299)]:
  bench(s.child(x,y),2,True,True)
 for i in range(5):
  bench(s.child(24.604,94.638+i*2.917,1j),2,False)
 for x,y in [(2.64,45.197),(5.843,46.56),(4.681,63.831),(8.334,67.919),(12.09,71.059)]:
  group(s,x,y,pi/4,'65879b')
 ribbon(s,-2.731,101.96,1.392,'805377')
 ribbon(s,19.793,85.25,-.832,'755e59')
 kit.sign(s,'301   /   COLLABORATIVE STUDY',6.91,107.843,2.58,6.711)

def west(s):
 # West of the main circulation axis. The older section has differently
 # proportioned window bays, interior rooms and a north bank of long tables.
 from hitt_program import screen,booth,pier
 def suite(label,x,y,axis,width,depth,count,along=False):
  t=s.child(x,y,axis)
  w=width/2
  d=depth/2
  wall(t,(-w,d),(w,d),finish='bbb8b3')
  for side in (-1,1):
   wall(t,(side*(w-.046),-d),(side*(w-.046),d),th=.088)
  wall(t,(-w,-d),(w-1.703,-d),glass=True)
  wall(t,(w-.132,-d),(w,-d),glass=True)
  t.box('Suite carpet',0,0,.011,width-.115,depth-.165,.025,'645866','Fabric')
  q=t.child(0,.132,1j if along else 1)
  length=(count-2)*.364
  q.box('Collaboration top',0,0,.73,length,.947,.058,'e1dfdb','SmoothPlastic',solid=True)
  q.box('Data port',0,0,.787,.263,.129,.022,'595853','Metal')
  for a in (-1,1):
   q.box('Table frame',a*(length/2-.221),0,.034,.093,.643,.699,'757779','Metal')
   chair(q,a*(length/2+.364),0,1j*a,'516170',True)
   for j in range((count-2)//2):
    chair(q,-length/2+.364+j*.728,.86*a,-a,'566473',True)
  screen(t,.021,d-.12,1.133,1.641,-1)
  screen(t,-w+.138,0,1.058,1.922,-1j,True)
  kit.sign(t,'STUDY  /  '+str(label),0,-d-.122,2.482,min(width-.21,2.811))
  t.box('Task panel',0,.753,3.313,1.333,.416,.076,'f7f4ea','Neon')
  kit.glow(t.cylinder('Desk light',0,-.574,3.271,.17,.067,'fffbea','Neon'),.647,16)
 for j in range(4):
  y=4.031+j*7.817
  suite(386+j,-26.051,y,1j,5.251,4.299,6)
  if j<3:
   kit.bistro(s,-25.326,y+3.939,.493)
   for d in (-1,1):chair(s,-25.326+d*.866,y+3.939,1j*d,'85a1a3')
 # Central 377–381, with the four open-front work alcoves on the reverse.
 for j in range(5):
  y=5.856+j*4.377
  depth=(6.864,4.191,4.871,4.871,5.889)[j]
  count=(10,6,6,6,8)[j]
  suite(381-j,-17.226+depth/2,y,1j,4.36,depth,count,True)
  if j==0:continue
  wall(s,(-21.14,y-2.176),(-17.226,y-2.176),finish='b9bbb9')
  bench(s.child(-19.222,y),2,True)
 wall(s,(-21.14,25.54),(-17.226,25.54),finish='b9bbb9')
 for j,title in enumerate(('370B','370A')):
  suite(title,-5.947,12.793+7.248*j,-1j,7.227,4.628,8)
 # Two large tables flank a shorter one. Offset the north bank for stair 1.
 for x,y,n in [(-17.834,28.347,6),(-12.334,31.458,5),(-8.239,35.145,6)]:
  bench(s.child(x,y),n)
 kit.sign(s,'302   /   GROUP STUDY',-7.328,37.31,2.419,4.34)
 for y in (8.775,16.848,24.932):pier(s,-9.206,y)
 for y in (31.944,34.051):booth(s,-26.619,y,-1j)
 # Low curved seating either side of the small low tables near the pond.
 for x,a in [(-8.182,.68),(-3.55,3.822)]:
  kit.bistro(s,x,3.941,.473,.523)
  for j in range(7):
   v=polar(a+j*.454)
   u=s.child(*xy(complex(x,3.941)+v*1.403),1j*v)
   u.box('Banquette seat',0,0,.337,.516,.561,.127,'56637a','Fabric',solid=True,cls='Seat')
   u.box('Low back',0,-.269,.104,.741,.112,.727,'3c4859','Fabric')
   u.box('Recessed base',0,0,.043,.574,.473,.296,'3d3735','Wood')
 # South rooms, interleaved booths and east commons tables. The room
 # faces are set inward from the simplified flat wall in the game shell.
 for j in range(3):
  suite(371+j,4.23+8.984*j,2.175,-1,6.092,4.196,8)
  if j<2:booth(s,8.716+j*8.984,1.395,1)
 # The simplified south slab has no projecting 371–373 bays. Keep the
 # full corridor between them and J–N, with study tables at the east end.
 for y in (2.283,5.786):bench(s.child(27.217,y),2)
