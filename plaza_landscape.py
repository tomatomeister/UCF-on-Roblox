"""Landscape and fountains on the pedestrian axis of Knights Plaza.

Tree positions are OSM points. The size of the retaining walls, weirs,
inset grates, lights and furnishings is interpreted from the photographs.
All dimensions use the plaza survey axes.
"""
from random import Random
from math import pi,cos,sin
from commons_geometry import xy,polar
import florida

ivory='ece5d9'
steel='c5c5bf'
stone='dac9ae'
dark='323632'
mulch='5c4938'
# West and east by increasing distance from Gemini. The first two points
# bracket the trough along the outside edge. The next two are by the seats.
islands=[
 (8402788928,8402788925,8402788927,8402788926),
 (8402788924,8402788921,8402788923,8402788922),
 (8402788920,8402788917,8402788919,8402788918),
 (8402788935,8402788934,8402788936,8402788933),
 (8402788931,8402788930,8402788932,8402788929),
 (3456757100,3456757106,3456757101,3456757107)]
# Crown centres from the aerial, approximate. Keep the sidewalk and ticket line clear.
myrtles=[(41.428,5.264),(46.733,4.873),(51.382,3.719),(56.135,2.873),
         (39.949,-1.871),(44.368,-1.341),(50.232,-2.304),(55.535,-3.309),
         (39.246,-8.927),(44.516,-8.146),(49.835,-9.187),(54.139,-9.927),
         (38.895,-14.021),(43.429,-14.323),(48.169,-14.497),(53.361,-15.976)]

def tuft(s,x,y,z,rng,size=.817):
 w=rng.uniform(.83,1.18)*size
 h=rng.uniform(.672,1.072)*size
 q=s.child(x,y,polar(rng.random()*pi*2),z)
 root=q.box('Crown Rush'+str(rng.randint(1,2)),0,0,0,w,w*.978,h,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False)
 start=len(q.parts)
 for i in range(6):
  u=polar(2.39996*i)
  a=(*xy(.111*w*u),.011)
  m=(*xy(.27*w*u),h*(.41+.057*(i%3)))
  c=(*xy((.21+.051*i)*w*u),h*(.925-.062*i))
  col=['757648','808443','b2a164','63703d','999350','7a782c'][i]
  q.rod('Grass stem',a,m,.055,col,'Grass',False,width=.119,CastShadow=False)
  q.rod('Grass tip',m,c,.034,col,'Grass',False,width=.069,CastShadow=False)
 root['Children']=q.parts[start:]
 del q.parts[start:]

def lamp(t):
 # The shallow disk luminaire and silver service housing are clear in the
 # aerial view of the west lawn. Recess the lamp into the disk.
 t.cylinder('Lamp plinth',0,0,.127,.371,.293,'9c9380',solid=True)
 t.cylinder('Lamp sleeve',0,0,.324,.231,.352,steel)
 t.cylinder('Light pole',0,0,.489,.083,3.851,'c3c0b9',solid=True)
 for i,d in enumerate([.169,.221,.281,.328]):
  t.cylinder('Lamp collar',0,0,3.897+.046*i,d,.051,steel)
 t.cylinder('Lamp diffuser',0,0,4.081,.432,.119,'f7f5d7','Glass',Transparency=.313)
 t.cylinder('Disc light',0,0,4.183,.721,.048,'dfdcd4','Metal')
 t.cylinder('Lamp crown',0,0,4.225,.352,.055,'c9c5bc','Metal')
 t.cylinder('Lamp button',0,0,4.267,.158,.067,'878681','Metal')
 for a in [0,pi/2,pi,pi*1.5]:
  x,y=xy(.171*polar(a))
  t.cylinder('Shade clip',x,y,4.028,.019,.187,'9e9786','Metal')

