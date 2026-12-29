"""Additional public areas traced from Hitt visitor maps and UCF's Library Spaces photos.
Metric layout is fitted to the OSM exterior. Partition and furniture dimensions, seating
arrangement, display content and room clearances are approximate. Staff suites are shells.
"""
from math import pi,sin,cos,hypot
from random import Random
from commons_geometry import xy,polar
import hitt_spaces as kit

ink='28313c'; steel='737e84'; chalk='e2e3de'; blue='165786'; walnut='9f6344'
glazed='91b9cb'
def wall(s,a,b,z=0,h=3.451,glass=False,finish='d5d0c6',material='Concrete',th=.154,name='Partition'):
 a,b=complex(*a),complex(*b)
 delta=b-a
 w=abs(delta)
 if w<.032:return
 t=s.child(*xy((a+b)/2),delta,z)
 if glass:
  t.box('Study glazing',0,0,0,w,.081,h,glazed,'Glass',solid=True,Transparency=.745,Reflectance=.037)
  for y in [0,h-.114]:
   t.box('Window track',0,0,y,w,.112,.114,'657070','Metal')
  n=max(1,round(w/1.826))
  for i in range(n+1):t.box('Glazing joint',w*(i/n-.5),0,0,.049,.124,h,'666965','Metal')
  t.box('Manifestation',0,0,1.14,w,.093,.067,'dbe0da','Glass',Transparency=.31)
 else:
  t.box(name,0,0,0,w+.011,th,h,finish,material,solid=True)
  if not z and h>.61:t.box('Wall base',0,0,.026,w,th+.028,.107,'5d5b55','Metal')

def screen(s,x,y,h,width,axis=1,whiteboard=False):
 t=s.child(x,y,axis)
 height=width*.5625
 t.box('Panel frame',0,0,h,width,.094,height,steel if whiteboard else ink,'Metal')
 t.box('Marker board' if whiteboard else 'Flat panel',0,.053,h+.039,width-.067,.029,height-.074,'ebece5' if whiteboard else '161c25','SmoothPlastic')
 if whiteboard:
  t.box('Marker tray',0,.121,h-.018,width*.76,.125,.038,'7a8281','Metal')
  for k in range(3):t.box('Dry erase pen',-.27+.195*k,.108,h+.021,.145,.028,.028,['2c456e','272832','773428'][k])
 else:
  t.box('Sound bar',0,.036,h-.189,.691,.115,.092,ink,'Metal')
  t.box('Conference camera',0,.028,h+height,.197,.11,.096,ink,'Metal')

def chair(s,x,y,axis,tone='475768',name='Desk chair',mesh=False):
 t=s.child(x,y,axis)
 t.box(name,0,0,.421,.499,.489,.079,tone,'SmoothPlastic',solid=True,cls='Seat')
 t.box('Seat welt',0,.194,.404,.509,.111,.084,tone,'SmoothPlastic')
 t.box('Task back',0,-.24,.586,.508,.061,.366,tone,'SmoothPlastic')
 t.ball('Back radius',0,-.239,.947,.505,.068,.137,tone,'SmoothPlastic')
 if mesh:
  t.box('Mesh grip',0,-.244,.897,.22,.072,.033,'353737','Metal')
  for side in (-1,1):
   t.box('Back return',side*.239,-.231,.623,.064,.089,.284,tone,'SmoothPlastic',axis=polar(side*.365))
 for d in (-1,1):
  t.rod('Back frame',(d*.215,-.194,.396),(d*.215,-.248,.944),.033,'444b50','Metal')
  t.rod('Steel leg',(d*.226,-.219,.025),(d*.202,-.135,.439),.034,steel,'Metal')
  t.rod('Steel leg',(d*.221,.203,.025),(d*.198,.149,.439),.036,steel,'Metal')

def pier(s,x,y):
 s.box('Blue pier',x,y,.025,.599,.646,3.445,blue,solid=True)
 for a in [-1,1]:
  s.box('Pier fillet',x+a*.299,y,.098,.133,.441,3.343,'105184')
  s.box('Service cover',x,y+a*.336,.389,.105,.026,.176,'c9c8bf')
 s.box('Pier skirting',x,y,.025,.733,.671,.094,'737778','Metal')

def line_lights(s,x,y,w,d,z=3.296,yaw=1):
 t=s.child(x,y,yaw)
 t.box('Dropped ceiling',0,0,z+.044,w,d,.079,'dfdcd2','SmoothPlastic')
 n=max(1,int(d/2.065))
 for i in range(n+1):
  t.box('Ceiling reveal',0,d*(i/n-.5),z+.017,w,.024,.032,'837f76')
 for i in range(round(w/4)):
  a=(i+.5)*w/round(w/4)-w/2
  t.box('Recess',a,0,z,.148,d-.384,.075,'5c676b','Metal')
  for j in range(n):
   b=d*((j+.5)/n-.5)
   t.box('Linear diffuser',a,b,z-.017,.082,d/n-.244,.044,'fcf8ec','Neon')

def booth(s,x,y,axis):
 t=s.child(x,y,axis)
 t.box('Booth canopy',0,0,2.197,1.743,1.623,.139,'545654','Metal')
 t.box('Booth lamp',0,0,2.156,.451,.173,.049,'fffbe9','Neon')
 t.box('Booth rear',0,-.754,.043,1.659,.138,2.163,'575e63','Fabric',solid=True)
 for d in [-1,1]:t.box('Booth side',d*.81,.013,.043,.104,1.541,2.179,'d4d4cf','SmoothPlastic',solid=True)
 t.box('Booth shelf',0,-.416,.708,1.523,.594,.066,'d3bc91','Wood',solid=True)
 t.box('Outlet',.52,-.668,.921,.267,.031,.164,ink)
 chair(t,0,.257,-1,ink,'Booth stool')

