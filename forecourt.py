"""Library forecourt and the north edge of the pond. Align paving with w833800553
and a1667601110. Seat spacing and the metal garden marker are interpretations.
"""
from random import Random
from math import pi,cos,sin
from commons_geometry import xy,polar,site_polygon
import florida as plants
import millican as mh
import shapely as S

def seat(s,x,y,axis):
 t=s.child(x,y,axis)
 t.box('Precast bench',0,0,.441,1.804,.675,.151,'c9b89f',solid=True)
 t.box('Seat shadow',0,0,.391,1.73,.582,.057,'897966')
 t.box('Rounded back',0,-.287,.543,1.804,.161,.496,'c5b59f',solid=True)
 t.rod('Rolled edge',(-.898,-.287,1.034),(.898,-.287,1.034),.164,'d5c3ac','Concrete')
 for side in (-1,1):
  x=side*.646
  t.box('Precast support',x,-.079,.055,.184,.511,.433,'b8a891',solid=True)
  t.rod('Bench haunch',(x,.175,.448),(x,-.249,.861),.146,'b19f89','Concrete',False,width=.189)
 for x in (-.445,.445):
  t.box('Court seat',x,.036,.584,.809,.488,.029,'b3997a','SmoothPlastic',Transparency=1,solid=True,CastShadow=False,cls='Seat')
def waste(s,x,y):
 s.cylinder('Refuse bin',x,y,.088,.604,.815,'333434',solid=True)
 s.cylinder('Base rim',x,y,.117,.632,.093,'484744')
 s.cylinder('Bin rim',x,y,.86,.665,.116,'61605a')
 s.ball('Bin dome',x,y,.957,.619,.619,.351,'393735','Metal')
 for j in range(15):
  v=.302*polar(j*pi*2/15)
  s.cylinder('Bin rib',x+v.real,y+v.imag,.171,.026,.684,'595a54')
 s.box('Bin opening',x,y-.276,.884,.279,.087,.107,'20221e','Metal')
def court_lamp(s,x,y):
 s.cylinder('Plaza lamp base',x,y,.092,.196,.27,'686c66',solid=True)
 s.cylinder('Brushed post',x,y,.241,.102,3.823,'92918a',solid=True)
 s.cylinder('Frosted lens',x,y,4.01,.388,.091,'eee8d7','SmoothPlastic')
 s.cylinder('Flat fixture',x,y,4.079,.617,.067,'a7a49a')
def flowers(s,x,y,r,rng):
 tone=rng.choice(['637133','547433','557129','6b8038'])
 s.ball('Perennial',x,y,.246,r*1.914,r*1.747,.441,tone,'LeafyGrass')
 for j in range(4):
  q=polar(j*2.39+rng.random())*r*.693
  s.ball('Coreopsis',x+q.real,y+q.imag,.439+rng.uniform(-.063,.023),.088,.096,.061,'f1c63e','SmoothPlastic')
def bronze(s):
 # Original, simplified three-sail study to mark the location of the artwork.
 s.box('Plinth',0,0,.107,1.24,1.18,1.062,'bea784','Marble',solid=True)
 s.box('Bronze cap',0,0,1.152,1.316,1.239,.092,'66452f','Metal')
 s.box('Plaque',0,.588,.57,.688,.065,.379,'50372b','Metal')
 s.label('Plaque inscription','FLAME OF HOPE',0,.63,.743,.591,.081,'d7b889')
 s.label('Artist','Leonardo Nierman',0,.63,.644,.51,.056,'c6ad8a')
 for i in range(3):
  def arc(t):
   a=1.61+i*1.131+3.63*t
   return polar(a)*(.077+.344*sin(pi*t)+.092*t),1.197+(3.214-.488*i)*t
  for j in range(15):
   t=(j+.5)/15
   a,z=arc(j/15);b,h=arc((j+1)/15)
   s.rod('Bronze gesture',(*xy(a),z),(*xy(b),h),.084,'775039' if i==1 else '5a3725','Metal',False,width=.058+.345*sin(pi*t)**1.55,overlap=.032)
   v=.043*polar(1.61+i*1.131+3.63*t)
   s.rod('Burnished edge',(*xy(a+v),z),(*xy(b+v),h),.026,'a87c50','Metal',overlap=.025)