def grate(q,fan=False):
 w=1.746 if fan else 1.806
 q.box('Fan palm grate' if fan else 'Date grate',0,0,.139,w,w,.031,'726858','Metal',CastShadow=False)
 for j in range(12):
  for k in [-1,1]:
   q.box('Grate slot',k*(j+.5)*.068,0,.17,.022,1.588,.015,'36372f','Metal',CastShadow=False)
 q.cylinder('Tree opening',0,0,.176,1.154 if not fan else .919,.026,mulch,'Ground')
 for d in [-1,1]:
  for u in [1,1j]:
   q.box('Grate border',*xy(.49*w*d*u),.166,.039,w-.017,.027,'aea592','Metal',axis=u,CastShadow=False)

def poolseat(q,w,reverse):
 # Warm precast U-shaped benches bridge the lighter paver courses.
 q.box('Bench slab',0,0,.482,w,.636,.161,'d58f68',solid=True)
 q.box('Bullnose',0,0,.608,w+.012,.651,.056,'e3a882')
 q.box('Bench return',0,0,.442,w-.119,.484,.06,'9c5a38')
 for side in [-1,1]:
  q.box('Seat support',side*(w/2-.107),0,.131,.216,.634,.418,'cc865f',solid=True)
  q.box('Seat shadow',side*(w/2-.104),0,.133,.226,.637,.04,'915d42')
 for j in range(3):
  q.box('Plaza seat',(j-1)*w/3,0,.637,w/3*.934,.533,.036,'d3895d',cls='Seat',axis=-1 if reverse else 1,solid=True,Transparency=1,CastShadow=False)

def basin(s,a,b,rng):
 t=s.child(*xy((a+b)/2),(b-a)/abs(b-a))
 length=abs(b-a)
 w=length+4.627
 d=3.41
 t.box('Raised planter',0,0,.132,w,d,.178,'a89c8e',solid=True)
 t.box('Planter soil',0,0,.287,w-.421,d-.438,.083,mulch,'Ground')
 for k in [-1,1]:
  t.box('Precast bed',0,k*(d/2-.135),.214,w,.279,.194,ivory,solid=True)
  t.box('Planter return',k*(w/2-.135),0,.214,.276,d-.031,.191,'e0dacd',solid=True)
  for i in range(6):
   x=w*((i+.5)/6-.5)
   t.box('Coping',x,k*(d/2-.135),.407,w/6-.013,.307,.046,ivory)
   t.box('Coping end',k*(w/2-.137),(i-2.5)*(d-.592)/6,.404,.313,(d-.592)/6-.011,.049,ivory)
  for j in range(12):
   x=(j-5.5)*(w-.986)/12
   tuft(t,x,k*rng.uniform(.927,1.168),.319,rng,.671)
  for j in range(3):
   x=k*(length/2+rng.uniform(.674,1.43))
   tuft(t,x,(j-1)*.513,.317,rng,.741)
 # Dark rectangular spillway between the two outer palm trunks.
 span=length-1.612
 t.box('Trough base',0,0,.355,span,1.064,.349,'4f4c46','Granite',solid=True)
 for k in [-1,1]:
  t.box('Trough rim',0,k*.476,.577,span+.026,.14,.194,'88867b','Granite',solid=True)
  t.box('Trough rim end',k*(span-.12)/2,0,.596,.14,.912,.172,'8c887c','Granite',solid=True)
 t.box('Planter fountain',0,0,.699,span-.238,.824,.039,'587b7e','SmoothPlastic',Reflectance=.227,Transparency=.158,CastShadow=False)
 for i in range(4):
  q=t.child((i-1.5)*(span-.572)/4,0)
  q.cylinder('Jet ring',0,0,.704,.139,.034,'97886c')
  # A narrow upward bubbler with a scalloped return and aerated base.
  h=rng.uniform(.203,.318)
  q.cylinder('Bubbler',0,0,.731,.065,h,'caeaef','SmoothPlastic',Reflectance=.096,Transparency=.395,CastShadow=False)
  q.ball('Water bead',0,0,.719+h,.087,.091,.128,'e3f1e8','SmoothPlastic',Transparency=.43,CastShadow=False)
  for j in range(4):
   end=.092*polar(pi*.5*j+.69)
   q.rod('Jet return',(*xy(.31*end),.73+h),(*xy(end),.737),.019,'dfe8e5','SmoothPlastic',Transparency=.547,CastShadow=False)
  q.cylinder('Splash',0,0,.737,.286,.021,'cceceb','SmoothPlastic',Transparency=.57,CastShadow=False)
  q.ring('Droplet ripple',0,0,.741,.252,.021,.016,'c3e3df','SmoothPlastic',n=14,Transparency=.62,CastShadow=False)