def gallery(s):
 # The fourth-floor gallery sits between the Solarium and the reading room.
 wall(s,(9.27,92.295),(9.27,108.724),glass=True)
 wall(s,(20.78,92.296),(20.78,110.188),glass=True)
 for side,x in [(-1,10.482),(1,19.38)]:
  for j in range(4):
   y=94.785+j*4.071
   t=s.child(x,y,1j*side)
   t.box('Display pedestal',0,0,.031,2.516,.978,.916,'39332e','Wood',solid=True)
   t.box('Plinth cap',0,0,.945,2.632,1.062,.094,'ece3ce','Marble')
   t.box('Protective glass',0,0,1.051,2.434,.881,.543,'b3d1dc','Glass',Transparency=.774)
   for k in (-1,1):
    t.box('Volume',k*.516,.012,1.038,.662,.493,.098,'96582f','Wood',axis=polar(k*.167))
    t.box('Conservation mat',k*.588,.021,1.137,.556,.397,.022,'ede4bf',axis=polar(k*.167))
    t.box('Object card',k*.964,.282,1.037,.282,.163,.022,'eeebe1')
   t.box('Picture frame',0,-1.076,1.462,1.571,.094,1.086,'604f41','Wood')
   t.box('Art mount',0,-1.018,1.517,1.462,.041,.975,'e2d4b8')
   t.box('Study in ochre',0,-.992,1.597,1.267,.018,.814,['62564e','546d73','6c5945','624c39'][j])
   for i in range(6):
    t.box('Landscape',-.51+i*.2,-.973,1.65,.206,.022,.197+.18*(1+sin(i*1.9+j)),'9f774e' if (j+i)%2 else 'ceb381')
   t.cylinder('Spotlight',0,-.096,3.114,.167,.222,'484444')
   t.cylinder('Spot lens',0,-.096,3.094,.136,.024,'fff4de','Neon')
  s.box('Lighting track',x,100.639,3.32,.076,16.432,.095,'343136','Metal')
 # Chamfered ceiling with rails, hanging gallery sign and the central aisle left open.
 for j in range(12):
  a=(j-5.5)*.855
  z=3.361-.32*(a/5)**2
  s.box('Vault rib',15.069+a,100.672,z,.859,16.741,.138,'e4e1dc')
 kit.sign(s,'403   /   GALLERY',15.05,92.417,2.442,5.577)

def solarium(s):
 # Double-height section across the glazed connector, with a catering bar on the inner side.
 wall(s,(-8.378,92.323),(4.761,92.323))
 wall(s,(7.476,92.323),(9.269,92.323))
 wall(s,(4.761,92.323),(7.476,92.323),z=2.542,h=.883)
 wall(s,(9.26,108.703),(9.26,110.25))
 kit.sign(s,'402    /    SOLARIUM',6.129,92.199,2.616,4.663)
 s.box('Solarium carpet',1.756,101.028,.002,14.205,17.39,.027,'786558','Fabric')
 wall(s,(8.804,95.037),(8.804,106.322),finish='b77644',material='Wood',th=.351)
 t=s.child(8.436,99.424,1j)
 t.box('Blue tile',0,-.06,.812,6.58,.162,1.748,'244159','SmoothPlastic',Reflectance=.043)
 for i in range(8):
  t.box('Navy millwork',(i-3.5)*.798,.221,.041,.781,.658,.815,'344667',solid=True)
  t.box('Handle',(i-3.5)*.798+.213,.577,.522,.042,.057,.244,steel,'Metal')
 t.box('Catering counter',0,.263,.839,6.635,.747,.091,'dfdfdc','Marble')
 t.box('Valance',0,.137,2.491,6.826,.642,.697,'b77444','Wood')
 for i in range(12):t.box('Grout',0,.031,.959+.126*i,6.297,.019,.015,'547389','SmoothPlastic')
 # One estimated lecture arrangement at less than the maximum event capacity.
 for j in range(5):
  for i in range(12):
   r=5.592+1.129*j
   angle=((i-5.5)*.624+(.548 if i>5 else -.548))/r
   x=-3.171+r*cos(angle)
   y=103.333+r*sin(angle)
   if x>6.875:continue
   chair(s,x,y,polar(angle)*1j,'434650','Solarium seat',True)
 t=s.child(-3.528,103.718,-1j)
 t.box('AV cart',0,0,.111,1.035,.772,.128,ink,solid=True)
 t.box('Stand',0,0,.237,.169,.162,1.403,ink,'Metal')
 screen(t,0,0,1.144,2.247)
 line_lights(s,.105,94.39,13.56,3.993)
 for y in [97.126,102.611,108.049]:
  for x in [-4.516,4.62]:
   s.cylinder('Pendant stay',x,y,4.833,.031,2.214,ink)
   s.box('Timber pendant',x,y,4.563,2.986,.264,.336,'ad805d','Wood')
   s.box('Light strip',x,y,4.514,2.84,.161,.057,'fffbdd','Neon')
   kit.glow(s.cylinder('Pendant diffuser',x,y,4.442,.158,.078,'fff4df','SmoothPlastic',Transparency=1),1.879,32)
 for y in (96.445,102.632,107.273):
  kit.glow(s.cylinder('Solarium fill',2.024,y,3.06,.096,.084,'fff5e2','SmoothPlastic',Transparency=1),1.414,29)