def make(s,areas,fill):
 rng=Random(8264)
 # Landing with planted oval, seats in pairs and a split leading to the steps.
 g=max(S.get_parts(areas['a1667601110'][1]),key=lambda part:part.area)
 deck=site_polygon(s.o,s.u,[(-14.3,86.41),(-10.18,81.38),(8.641,81.351),(13.72,86.466),(11.945,90.77),(6.61,95.454),(-9.92,95.626),(-15.01,91.328)])
 # The pedestrian network has a finished elevation of .116 m here. A continuous
 # concrete court hides overlaps between individual tangent segments at the oval.
 fill(deck.difference(g),.132,.142,'cbbfab','Concrete',.037)
 fill(g,.171,.182,'664d35','Ground',.026)
 s.box('Entry apron',-.724,93.621,.008,45.917,3.527,.119,'ccbeaa','Concrete',solid=True)
 s.box('Center walk',-.228,72.473,.012,2.229,19.058,.118,'d5c9b2',solid=True,axis=complex(.99965,.02644))
 for i in range(8):s.box('Center control joint',.008-.06*i,64.732+2.244*i,.122,2.196,.025,.017,'aca08c',axis=complex(.99965,.02644))
 for i in range(-5,6):
  x=-.742+2.261*i
  if abs(i)<2:
   for y,d in [(83.024,1.31),(92.977,4.797)]:s.box('Apron joint',x,y,.126,.022,d,.015,'a39684')
  else:
   s.box('Apron joint',x,88.856,.125,.021,10.497,.016,'aa9c85')
 for y in (83.952,91.291,93.551):
  s.box('Landing joint',-.75,y,.125,21.798,.021,.016,'aea18d')
 for a,b in zip(g.exterior.coords,list(g.exterior.coords)[1:]):
  a,b=(mh.local(complex(*p)) for p in (a,b))
  s.rod('Planting edge',(*xy(a),.151),(*xy(b),.151),.151,'cbb492','Concrete',False,width=.138)
 t=s.child(-.852,87.496)
 bronze(t)
 for i in range(18):
  q=polar(i*pi/9+.063)
  mh.shrub(t,q.real*1.211,q.imag*1.37,.73,.929,rng)
 for i in range(40):
  q=polar(i*pi/20+.071)
  flowers(t,q.real*2.12,q.imag*2.182,rng.uniform(.339,.571),rng)
 for side in (-1,1):
  for j in range(4):seat(t,side*(1.83+j*1.835),-5.589,1)
  for j in range(2):seat(t,side*10.495,-2.841+j*1.844,side*1j)
  for j in range(13):
   mh.shrub(t,side*(1.852+j*.555),-6.652,.747,1.161,rng)
   if j%2:flowers(t,side*(1.92+j*.555),-7.28,.41,rng)
  for j in range(7):mh.shrub(t,side*11.55,-4.948+j*.799,.886,1.143,rng)
  plants.plant(t,side*8.952,-4.69,5.87+side*.19,6.149,'Myrtle',132+side*5+(side>0))
  plants.plant(t,side*11.992,-2.36,5.238,4.89,'Myrtle',235+side)
  court_lamp(t,side*13.06,-2.01)
  court_lamp(t,side*25.86,-6.964)
  court_lamp(t,side*29.3,-36.18)
  waste(t,side*4.781,7.406)
 for j,x in enumerate([-31.35,-20.49,-12.117,9.911,23.97,34.08]):
  if j in (2,3):
   plants.plant(s,x,71.382+.73*j,5.121+(j-1)*.174,4.625,'Fan',j)
  else:
   plants.plant(s,x,[61.95,67.65,0,0,67.512,60.153][j],7.62+.43*sin(j*3),7.289,'Oak' if j%2 else 'Magnolia',281+j)
 for j,(x,y,h,w,type) in enumerate([(-35.3,71.51,6.72,6.83,'Myrtle'),(-19.9,79.67,6.61,5.57,'Fan'),(36.55,72.72,6.352,5.589,'Magnolia'),(-34.51,39.09,8.881,8.931,'Oak'),(35.319,33,7.516,8.603,'Oak'),(35.214,8.45,7.669,7.623,'Oak'),(-35.31,6.439,7.622,7.34,'Oak'),(-23.107,7.675,6.214,4.175,'Fan'),(-18.15,8.511,5.657,4.221,'Fan'),(14.863,9.582,5.462,4.293,'Fan'),(17.42,8.226,6.026,4.619,'Fan')]):
  plants.plant(s,x,y,h,w,type,j+13)
 # Perimeter planters and small inset lights visible in the library-side street panorama.
 for west,east in [(-30.4,-18.124),(6.774,29.134)]:
  center=.5*(west+east);span=east-west
  s.box('Garden bed',center,98.457,.098,span,4.048,.378,'58432f','Ground',solid=True)
  s.box('Library screen wall',center,96.394,.081,span,.216,.938,'c6bba7',solid=True)
  s.box('Garden coping',center,96.371,.981,span+.071,.279,.075,'dfd0bc')
  for x in (west,east):s.box('Wall return',x,98.794,.093,.261,4.834,.906,'ccbfa9',solid=True)
  for i in range(round(span/2.53)):
   x=west+.991+i*2.53
   s.box('Reveal',x-.774,96.283,.124,.021,.021,.886,'9b8b76')
   s.box('Deck light',x,96.269,.412,.255,.062,.225,'534f44','Metal')
   s.box('Screen light',x,96.228,.432,.173,.029,.071,'fff6cf','Neon')
  for j in range(int(span/.871)):
   x=west+.51+j*.85
   mh.shrub(s,x,98.164,rng.uniform(.96,1.449),1.246,rng)
   flowers(s.child(x,97.034,z=.692),.033,.068,.383,rng)
 for x in [-25.42,12.235,23.624]:plants.plant(s,x,98.319,4.16,3.873,'Myrtle',131+int(x))