def plants(s,trees):
 rng=Random(133782)
 used={k for block in islands for k in block}
 assert len(used)==24 and len(trees)==32 and used<=trees.keys()
 for k,p in sorted(trees.items()):
  fan=k not in used
  h=rng.uniform(10.81,11.94) if fan else rng.uniform(8.134,9.086)
  width=rng.uniform(3.493,4.491) if fan else rng.uniform(7.217,8.212)
  florida.plant(s,*xy(p),h,width,'Fan' if fan else 'Date',k%35261)
  if fan:grate(s.child(*xy(p)),True)
 for i,row in enumerate(islands):
  left=i<3
  a,b,u,v=[trees[n] for n in row]
  sign=1 if left else -1
  assert min((u-a).real*sign,(v-b).real*sign)>4.52
  assert 4.95<(b-a).imag<7.638 and 4.95<(v-u).imag<7.638
  basin(s,a,b,rng)
  for p in [u,v]:grate(s.child(*xy(p)))
  poolseat(s.child(*xy((u+v)/2)),3.177,False)
  angle=sign
  lamp(s.child(*xy(u+angle*3.065+.449j)))
  if i%3<2:
   mid=(v+trees[islands[i+1][2]])*.5
   poolseat(s.child(*xy(mid)),3.274,True)
   lamp(s.child(*xy(mid+angle*2.873+1.023j)))
 for x in [-6.628,2.971,12.418]:
  t=s.child(x,-22.389)
  t.box('Grass bed',0,0,.129,6.334,1.121,.048,'604b3b','Ground')
  for j in range(16):
   tuft(t,(j-7.5)*.378,rng.uniform(-.31,.31),.163,rng,.718)
 for x in [-26.788,-19.801,23.883,30.545,37.642]:
  t=s.child(x,-21.783 if x<0 else -22.156)
  t.box('Small grass bed',0,0,.114,2.166,1.121,.062,mulch,'Ground')
  for i in range(6):tuft(t,(i-2.5)*.314,rng.uniform(-.29,.27),.154,rng,.672)
 for j,(x,y) in enumerate(myrtles):
  q=s.child(x,y)
  q.box('Tree recess',0,0,.123,1.836,1.874,.045,'594533','Ground',axis=polar(-.13))
  florida.plant(s,x,y,rng.uniform(4.298,5.774),rng.uniform(3.614,4.802),'Myrtle',18626+j)
 for x,y in [(-44.414,-10.23),(-41.472,1.673),(-38.804,15.4),(-40.55,24.331),(-27.844,-12.09),(-26.338,-1.93),(-22.981,10.142),(19.896,16.586)]:
  lamp(s.child(x,y))