def raised(s):
 # At the glass corner the thin white roof climbs in both directions
 # towards the plaza. Keep the four original opening coordinates.
 import numpy as np
 from tension import triangle
 def top(x,y):return 17.943-.149*(x+5.463)-.105*(109.972-y)
 def point(x,y,z):
  q=s.loc(x,y)
  return np.array([q.real,z,-q.imag])
 corners=[(-6.92,111.48),(7.52,111.48),(7.52,95.47),(-6.92,95.47)]
 for z,th,c in [(0,.212,'dfdfd9'),(-.124,.048,'f4f2e9')]:
  a,b,c1,d=[point(x,y,top(x,y)+z) for x,y in corners]
  triangle(s.put,a,b,c1,'Sloping canopy',c,'Metal',th)
  triangle(s.put,c1,d,a,'Sloping canopy',c,'Metal',th)
 for (x,y),(X,Y) in zip(corners,corners[1:]+corners[:1]):
  for dz,h,c in [(.087,.074,'faf9f4'),(-.013,.135,'c1c4c4'),(-.127,.063,'ffffff')]:
   s.rod('Folded eave',(x,y,top(x,y)+dz),(X,Y,top(X,Y)+dz),h,c,'Metal',False,.147)
 # True sloped clerestory heads, continuous from the plaza corner to
 # the opaque mechanical returns. No flat fascia across the view.
 for x,y,X,Y,gl in [(-5.463,109.972,6.126,109.972,True),(-5.463,96.735,6.126,96.735,False),
                    (-5.463,96.735,-5.463,109.972,True),(6.126,96.735,6.126,109.972,False)]:
  v=complex(X-x,Y-y)
  t=s.child(x,y,v)
  n=round(abs(v)/1.385)
  pitch=abs(v)/n
  rise=top(X,Y)-top(x,y)
  for j in range(n):
   low=top(x,y)+min(rise*j/n,rise*(j+1)/n)-.143
   col='749599' if gl else 'cfbea2'
   t.box('Solarium clerestory',(j+.5)*pitch,0,11.242,pitch,.15,low-11.242,col,
         'Glass' if gl else 'Concrete',solid=True,Transparency=.46 if gl else 0,Reflectance=.108 if gl else 0)
   # The aluminium cap masks the glass expansion allowance.
  for j in range(n+1):
   t.box('Solarium mullion',j*pitch,0,11.144,.073,.257,top(x,y)+rise*j/n-11.243,'67767a','Metal')
  t.rod('Solarium head',(0,0,top(x,y)-.228),(abs(v),0,top(X,Y)-.228),.219,'859093','Metal',False,.24)
  t.box('Solarium tie',abs(v)/2,0,13.698,abs(v),.207,.074,'8d999a','Metal')
  t.box('Lower tie',abs(v)/2,0,11.201,abs(v),.306,.169,'6e8082','Metal')

def carrel(s,x,y,axis,task='Silent study seat',soft=False):
 t=s.child(x,y,axis)
 t.box('Writing desk',0,.044,.733,1.542,.742,.061,'e7e6dd','SmoothPlastic',solid=True)
 t.box('Divider',0,.41,.749,1.53,.044,.514 if not soft else .788,'718392' if not soft else 'dadbd4','SmoothPlastic')
 for side in (-1,1):
  t.cylinder('Writing leg',side*.673,-.268,.024,.043,.712,'979e9b')
  t.box('Privacy wing',side*.749,.141,.358,.047,.546,.761,'476189' if soft else '85939f')
 t.box('Power block',.552,.261,.807,.254,.121,.098,'636466')
 chair(t,0,-.641,1,'555761' if not soft else '727489',task,True)
 if soft:
  t.box('Desk curtain',.704,-.486,.092,.084,1.064,.718,'485e7f','SmoothPlastic')
  t.box('Partition rail',.704,-.486,.794,.094,1.064,.062,'717c7e','Metal')

def silent(s):
 wall(s,(3.22,9.235),(29.763,9.235),glass=True)
 wall(s,(3.22,9.235),(3.22,33.596),glass=True)
 wall(s,(3.22,36.624),(29.784,36.624),glass=True)
 wall(s,(3.22,33.596),(3.22,36.624),z=2.57,h=.865)
 s.box('Silent study carpet',16.464,22.939,.004,26.443,27.253,.027,'655552','Fabric')
 kit.sign(s.child(3.093,35.11,1j),'450  /  SILENT STUDY',0,0,2.577,3.819,True)
 # 90 paired stations plus 41 at the perimeter. This is the published capacity.
 for i in range(5):
  x=7.232+i*4.156
  for j in range(9):
   y=13.739+j*1.942+(.99 if j>=5 else 0)
   for side in [-1,1]:carrel(s,x+.448*side,y,side*1j,soft=i in (1,3))
 for i in range(13):carrel(s,28.932,13.259+i*1.667,-1j)
 for i in range(11):carrel(s,6.317+i*2.086,10.032,-1)
 for i in range(10):carrel(s,3.944,13.096+i*1.967,1j)
 for i in range(7):carrel(s,6.226+i*3.353,35.61,1,soft=True)
 for x in [9.294,17.426,25.833]:
  for y in [16.648,23.124,30.57]:pier(s,x,y)
 line_lights(s,16.403,22.921,26.203,27.7,3.308)
 for x in (6.774,15.443,23.81):
  for y in (13.332,21.516,31.153):
   kit.glow(s.cylinder('Linear downlight',x,y,3.21,.104,.082,'fffce8','Neon'),1.169,31)

