"""Memory Mall's eastern edge. D1 shade and service court, all offsets in metres.
The canopy location is referenced to OSM's charging post. The post spacing, visual
treatment and profile are estimates from public images, not as-built drawings.
"""
from math import pi,sin,cos
from commons_geometry import xy
steel='cacdc8'
edge='8e9596'
navy='192842'
def charger(s,x,y):
 t=s.child(x,y,-1j)
 t.box('Charger shoe',0,0,.096,.486,.429,.122,'59606a','Metal',solid=True)
 t.box('Charging pedestal',0,0,.178,.298,.254,1.214,steel,'Metal',solid=True)
 t.box('Charging head',0,.026,1.208,.371,.329,.395,'44474d','Metal')
 t.box('Display',0,.195,1.324,.255,.026,.184,'243142','Glass')
 t.box('Status bar',0,.210,1.252,.151,.023,.024,'72b59e','SmoothPlastic')
 t.box('Hood',0,.015,1.602,.394,.355,.042,edge,'Metal')
 # Shallow loop and return to the side of the post.
 def cable(a):
  return .215+.144*sin(a),.138+.046*cos(a),.732+.392*cos(a)
 for j in range(10):
  t.rod('Cord',cable(j*pi/5),cable((j+1)*pi/5),.028,'252733','Rubber')
def solar(s,charge):
 # Approximate 16.6 x 3.7 m footprint traced at y=109..125 on the local survey grid.
 t=s.child(*xy(charge),complex(.998,.059))
 t.box('Charging apron',.217,.24,.028,2.236,17.08,.089,'b6b2a8',solid=True)
 for y in [-7.225,.212,7.648]:
  t.box('Steel base',-.415,y,.119,.561,.532,.167,edge,'Metal',solid=True)
  t.box('Array support',-.415,y,.201,.24,.24,3.762,steel,'Metal',solid=True)
  t.rod('Steel brace',(-.413,y,3.353),(1.981,y,3.513),.139,steel,'Metal',False,width=.189)
  t.rod('Knee brace',(-.413,y,3.361),(-1.129,y,4.253),.117,steel,'Metal',False,width=.163)
  t.rod('Cross member',(-1.247,y,4.24),(2.284,y,3.434),.144,steel,'Metal',False,width=.209)
 for x in [-1.065,-.363,.438,1.324,2.106]:
  t.box('Galvanized purlin',x,.222,4.016-.228*x,.116,16.48,.098,'aeb3b4','Metal')
 for j in range(16):
  y=(j-7.5)*1.038+.222
  for k in range(2):
   x=-1.348+k*1.883
   def panel(a,h=0):return a,y,4.172-.228*a+h
   t.rod('Panel frame',panel(x),panel(x+1.879),.087,steel,'Metal',False,width=1.037)
   t.rod('Solar glass',panel(x+.036,.047),panel(x+1.841,.047),.028,navy if (j+k)%4 else '1d2c4a','Metal',False,width=.979)
   t.rod('Cell seam',panel(x+.036,.065),panel(x+1.841,.065),.015,'35445f','Metal',False,width=.016)
 for y in (-8.131,8.565):
  t.cylinder('Yellow safety post',.684,y,.049,.155,1.026,'c99e39',solid=True)
  t.ball('Safety cap',.684,y,1.076,.147,.147,.12,'d9ae42','Metal')
 for j in range(6):charger(t,.541,(j-2.5)*2.722+.242)
 # Low screens visible behind the posts in the UCF photograph.
 for y in (-4.357,3.319):
  t.box('Metal screen',-.652,y,.179,.098,3.272,1.809,'958f87','Metal',solid=True)
  for offset in [-1.644,0,1.644]:
   t.box('Screen frame',-.647,y+offset,.135,.131,.135,1.954,steel,'Metal')
def court(s,fill):
 from commons_geometry import site_polygon
 # A roofless polygon with a clipped corner borders the east crosswalk.
 vertices=[42.473+104.217j,42.64+93.884j,45.437+91.041j,53.86+91.471j,54.069+103.995j]
 fill(site_polygon(s.o,s.u,[xy(z) for z in vertices]),.073,.089,'bfb8ad','Concrete',.035)
 def course(a,b):
  t=s.child(*xy((a+b)/2),b-a)
  length=abs(b-a)
  t.box('Enclosure brick',0,0,.024,length,.328,2.155,'8c4c39','Brick',solid=True)
  t.box('Precast coping',0,0,2.17,length+.085,.414,.125,'c6bfad',solid=True)
  t.box('Soldier course',0,0,1.953,length,.36,.161,'743e31','Brick')
  n=int(length/4.45)
  for j in range(n+1):
   x=length*(j/(n+1)-.5)
   t.box('Masonry pier',x,0,.03,.507,.54,2.283,'924e3b','Brick',solid=True)
   t.box('Pier cap',x,0,2.313,.601,.624,.098,'c6bfad')
 for j in range(3):course(vertices[j],vertices[j+1])
 a,b=vertices[3:]
 course(a,a+(b-a)*.15)
 course(a+(b-a)*.77,b)
 course(b,vertices[0])
 t=s.child(*xy(a+(b-a)*.46),b-a)
 for sign in (-1,1):
  t.box('Screen gate',sign*1.92,0,.159,3.812,.163,1.925,'746959','Metal',solid=True)
  for j in range(13):
   t.box('Upright rib',sign*(.111+.301*j),-.101,.237,.042,.041,1.739,'51473c','Metal')
  for z in [.215,2.01]:
   t.box('Gate rail',sign*1.92,-.002,z,3.808,.217,.061,'534b40','Metal')
def build(s,fill,coords):
 charge=coords['n12432197053']
 assert abs(charge-(47.19+116.55j))<.05
 solar(s,charge)
 court(s,fill)