# The two event spires predate the renovation. Centers and orientation
# are estimated from the aerial circle, spire photograph and concept view.
spires=[(-45.181,-20.57,.094),(43.656,-20.608,-.136)]
def event_spire(s,side):
 white='e5e3dc'
 s.cylinder('Spire paving',0,0,.127,6.444,.03,'d7cfbe','Pavement',solid=True)
 s.cylinder('Spire plinth',0,0,.15,3.172,.401,'d2b899','Concrete',solid=True)
 s.cylinder('Plinth coping',0,0,.542,3.228,.078,'e1d7bf','Concrete')
 for d in [-1,1]:
  s.cylinder('Event spire',d*1.049,0,.574,.224,10.943,white,solid=True)
  s.cylinder('Column shoe',d*1.049,0,.611,.343,.193,'b8b2a6')
  for h in [3.001,3.631,5.723,9.596,10.487,11.318]:
   s.cylinder('Spire collar',d*1.049,0,h,.256,.075,'bfc1bd')
 for h in [1.039,2.419,4.719,9.687,10.576]:
  s.box('Spire crossbar',0,0,h,2.215,.114,.127,white,'Metal')
 s.cylinder('Spire shade',0,0,3.138,6.161,.123,'dae1d9','Glass',Transparency=.428,Reflectance=.149)
 s.ring('Shade rim',0,0,3.104,3.106,.092,.203,white,'Metal',n=32)
 for j in range(12):
  q=polar(pi*j/6)
  s.rod('Shade brace',(*xy(.227*q),3.394),(*xy(q*3.098),3.137),.066,white)
 s.box('Parking directory',0,0,.978,1.931,.171,1.509,'f3ebda','Metal',solid=True)
 s.box('Display cabinet',0,0,4.817,1.833,.219,4.884,'2d3436','Metal')
 for i in [1,-1]:
  t=s.child(0,0,i)
  t.box('Directory surround',0,-.097,1.068,1.69,.053,1.257,'5e5544','Metal')
  t.box('Guide enamel',0,-.133,1.125,1.591,.031,1.153,'e6e1cf','SmoothPlastic')
  t.label('Plaza line','KNIGHTS PLAZA',0,-.161,1.906,1.449,.237,'383631',face='Back')
  t.label('Directory',('EAST' if side>0 else 'WEST')+' PLAZA DRIVE',0,-.161,1.511,1.477,.186,'47423a',face='Back')
  t.label('Parking','P A R K I N G',0,-.161,1.223,1.316,.147,'504237',face='Back')
  # Original event artwork. The screens contain no live dates or advertisers.
  t.box('Event face',0,-.128,4.894,1.689,.055,4.743,'253843','Metal')
  t.box('Display header',0,-.174,8.483,1.688,.039,.896,'275466','SmoothPlastic')
  for j in range(6):
   s0=-.842+.166*j
   t.rod('Display accent',(s0,-.172,5.01),(s0+.722,-.172,6.018),.113,'b99755' if j<4 else '559498','SmoothPlastic',False,width=.023)
  for title,y,z,w,h,ink in [('UCF',-.217,8.614,1.495,.611,'f9f3da'),('KNIGHTS',-.191,7.476,1.524,.445,'f1d69a'),('PLAZA',-.191,6.925,1.514,.532,'fff6e1'),('ORLANDO',-.191,6.345,1.389,.238,'e0e8df')]:
   p=t.label('Event board',title,0,y,z,w,h,ink,face='Back')
   p['Children'][0]['Properties']['LightInfluence']=.341
 # The bowl is unlit in this daytime scene. A real flame was event-specific.
 for j in range(15):
  r=.184+1.361*(j+1)/15
  s.cylinder('Spire cone',0,0,10.566+j*.0615,2*r,.078,'deded8')
 s.cylinder('Bowl lip',0,0,11.466,3.207,.121,white)
 s.cylinder('Event bowl',0,0,11.58,2.653,.052,'918a7c')
 s.cylinder('Bowl insert',0,0,11.616,2.347,.036,'453b34')
 s.ring('Top rim',0,0,11.586,1.281,.071,.114,'b4ae9c','Metal',n=20)

def lounger(t,orange):
 accent='e3a239' if orange else '5b5e61'
 shade='c58c27' if orange else '45484b'
 t.box('Lounge foot',0,-.013,.163,.557,.517,.164,'49433b','Metal')
 t.box('Lounge base',0,-.026,.275,.734,.612,.269,shade,solid=True)
 t.ball('Curved cushion',0,.076,.521,.915,.822,.281,accent,'SmoothPlastic')
 t.box('Lawn seat',0,.064,.594,.732,.622,.067,'4a4842',solid=True,Transparency=1,CastShadow=False,cls='Seat')
 t.rod('Lounge back',(0,-.256,.476),(0,-.422,1.018),.176,accent,'SmoothPlastic',False,width=.737)
 t.ball('Seat top',0,-.431,.993,.744,.187,.111,accent,'SmoothPlastic')
 for d in [-1,1]:
  t.rod('Curved side',(d*.35,-.327,.864),(d*.408,.262,.491),.141,accent,'SmoothPlastic',False,width=.135)
  t.ball('Side cap',d*.364,-.264,.623,.19,.308,.511,accent,'SmoothPlastic')