def conference(s,x,y,axis,title):
 t=s.child(x,y,axis)
 wall(t,(-4.171,-2.484),(-3.972,-2.484),glass=True)
 wall(t,(-2.432,-2.484),(4.171,-2.484),glass=True)
 # The suite perimeter backs the whiteboard.
 wall(t,(-4.171,2.433),(4.171,2.433),finish='b3b1ab')
 for side in (-1,1):wall(t,(4.124*side,-2.484),(4.124*side,2.484),finish='afa9a5')
 t.box('Conference carpet',0,0,.007,8.156,4.868,.038,'66565d','Fabric')
 t.box('White conference top',0,0,.75,3.762,1.584,.086,'dbdbd6','SmoothPlastic',solid=True)
 for side in [-1,1]:
  t.cylinder('Bullnose',side*1.881,0,.751,1.584,.084,'dfdfda','SmoothPlastic',solid=True)
  t.box('Table leg',1.387*side,0,.043,.097,.924,.711,'686966','Metal')
  chair(t,side*2.986,0,1j*side,'313539','Meeting chair',True)
  for k in range(5):chair(t,(k-2)*.844,side*1.208,-side,'303638','Meeting chair',True)
 for x1 in (-1.229,0,1.229):
  t.cylinder('Cable port',x1,0,.836,.152,.022,steel)
  for k in range(4):t.rod('Data lead',(x1+k*.084,.159*sin(k*.374),.861),(x1+(k+1)*.084,.159*sin((k+1)*.374),.861),.017,ink)
 screen(t,3.989,0,1.139,2.083,1j)
 screen(t,-.555,2.315,1.051,2.611,-1,True)
 kit.sign(t,title,-2.647,-2.587,2.474,2.812)
 line_lights(t,0,0,8.15,4.808,3.267)
 kit.glow(t.cylinder('Conference lighting',0,0,3.165,.21,.081,'fffcf1','Neon'),1.17,21)

def quiet_desk(s,x,y,axis=1,pc=False):
 # Individual work surfaces meet at an angle, with no shared tabletop.
 from hitt_knowledge import computer
 t=s.child(x,y,axis)
 t.box('Maple study top',0,0,.724,1.261,.781,.052,'d6b98c','Wood',solid=True)
 t.box('Front edge',0,-.387,.726,1.222,.031,.045,'af875e','Wood')
 for side in (-1,1):
  t.box('Desk leg',.55*side,0,.022,.042,.632,.705,'626767','Metal')
 t.box('Cable trough',0,.29,.618,1.035,.117,.109,'595954','Metal')
 t.box('Outlet',.427,.26,.778,.224,.084,.017,'444647','Metal')
 chair(t,0,-.712,1,'4a7776' if pc else '4b5260','Study 520 seat')
 if pc:computer(t,0,.034)

def quiet_floor(s):
 # lib5.png. The west tables form two broken chains around the columns.
 # Offset the north ends to leave the existing stair and lift approaches clear.
 for x,y,angle in [
  (-20.9,36.4,.36),(-20.1,34.1,-.28),
  (-18.6,31.5,.54),(-21.1,30.1,.54),(-22.6,27.6,-.51),
  (-17.6,26.2,.69),(-19.7,23.4,.69),(-22.5,21.1,.69),
  (-15.26,20.23,-.62),(-16.96,17.2,-.35),(-19.8,16.2,.17),
  (-16.1,14.1,-.48),(-15.4,11.4,-.52)]:
  t=s.child(x,y,polar(angle))
  for d in (-1,1):
   quiet_desk(t,0,.447*d,-d)
  t.box('Felt screen',0,0,.779,1.19,.038,.295,'747f81','Fabric')
 # West perimeter. Alternate the facing of the chairs at the windows.
 for i,(x,y) in enumerate([(-26.7,31.4),(-25.3,33.1),(-26.4,27.4),(-26.6,23.2),
                            (-25.2,24.4),(-26.8,19.1),(-25.5,17.6),(-26.8,14.8),
                            (-26.7,11.4),(-25,12.6),(-23.5,11.4),(-22,12.6)]):
  kit.club(s,x,y,polar((.75 if i%2 else -.73)+.18),'485862',name='Window chair',seat=True)
  if i in (0,2,3,5,7,8,10):kit.bistro(s,x+.91,y+.48,.297,.512)
 # Four individual workstations in each of the two northern computer islands.
 for x in (-12.7,-20.4):
  for d in (-1,1):
   for a in (-1,1):quiet_desk(s,x+.689*a,41.21+.48*d,-d,True)
 for x,y in [(-25,8.35),(-20,8.35),(-24.7,2.55),(-19.92,2.55),(-8.07,2.58),(-10.34,12.68)]:
  for d in (-1,1):
   for a in (-1,1):quiet_desk(s,x+.679*a,y+.447*d,-d,y<4)
 for x,y,a in [(-12.2,7.89,.12),(-9.87,7.89,-.15),(-11.48,5.49,-.32),(-8.71,5.52,.32)]:
  quiet_desk(s,x,y,polar(a),True)
 for x in (-6.29,-4.44):
  for y in (3.21,5.16,7.11,9.06):
   kit.club(s,x,y,1 if x<-5 else -1,'4b5868',name='Quiet lounge seat',seat=True)
   if x<-5:kit.bistro(s,x+.92,y,.313,.545)
 for x in (-23.41,-10.74):
  for y in (4.92,17.55,28.72):
   s.box('Floor column',x,y,.023,.496,.573,4.285,'c8c5b0',solid=True)
 for x in (3.34,5.64,7.94):booth(s,x,15.967,-1)
 line_lights(s,-19.226,17.092,17.182,30.278,4.176)

def fifth(s):
 # A public exhibit inside the glass entrance, with closed archive storage.
 wall(s,(-10.743,16.933),(-10.743,37.391),h=4.311,finish='b88d60',material='Wood')
 wall(s,(-10.743,16.933),(-1.6,16.933),h=4.311)
 wall(s,(-1.6,16.933),(-1.6,25.559),h=4.311)
 wall(s,(-1.6,25.559),(9.46,25.559),h=4.311)
 wall(s,(-10.743,37.391),(-4.64,37.391),h=4.311,glass=True)
 wall(s,(-2.166,37.391),(3.993,37.391),h=4.311,glass=True)
 wall(s,(-4.64,37.391),(-2.166,37.391),z=2.627,h=1.664)
 wall(s,(3.993,37.391),(3.993,27.854),h=4.311)
 wall(s,(3.993,27.854),(9.46,27.854),h=4.311)
 wall(s,(9.46,16.933),(9.46,27.854),h=4.311)
 wall(s,(9.46,16.933),(11.063,16.933),h=4.311)
 wall(s,(11.063,13.48),(11.063,43.911),h=4.312,finish='d4d1bb')
 wall(s,(11.063,13.474),(29.809,13.474),h=4.315)
 wall(s,(-2.52,10.973),(-2.52,.24),h=4.313)
 wall(s,(-2.52,10.973),(.325,10.973),h=4.311,glass=True)
 wall(s,(2.477,10.973),(6.266,10.973),h=4.311,glass=True)
 kit.sign(s,'511    /    CONFERENCE',1.407,11.14,2.569,3.793,True)
 kit.table(s,1.57,5.483,3.296,1.492,walnut)
 screen(s,5.532,5.483,1.137,2.298,1j)
 wall(s,(8.418,10.973),(29.78,10.973),h=4.311)
 wall(s,(5.673,.419),(5.673,10.973),h=4.316)
 kit.sign(s,'501    /    SPECIAL COLLECTIONS',-3.397,37.538,2.704,6.916,True)
 kit.sign(s,'510    /    ADMINISTRATION',7.839,11.136,2.609,6.817,True)
 kit.sign(s,'520    /    QUIET STUDY',-14.895,13.722,2.55,5.263)
 # Display cases contain illustrative documents. No archive items reproduced.
 for y in (29.62,34.42):
  s.box('Exhibit plinth',-7.13,y,.024,1.214,3.246,.82,'845e3e','Wood',solid=True)
  s.box('Case liner',-7.13,y,.844,1.16,3.183,.057,'c6b997')
  s.box('Exhibit glass',-7.13,y,.904,1.148,3.17,.367,'b6d8d8','Glass',Transparency=.58)
  for side in (-1,1):
   s.box('Case rail',-7.13+side*.574,y,.896,.024,3.19,.042,'a3a29d','Metal')
   s.box('End rail',-7.13,y+side*1.579,.896,1.152,.026,.042,'a3a29d','Metal')
   for end in (-1,1):
    s.box('Glass corner',-7.13+side*.569,y+end*1.573,.938,.022,.022,.336,'afafa9','Metal')
  s.box('Exhibit caption',-6.598,y,.959,.025,.629,.195,'ede7da')
  s.label('Exhibit name','UNIVERSITY ARCHIVES',-6.578,y,1.016,.572,.079,'3e4244',axis=-1j)
  for i in range(4):
   t=s.child(-7.13,y+(i-1.5)*.719,polar(.18*(-1)**i))
   t.box('Archive folio',0,0,.905,.597,.449,.023,'e4ddcb')
   t.box('Exhibit card',.391,.161,.909,.161,.152,.023,'fbfaf1')
   for j in range(4):t.box('Print',0,.123-.058*j,.93,.418,.017,.015,'806c59')
 for y in (20.27,23.47):
  kit.table(s,-6.127,y,3.046,1.212,'b28e68')
 # Room 501's public gallery and its reading tables share this wall.
 kit.sign(s.child(-10.558,31.97,1j),'SPECIAL COLLECTIONS',0,0,2.482,4.371)
 kit.sign(s.child(-10.558,22.071,1j),'READING AREA',0,0,2.482,3.233)
 # Preserve a continuous public aisle from the south lifts to the west windows.
 s.box('Fifth floor carpet',-19.308,21.178,.003,17.778,41.677,.026,'60554c','Fabric')
 quiet_floor(s)

def study_bays(s):
 # lib4.png, crop (185,2250). Numbered rooms on both sides of the
 # west aisle. The stair landing and gallery remain on the existing grid.
 from hitt_knowledge import bench,chair as seat
 def room(x,y,axis,number,width,depth,round_table=False):
  t=s.child(x,y,axis)
  w,d=width/2,depth/2
  color='775681' if number<469 or number>480 else '944c62'
  wall(t,(-w,d),(w,d),finish='d3caba')
  for side in (-1,1):
   wall(t,(side*w,-d),(side*w,d))
  wall(t,(-w,-d),(-w+.26,-d),glass=True)
  wall(t,(-w+1.824,-d),(w,-d),glass=True)
  wall(t,(-w+.26,-d),(-w+1.824,-d),z=2.36,h=1.08)
  t.box('Study carpet',0,0,.017,width-.15,depth-.15,.032,color,'Fabric')
  t.box('Room marker',w-.66,-d-.073,1.283,.836,.107,.423,'323741','Metal')
  t.label('Study number',str(number),w-.66,-d-.14,1.36,.717,.245,'f6f2ea',face='Back')
  screen(t,0,d-.122,1.062,1.851,-1,True)
  if round_table:
   kit.bistro(t,.789,.312,.614)
   for i in range(4):
    v=polar(pi*.5*i+.39)
    seat(t,.789+.959*v.real,.312+.959*v.imag,1j*v,'4a4d6d')
  elif number in (469,471):
   bench(t.child(.094,.694,1j),3)
  elif number==496:
   bench(t.child(.343,.218),2)
  else:
   bench(t.child(.43,.531),2)
  t.box('Study light',0,0,3.276,1.47,.377,.073,'f6f4df','Neon')
 for n,y in [(493,30.046),(487,20.439),(481,9.786)]:
  room(-26.254,y,1j,n,5.273,3.921,True)
 # The pair closest to the landing share a partition. The longer
 # rooms toward the pond seat six apiece.
 for i,n in enumerate((457,459,461,463,465,467,469,471)):
  y=31.535-i*3.815
  room(-16.9 if i<6 else -18.434,y,1j,n,3.815,4.48 if i<6 else 5.819)
 room(-20.966,31.535,-1,496,3.652,3.815)
 for i,n in enumerate((460,462,464,466,468)):
  room(-7.427,23.87-i*3.815,1j,n,3.815,4.513)
 for i in range(5):
  bench(s.child(-20.74,27.72-i*3.815,1j),2)
 for y in (15.11,25.54):
  kit.bistro(s,-26.11,y,.57)
  for k in range(3):
   v=polar(k*2*pi/3)
   seat(s,-26.11+v.real*.936,y+v.imag*.936,1j*v,'57606b')
 # Keep the east corridor clear of the stair and the three service cores.
 for x in (-11.623,-3.56):
  for y in (7.232,14.663,22.144,29.644):
   pier(s,x,y)
 for x in (-5.384,-2.293,.822):
  booth(s,x,31.425,1)
 # Offset the shoreline lounges from the door to 471.
 for x in (-25.976,-9.063,-5.236):
  for d in (-1,1):
   chair(s,x+.788*d,1.378,1,'596584','Work seat')
  kit.bistro(s,x,1.723,.387,.514)
 for x in (4.908,9.677,14.446,19.215,23.984):
  booth(s,x,8.207,-1)
 for x in (3.49,8.998,14.516,20.034,25.552):
  quiet_pod(s,x,3.728)

def quiet_pod(s,x,y):
 # The 470 symbols show three separate work areas around a circular core.
 from hitt_knowledge import chair as seat
 t=s.child(x,y)
 t.cylinder('Study hub',0,0,.029,.613,.692,'3c4246')
 for i in range(3):
  q=t.child(0,0,polar(2*pi*i/3))
  q.box('Wing',0,.676,.727,1.309,.742,.059,'d6b58d','Wood',solid=True)
  q.box('Felt privacy fin',0,.325,.771,1.05,.061,.278,'554953','Fabric')
  q.box('Wing support',0,.904,.032,.082,.117,.713,'545659','Metal')
  seat(q,0,1.424,-1,'6a4151')
  q.cylinder('Power outlet',0,.437,.786,.138,.025,'36333a')

def digital_front(s):
 # lib4.png: the center's public edge follows the diagonal wing between
 # the south and north lifts. The studio equipment is outside this survey.
 points=[(-13.347,44.31),(-12.707,52.472),(-13.96,59.841),(-14.673,64.894),
         (-17.961,71.04),(-19.391,77.132)]
 for a,b in zip(points,points[1:]):
  wall(s,a,b,finish='c6b196')
 for (x,y),a,title in [
   ((-13.029,48.41),.078,'441B   /   PODCAST STUDIO'),
   ((-13.327,56.16),-.168,'425   /   DIGITAL EXPLORATION'),
   ((-16.29,67.92),-.491,'427   /   IMMERSION STUDIO')]:
  t=s.child(x,y,polar(pi/2+a))
  t.box('Studio jamb',0,-.098,.032,1.484,.132,2.482,'474542','Metal')
  t.box('Studio leaf',0,-.17,.039,1.272,.108,2.339,'937354','Wood')
  t.box('Door lite',-.318,-.23,.965,.293,.036,1.134,'3f5962','Glass')
  t.box('Door pull',.399,-.291,.947,.048,.103,.386,'bcbfb8','Metal')
  t.box('Room marker',1.485,-.124,1.393,1.27,.108,.419,'313a42','Metal')
  t.label('Room name',title,1.485,-.19,1.488,1.142,.176,'fbf7e9',face='Back')
 kit.sign(s.child(-12.925,52.271,1j),'DIGITAL EXPLORATION CENTER',0,0,2.73,4.912)
 for y in (50.514,59.835,63.773):
  x=-11.393 if y<57 else -12.13
  kit.club(s,x,y,-1j,'386775',name='Quiet chair',seat=True)
  kit.bistro(s,x,y+.957,.28,.515)

def quiet_north(s):
 digital_front(s)
 # The visitor map shows two curved bays between the digital studios
 # and the north stair. Maintain an open route on the west and east.
 from hitt_knowledge import bench,chair as seat
 for x,y,start in [(2.713,59.481,-.23),(12.684,72.574,1.307)]:
  for i in range(3):
   a=start+(i-1)*1.574
   q=s.child(x,y)
   q.ring('Curved study partition',0,0,.024,6.588,.156,1.187,'cbc1b1',n=10,start=a-.551,end=a+.551,solid=True)
   q.ring('Oak coping',0,0,1.21,6.588,.203,.047,'b88f64','Wood',n=10,start=a-.551,end=a+.551)
   for d in (-1,1):
    v=polar(a+d*.315)
    kit.club(q,5.553*v.real,5.553*v.imag,1j*v,'77505e',name='Quiet chair',seat=True)
    kit.bistro(q,4.763*v.real,4.763*v.imag,.314,.531)
  for k in (-1,1):
   quiet_pod(s,x+1.733*k,y+1.415*k)
 for x,y in [(-8.447,48.169),(-7.624,54.417),(-7.913,63.67),(-5.693,68.994),
             (7.562,48.31),(13.267,53.834),(18.841,59.415),(23.646,64.843)]:
  bench(s.child(x,y,polar(pi/4)),2)
 for x,y in [(1.635,45.449),(1.589,71.61),(8.053,81.82),(13.416,82.04),(17.709,81.81),(22.659,82.266)]:
  quiet_pod(s,x,y)
 for x,y,a in [(-4.87,77.37,-.55),(.126,80.357,-.41),(4.553,83.67,-.19),(9.84,87.808,.08),(15.22,87.446,.19),(20.328,87.372,.52)]:
  bench(s.child(x,y,polar(a)),2,True,True)
 for x,y in [(21.468,71.713),(22.051,77.353),(25.813,82.937),(24.506,98.17),(24.613,104.257)]:
  for d in (-1,1):
   kit.club(s,x+d*.794,y,1,'426480',name='Quiet chair',seat=True)
  kit.bistro(s,x,y+.601,.328,.512)
 kit.sign(s,'470    /    QUIET STUDY',.237,6.444,2.57,4.69,True)

def commons360(s):
 # UCF lib3.png crop (774,2245). The A–E and J–N rooms face
 # opposite sides of the open pods. The entrance is at the NW return.
 t=s.child(17.34,21.973)
 t.box('Study commons carpet',0,0,.01,24.754,30.68,.027,'57545b','Fabric')
 # Short public approach to the 375B frontage outside the Commons.
 # The room itself stays closed. The neighboring conference room remains intact.
 wall(s,(4.87,7.31),(4.87,8.014),glass=True)
 wall(s,(4.87,10.391),(4.87,30.482),glass=True)
 wall(s,(4.87,8.014),(4.87,10.391),z=2.5,h=.948)
 kit.sign(s.child(4.758,9.249,1j),'375B',0,0,2.592,1.561)
 t=s.child(7.224,11.345,-1)
 t.box('Service frame',0,0,.037,1.662,.172,2.438,'554c4b','Metal')
 t.box('Service door',0,.106,.057,1.431,.081,2.239,'9b7754','Wood')
 t.box('Door pull',-.46,.186,1.092,.154,.095,.085,'bdb9b0','Metal')
 t.box('Room plate',.989,.108,1.375,.413,.106,.264,ink)
 t.label('Room','375B',.989,.172,1.423,.361,.144,'faf8e2')
 # The visitor map shows a second exit beside 360N, facing Puff stairs.
 wall(s,(25.85,7.31),(28.109,7.31),glass=True)
 wall(s,(28.109,7.31),(29.719,7.31),z=2.477,h=.971)
 kit.sign(s,'360   /   STUDY COMMONS',27.747,7.159,2.588,3.636)
 wall(s,(4.87,33.373),(4.87,36.621),glass=True)
 wall(s,(4.87,36.621),(29.7,36.621),glass=True)
 wall(s,(4.87,7.31),(25.85,7.31))
 kit.sign(s.child(4.719,31.927,1j),'360   /   STUDY COMMONS',0,0,2.53,5.763,True)
 conference(s,7.42,23.944,1j,'360F')
 conference(s,7.42,15.602,1j,'360H')
 from hitt_knowledge import chair as seat,bench
 def bay(x,y,axis,letter,w=3.608):
  u=s.child(x,y,axis)
  # The screen faces the two pairs. Leave an offset entrance beside them.
  wall(u,(-w/2,1.926),(w/2,1.926))
  for d in (-1,1):wall(u,(d*(w/2-.036),-1.926),(d*(w/2-.036),1.926),th=.071)
  wall(u,(-w/2,-1.926),(.075,-1.926),glass=True)
  u.box('Study room rug',0,0,.031,w-.11,3.788,.026,'5b5668','Fabric')
  u.box('Team table',0,.399,.728,.856,1.644,.061,'e3dfd3',solid=True)
  for d in (-1,1):
   u.box('T-rest',0,.399+d*.675,.054,.612,.069,.674,steel,'Metal')
   for j in (-1,1):seat(u,d*.786,.399+.441*j,1j*d,'45728a',True)
  screen(u,0,1.805,1.141,1.363,-1)
  kit.sign(u,'360'+letter,-.746,-2.033,2.339,1.226)
  kit.glow(u.box('Study task light',0,0,3.266,1.31,.423,.045,'fff7e8','Neon'),.52,13)
 for i,letter in enumerate('JKLMN'):bay(11.755+3.608*i,9.236,-1,letter)
 for i,letter in enumerate('EDCB'):bay(11.755+3.608*i,26.092,1,letter)
 bay(12.036,30.012,-1,'A',4.164)
 # Three bow-tie groups. Two three-way shared desks meet at a flush edge.
 for x,y in [(14.183,14.661),(21.35,14.661),(17.77,20.348)]:
  u=s.child(x,y)
  for d in (-1,1):
   q=u.child(1.29*d,0,d)
   q.cylinder('Shared hub',0,0,.033,.217,.701,'75736d')
   q.cylinder('Pod core',0,0,.723,1.284,.059,'c8a675','Wood',solid=True)
   q.cylinder('Pod socket',0,0,.783,.145,.026,'5a5957')
   for j in range(3):
    a=q.child(0,0,polar(pi/2+j*2*pi/3))
    a.box('Work leaf',0,-.634,.721,1.053,.632,.063,'dfc297','Wood',solid=True)
    a.box('Desk brace',0,-.715,.06,.074,.071,.674,'736b60','Metal')
    seat(a,0,-1.239,1,'376b84')
   q.box('Bridge',-.962,0,.723,.656,.702,.059,'dfc297','Wood',solid=True)
 for y in (22.87,30.769):bench(s.child(26.039,y,1j),4,True)
 for y in (15.056,19.534,25.891,31.857):
  bench(s.child(28.935,y),1,True)
 for x,n in ((16.261,4),(24.141,6)):bench(s.child(x,35.914),n,False)
 for x,y in [(16.368,31.473),(21.654,31.473),(22.25,20.332)]:
  kit.bistro(s,x,y,.49)
  for d in (-1,1):seat(s,x,y+.857*d,-d,'547589')
 for x,y in [(19.01,31.717),(28.849,12.698)]:
  kit.bistro(s,x,y,.361,.549)
  for j in range(3):
   v=polar(pi*2*j/3+.432)
   kit.club(s,x+1.025*v.real,y+1.025*v.imag,1j*v,'845766',seat=False)
 for x,y in [(11.07,20.301),(21.436,22.759),(20.632,28.883)]:pier(s,x,y)
 line_lights(s,18.82,22.981,20.611,25.687)
 for x in (13.682,19.783,26.119):
  for y in (17.512,29.815):kit.glow(s.cylinder('Study light',x,y,3.121,.216,.126,'fff6db','Neon'),.728,26)

def instruction(s):
 # Classroom 170 contains collaborative islands. 175 is shown in its 40-station
 # computer configuration. The teaching layouts are representative.
 for y in [84.973,94.564]:wall(s,(-.816,y),(10.218,y),glass=y>90)
 wall(s,(-.816,84.973),(-.816,94.564),glass=True)
 wall(s,(10.218,84.973),(10.218,86.632))
 wall(s,(10.218,88.587),(10.218,94.564))
 kit.sign(s.child(10.336,87.631,-1j),'170   /   INSTRUCTION',0,0,2.47,4.755,True)
 for x in (1.92,6.826):
  for y in (87.619,91.668):
   t=s.child(x,y)
   for j in range(4):
    a=polar(pi/2*j)
    r=t.child(*xy(.81*a),a*1j)
    r.box('Training desk',0,0,.722,1.222,.618,.077,'deded9','SmoothPlastic',solid=True)
    for d in [-1,1]:r.cylinder('Desk support',d*.471,0,.036,.054,.689,'909389')
    chair(r,0,-.702,1,'70976a' if j%2 else '468897','Instruction seat')
 screen(s,4.389,85.109,1.14,2.297)
 s.box('Teaching carpet',4.675,89.76,.003,10.756,9.42,.027,'786e69','SmoothPlastic')
 pier(s,4.412,89.602)
 wall(s,(13.261,91.588),(13.261,99.196),glass=True)
 wall(s,(13.261,101.266),(13.261,101.683),glass=True)
 wall(s,(22.977,91.588),(22.977,101.683))
 for y in (91.588,101.683):wall(s,(13.261,y),(22.977,y))
 kit.sign(s.child(13.099,100.206,1j),'175    /    INSTRUCTION',0,0,2.413,4.385,True)
 screen(s,18.288,101.557,1.037,2.47,-1)
 pier(s,13.625,96.439)
 s.box('Projector rail',18.241,98.16,2.826,.097,.135,.497,'8b908e','Metal')
 s.box('Projector',18.241,98.16,2.783,.556,.527,.158,'d6d6cd','SmoothPlastic')
 s.rod('Projector lens',(18.372,98.405,2.852),(18.372,98.461,2.852),.101,'444744')
 s.box('Computer classroom carpet',18.181,96.686,.013,9.51,9.784,.036,'5b5356','Fabric')
 for j in range(5):
  for x in (15.913,20.304):
   t=s.child(x,93.027+j*1.512)
   t.box('Computer row',0,0,.763,3.424,.64,.064,'e5e4df','SmoothPlastic',solid=True)
   for d in (-1,1):t.box('Table trestle',d*1.519,0,.023,.072,.555,.761,'5b5d5e','Metal')
   for i in range(4):
    a=t.child((i-1.5)*.829,0)
    a.box('Display base',0,.127,.829,.078,.121,.287,'373a39','Metal')
    a.box('Teaching display',0,.127,1.047,.657,.079,.389,'292c2c')
    a.box('Display face',0,.086,1.066,.613,.025,.343,'273645','Glass')
    a.box('Keyboard',0,-.137,.829,.395,.174,.038,ink)
    chair(a,0,-.602,1,ink,'Instruction 175 seat',True)
 for x in (4.466,18.239):
  y=89.784 if x<9 else 96.593
  line_lights(s,x,y,9.462,9.62,3.254)
  for dx in [-2.44,2.44]:kit.glow(s.cylinder('Instruction light',x+dx,y,3.167,.149,.11,'fff4cc','Neon'),1.387,26)
 for j in range(3):booth(s,-3.922,94.63+3.199*j,-1j)
