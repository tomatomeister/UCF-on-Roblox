"""Mensa Lane from Tower IV's corner to the north end of Tower III.
Compare references/mensa-lane.json. Site geometry in metres. Curb profiles,
utility poles, color matching and service bay limits are visual estimates.
"""
from math import pi,sin,cos
from random import Random
import shapely as S
from shapely.ops import substring
from shapely.affinity import affine_transform
from commons_geometry import xy,polar,rgb
import florida
from tower_shell import transform
from tower_court import shrub,tuft,sweep

yellow='e6ab49'
concrete='b4afa2'
steel='5f6263'
pale='e7dfcc'
light='eeefdc'
black='222723'
bay_o=5.8-73.60j
bay_u=complex(40.23,23.34)/abs(complex(40.23,23.34))
def affine(g,o,u):return affine_transform(g,[u.real,-u.imag,u.imag,u.real,o.real,o.imag])
def lane(g):return affine(g,bay_o,bay_u)

def wall(s,g,width,h,color,name,z=0,mat='Concrete',solid=False):
 for l in S.get_parts(g):
  if l.geom_type!='LineString':continue
  for a,b in zip(l.coords,l.coords[1:]):
   a,b=complex(*a),complex(*b);w=abs(b-a)
   if w<.036:continue
   s.box(name,*xy((a+b)*.5),z,w+.029,width,h,color,mat,axis=(b-a)/w,solid=solid)

def road_shape(road):
 from mensa_walk import bend
 road=bend(road)
 trunk=substring(road,9.213,road.length-8.401)
 # Curbside parallel service stalls and the small flares at both ends.
 pullout=lane(S.Polygon([(5.054,2.66),(5.054,3.21),(6.976,3.531),(8.476,5.333),(9.091,5.638),
   (9.599,5.715),(27.026,5.715),(27.553,5.601),(28.211,5.137),(29.776,3.636),(30.442,3.312),
   (31.272,3.271),(31.272,2.66)]))
 asphalt=trunk.buffer(3.259,cap_style='flat',join_style='round',quad_segs=18).union(pullout)
 # Blend the broader curb-to-curb width into the campus-wide service roads.
 for line in [road,S.LineString(list(road.coords)[::-1])]:
  a,b=complex(*line.coords[0]),complex(*line.interpolate(10.2).coords[0])
  v=(b-a)/abs(b-a)
  asphalt=asphalt.union(affine(S.Polygon([(0,-2),(9,-3.259),(10.45,-3.259),(10.45,3.259),(9,3.259),(0,2)]),a,v))
 return trunk,asphalt

def garage_approach(s,paths,face):
 # Garage E. The crossing is the whole of w1416775260, not the
 # four-metre strip where the old generic road intersected the walk.
 from mensa_walk import east_sidewalk
 crossing=paths['w1416775260']
 a,b=map(lambda p:complex(*p),(crossing.coords[0],crossing.coords[-1]))
 u=(b-a)/abs(b-a)
 half=abs(b-a)/2
 mid=(a+b)/2
 t=s.child(*xy(mid),u)
 def region(points):return affine(S.Polygon(points),mid,u)
 driveway=paths['w304987983']
 assert 5.3<half<5.6 and crossing.intersects(driveway)
 # Taper back to the through road. Two reveals in the closed garage
 # facade flank the centre pier about 1 m east of the crossing midpoint.
 drive=region([(-half,1.38),(-half,-1.32),(-4.34,-2.59),(-3.94,-3.67),
               (-4.28,-4.62),(-6.38,-6.51),(-6.38,-8.45),(7.74,-8.45),
               (7.74,-6.10),(6.64,-5.30),(5.77,-4.31),(half,-2.93),(half,1.27)])
 face(drive,.103,'686a68','Asphalt')
 # Bring both sidewalks out to the edge of the asphalt. Keep the
 # original western corner paving and meet it at the end of the bend.
 west=substring(paths['w1416775259'],paths['w1416775259'].length-30.7,paths['w1416775259'].length)
 east=transform(east_sidewalk(transform(paths['w1416775261']).coords),False)
 walk=S.union_all([sweep(west,2.37),sweep(east,2.37),
     affine(S.box(-half-2,-1.31,-half+.05,1.23),mid,u),
     affine(S.box(half-.05,-1.31,half+2,1.23),mid,u)]).difference(drive)
 face(walk,.136,'cfc9ba')
 for line in (west,east):
  for j in range(1,int(line.length/2.26)):
   d=j*2.26
   p=complex(*line.interpolate(d).coords[0])
   v=complex(*line.interpolate(d+.04).coords[0])-p
   if abs(v)<.01 or abs(p-mid)<6.6:continue
   v/=abs(v)
   s.box('Garage walk joint',*xy(p),.125,.022,2.28,.018,'a59e90',axis=v,CastShadow=False)
 for j in range(12):
  x=(j-5.5)*(2*half-.45)/12
  t.box('Garage zebra',x,0,.102,.417,2.36,.019,'e5e0d2','SmoothPlastic',CastShadow=False)
 for side in [-1,1]:
  x=side*(half+.384)
  t.box('Drive warning strip',x,0,.129,.591,2.269,.034,'a95943','Pavement')
  for i in range(4):
   for j in range(15):
    t.cylinder('Drive stud',x+(i-1.5)*.132,(j-7)*.149,.159,.074,.018,'cb7755','Concrete')
 # Paint ends short of the crossing. Keep the pedestrian corridor free.
 for offset in (-.077,.077):
  t.box('Garage divider',.92+offset,-4.01,.102,.096,4.86,.018,'e9bc55','SmoothPlastic',CastShadow=False)
 for pts in [[(-half,-1.32),(-4.34,-2.59),(-3.94,-3.67),(-4.28,-4.62),(-6.38,-6.51)],
             [(half,-1.32),(half,-2.93),(5.77,-4.31),(6.64,-5.30),(7.74,-6.10)]]:
  line=S.LineString(pts)
  wall(t,line,.35,.064,'968e80','Drive gutter',.062)
  wall(t,line,.157,.148,yellow,'Drive return',.083)

def paving(s,paths,fill,layer):
 def face(p,z,c,m='Concrete'):
  p=S.set_precision(p,.002).simplify(.019)
  for a in S.get_parts(S.make_valid(p.buffer(-.002,join_style='mitre').buffer(.002,join_style='mitre'))):
   if a.geom_type=='Polygon' and a.area>.01:fill(transform(a),z,.092,c,m,.02)
 road=paths['w157935030']
 trunk,asphalt=road_shape(road)
 face(asphalt,.078,'92918e','Asphalt')
 layer.add('Mensa aggregate',asphalt.simplify(.015),.086,'Aggregate',2.223,'d3d1cc',.529)
 crossings=[paths['w479401357'],paths['w479401358']]
 gaps=S.union_all([line.buffer(1.913) for line in [*crossings,paths['w157935031'],paths['w1005465952']]])
 # Road meets broader existing entrances beyond this registration area.
 for p in [S.Point(trunk.coords[idx]) for idx in [0,-1]]:gaps=gaps.union(p.buffer(12.42))
 curb=asphalt.boundary.difference(gaps)
 gray=lane(S.box(9.092,5.213,27.54,6.084))
 wall(s,curb,.404,.051,'8b8476','Gutter',.048)
 wall(s,curb.difference(gray),.173,.142,yellow,'Yellow curb',.063)
 wall(s,curb.intersection(gray),.171,.138,concrete,'Service curb',.063)
 # Open up the curb return where the footpaths meet each ramp. OSM trace
 # places both crossings oblique to the road. Anchor to that alignment.
 for index,line in enumerate(crossings):
  a,b=complex(*line.coords[0]),complex(*line.coords[-1])
  u=(b-a)/abs(b-a)
  clear=S.LineString([xy(a),xy(b)]).intersection(asphalt.buffer(-.234))
  start,end=complex(*clear.coords[0]),complex(*clear.coords[-1])
  assert 5.69<abs(start-end)<7.92,(index,start,end)
  for j in range(7):
   p=start+(end-start)*(j+.5)/7
   rect=affine(S.box(-.186,-1.398,.186,1.398),p,u)
   assert asphalt.covers(rect),('crossing',index,j)
   s.box('Mensa zebra',*xy(p),.081,.372,2.796,.021,'e0ddcf','SmoothPlastic',axis=u,CastShadow=False)
 stops=[sweep(paths[n],width) for n,width in [
  ('w208579790',2.452),('w479401356',2.368),('w479401355',3.317),
  ('w1416775255',1.976),('w1416775265',2.373),('w1416775266',2.542),
  ('w1416775259',1.973),('w1416775256',1.958)]]
 steps=affine(S.box(-3.164,-1.467,3.162,1.317),shelterpos,shelteraxis)
 apron=lane(S.Polygon([(6.26,3.342),(6.639,7.91),(27.344,7.948),(31.32,5.643),(32.028,3.16)]))
 relief=S.union_all([crossings[0].buffer(1.73,cap_style='round'),crossings[1].buffer(1.676),
     paths['w157935031'].intersection(S.box(39,-49,54,-42)).buffer(1.274)])
 from mensa_walk import rel
 corner=S.Polygon(rel([-3+7.34j,1.55+7.34j,1.55+3j,12.5+1.21j,12.5-2.5j,-3-2.5j]))
 # Link the w208579788 crosswalk spur to the outside bend. The campus path
 # beneath it is narrower and lower than the curb ramp.
 spur=S.LineString([(-8.738,-91.711),(-5.55,-90.94)]).buffer(1.162)
 pathsides=S.union_all([*stops,steps,apron,relief,corner,spur]).difference(asphalt).intersection(S.box(-20,-99.057,60.782,42.85))
 # Concrete continues to the bottom of each curb cut. Avoid any exposed seam.
 gapslab=trunk.buffer(4.721,cap_style='flat').difference(asphalt).intersection(gaps)
 pathsides=pathsides.union(gapslab)
 face(pathsides,.122,'d1cdc1')
 face(pathsides.intersection(relief),.134,'c6beb1')
 # Weathered square blocks in narrow strips by the ramp and west walk.
 head=trunk.buffer(4.539,cap_style='flat').difference(asphalt).intersection(S.box(-8,-84,11,-64))
 tail=S.Polygon([(45.683,-34.261),(48.978,-34.609),(50.416,21.271),(46.891,21.153)])
 paver=head.difference(pathsides).union(tail.intersection(trunk.buffer(4.629)).difference(asphalt)).difference(gaps)
 face(paver,.121,'9e9182','Pavement')
 layer.add('Mensa edge',paver.simplify(.032),.132,'Pavers',1.414,'b5a28d')
 for key,pitch in [('w1416775266',2.443),('w1416775265',2.447),('w208579790',1.968),('w1416775255',2.269)]:
  l=paths[key]
  for j in range(1,round(l.length/pitch)):
   p=complex(*l.interpolate(j*pitch).coords[0])
   u=complex(*l.interpolate(j*pitch+.051).coords[0])-p
   if not abs(u):continue
   u/=abs(u)
   if p.imag>42.44:continue
   seg=S.LineString([xy(p-u*1.239j),xy(p+u*1.239j)])
   wall(s,seg.intersection(pathsides).difference(relief),.022,.018,'9e9687','Saw cut',.112)
 garage_approach(s,paths,face)
 service(s,asphalt)
 return pathsides,asphalt

def lettering(t,x,y,txt):
 panel=t.box('Service stencil',x,y,.082,1.832,2.135,.029,'44484a','Asphalt',axis=-1j,CastShadow=False)
 canvas=dict(Face='Top',CanvasSize=[288,336],LightInfluence=.91,MaxDistance=236)
 text=dict(Text=txt,TextSize=75,TextScaled=True,TextColor3=rgb('ecead9'),Font='GothamBold',
    BackgroundTransparency=1,Size={'UDim2':[[.954,0],[.914,0]]},Position={'UDim2':[[.023,0],[.043,0]]})
 panel['Children']=[dict(Name='Traffic stencil',ClassName='SurfaceGui',Properties=canvas,Children=[
   dict(ClassName='TextLabel',Name='Parking restrictions',Properties=text)])]
def service(s,asphalt):
 t=s.child(*xy(bay_o),axis=bay_u)
 for x in [10.071,18.247,26.423]:
  assert asphalt.contains(lane(S.box(x-.061,3.356,x+.061,5.425)))
  t.box('End of bay',x,4.405,.079,.113,2.087,.024,light,'SmoothPlastic',CastShadow=False)
 for x in [10.071,18.247]:lettering(t,x+1.334,4.37,'SERVICE\nVEHICLE\nONLY')
 for d in [1,-1]:
  p=10.071 if d==1 else 26.423
  for a,b in [((0,3.188),(-2.957*d,3.188)),((0,5.268),(-2.957*d,3.188)),((-.294*d,3.188),(-1.487*d,4.117))]:
   t.rod('Taper',(p+a[0],a[1],.093),(p+b[0],b[1],.093),.019,yellow,'SmoothPlastic',False,.086,CastShadow=False)

shelterpos=-5.749-70.012j
shelteraxis=polar(.958)
def shelter(s):
 q=s.child(*xy(shelterpos),axis=shelteraxis)
 q.box('Shelter pad',0,0,.038,5.783,2.246,.106,'cec9bb')
 # Segmented shallow crown and rounded top corners under a gold fascia.
 for i in range(-6,7):
  x=i*.413
  h=.178*(1-(x/2.676)**2)
  q.box('Shelter roof',x,0,2.737+h,.419,2.18,.081,'dfdfd4','Metal')
  q.box('Shelter lining',x,0,2.651,.414,2.084,h+.086,'cfaa58','Metal')
 for k in [-1,1]:
  q.box('Gold fascia',0,k*1.071,2.607,5.564,.126,.238,'dea63b','Metal')
  q.box('Fascia lip',0,k*1.081,2.803,5.572,.128,.044,'efce75','Metal')
  q.box('End fascia',k*2.726,0,2.608,.126,2.091,.237,'d19b33','Metal')
  for dx in [.831,2.358]:
   x=k*dx
   q.box('Shelter upright',x,.331,.135,.102,.129,2.498,black,'Metal',solid=True)
   q.box('Post shoe',x,.331,.145,.216,.256,.047,'454744','Metal')
   q.box('Roof frame',x,0,2.557,.099,1.911,.125,'313a35','Metal')
   q.rod('Shade support arm',(x,.324,2.076),(x,-.682,2.596),.049,black)
  p=q.child(k*1.594,.331)
  p.box('Side glass',0,0,.652,1.411,.029,1.431,'92aaa9','Glass',Transparency=.741)
  p.box('Midrail',0,0,.646,1.513,.073,.066,black,'Metal')
  for j in range(13):
   def arc(x):
    a=pi*x/13
    return .704*cos(a),0,1.776+.587*sin(a)
   p.rod('Arched light',arc(j),arc(j+1),.048,black)
  p.box('Shelter return',k*.731,-.375,.174,.079,.81,.078,black,'Metal')
  p.box('End pier',k*.731,-.794,.145,.073,.089,1.677,black,'Metal',solid=True)
  p.box('Wind screen',k*.731,-.381,.268,.03,.741,1.584,'99b2b9','Glass',Transparency=.752)
 # Original map artwork. No timetable or implied current shuttle service.
 q.box('Notice frame',0,.33,.673,1.588,.144,1.705,black,'Metal',solid=True)
 for k in (-1,1):
  p=q.child(0,.331,k)
  p.box('Map panel',0,-.083,.768,1.473,.035,1.512,'ead8aa','SmoothPlastic')
  p.box('Campus key',0,-.109,.81,1.4,.022,.226,'246763','SmoothPlastic')
  p.label('Shuttle stop','KNIGHTS PLAZA',0,-.137,2.029,1.237,.177,'6a4f3a','GothamBold','Back')
  p.label('Tower name','TOWER III',0,-.14,.859,1.247,.14,'f2efe6','GothamBold','Back')
  for j in range(16):
   def v(n):
    a=n*pi/8
    return .38*cos(a),-.121,1.533+.316*sin(a)
   p.rod('Route',v(j),v(j+1),.037,'557977','SmoothPlastic')
  for j in range(5):
   x,y,h=v(j*3)
   p.box('Stop dot',x,y-.017,h-.034,.069,.029,.076,'935632')
 for i in range(5):
  p=q.child((i-2)*.853,-.144,-1)
  p.box('Shuttle seat',0,0,.533,.834,.427,.094,'242e29','Metal',solid=True,cls='Seat')
  p.box('Shuttle rail',0,0,.43,.883,.11,.11,'38453a','Metal')
  if i%2==0:
   p.box('Bench pedestal',0,0,.144,.084,.087,.382,'39413d','Metal')
   p.box('Bench leg',0,0,.145,.176,.271,.04,'252d2a','Metal')
 for x in [-2.083,2.083]:
  q.rod('Bench end',(x,-.321,.592),(x,-.321,.807),.042,'3c443f')
  q.rod('Bench arm',(x,-.322,.804),(x,.072,.804),.043,'3c443f')
  q.rod('Bench end',(x,.072,.599),(x,.072,.807),.042,'3c443f')
 # Blue-light tower left of the path. This model has no calling function.
 p=s.child(-3.645,-67.19,polar(.274))
 p.box('Marker base',0,0,.024,.403,.384,.108,'878777')
 p.box('Emergency marker',0,0,.131,.318,.273,2.96,'d6bc80','Metal',solid=True)
 p.box('Lamp bezel',0,0,3.056,.362,.299,.107,'3b4342','Metal')
 p.cylinder('Blue beacon',0,0,3.142,.162,.081,'405fd9','Neon')
 for k in [-1,1]:
  q=p.child(0,0,k)
  q.box('Call box',0,-.148,1.016,.221,.063,.636,'50544a','Metal')
  q.box('Plate',0,-.181,1.073,.166,.023,.482,'9f9c8e','Metal')
  q.box('Call point',0,-.195,1.178,.083,.023,.078,'a63d35')
  for i,c in enumerate('EMERGENCY'):
   q.label('Marker letter',c,0,-.169,2.81-i*.136,.188,.123,'332d26','GothamBold','Back')

def hydrant(t):
 for h,d,length,c in [(.04,.396,.139,'9d8841'),(.174,.246,.163,'e2bd55'),(.325,.296,.069,'c2a555'),(.384,.211,.269,'d6b446'),(.635,.349,.057,'b29638'),(.688,.303,.106,'68a571')]:
  t.cylinder('Hydrant body',0,0,h,d,length,c)
 for i in range(8):
  x,y=xy(polar(i*pi/4)*.161)
  t.cylinder('Hydrant nut',x,y,.16,.041,.052,'705c3c')
 t.ball('Hydrant dome',0,0,.776,.281,.295,.192,'57925c','Metal')
 t.cylinder('Cap nut',0,0,.842,.093,.087,'a99c61')
 for v in [1,1j,-1j]:
  p=t.child(0,0,v)
  p.rod('Hydrant spout',(0,0,.495),(0,-.193,.495),.142,'d6b345')
  p.rod('Hose cap',(0,-.175,.495),(0,-.239,.495),.17,'4e8f60')
  p.rod('Hex end',(0,-.237,.495),(0,-.258,.495),.069,'38693f')
def scooter(t,tilt):
 # Small docked scooter, no independently moving parts.
 t=t.child(0,0,polar(tilt))
 for y in [-.424,.423]:
  t.rod('Rubber wheel',(-.038,y,.251),(.038,y,.251),.232,'1c1c1d','Rubber')
  t.rod('Hub',(-.046,y,.251),(.046,y,.251),.15,'646668')
 t.box('Footboard',0,-.051,.267,.201,.646,.079,'3d4141','Metal')
 for j in [-1,1]:
  t.box('Reflector',j*.101,-.073,.273,.024,.51,.058,'9e4647')
  t.rod('Fork',(j*.064,.434,.252),(j*.036,.402,.446),.029,'5f6362')
 t.rod('Stem',(0,.422,.41),(0,.227,1.271),.061,'353b38')
 t.rod('Neck',(0,.343,.762),(0,.273,1.034),.069,'bc4948')
 t.rod('Handlebar',(-.271,.227,1.271),(.271,.227,1.271),.04,'303432')
 for k in (-1,1):t.rod('Grip',(.166*k,.227,1.271),(.293*k,.227,1.271),.063,'171b1b')
def rack(t):
 t.box('Docking pad',0,0,.03,4.368,1.193,.105,'a7a398')
 for i in range(5):
  p=t.child(-1.339+i*.712,.042)
  p.box('Dock column',0,.196,.127,.127,.16,.874,'555c5b','Metal',solid=True)
  p.box('Dock hood',0,.17,1,.206,.227,.054,'293d3a','Metal')
  p.box('Latch',.116,.166,.87,.227,.278,.099,'9d9d8f','Metal')
  p.box('Safety strip',0,.108,.838,.137,.021,.094,'d8b272','Metal')
  if i==1:scooter(p.child(.279,-.333),.105)
 q=t.child(-1.926,.21)
 q.box('Dock terminal',0,0,.11,.41,.354,1.46,'3e4a47','Metal')
 q.box('Dock sign',0,-.191,1.108,.413,.063,.661,'bd5353','Metal')
 q.label('Identifier','RIDE',0,-.231,1.349,.35,.126,'fbf3d7','GothamBold','Back')

def planters(s,paths,asphalt,walk):
 rng=Random(172113)
 t=s.child(*xy(bay_o),axis=bay_u)
 for i in range(7):
  x=3.36+5.882*i
  p=bay_o+bay_u*complex(x,-3.856)
  florida.plant(s,*xy(p),5.378+.47*(i%3),3.694+.227*(i%2),'Myrtle',43+i)
  for k in [-1,1]:shrub(t,x+k*1.326,-3.796,rng,rng.uniform(.41,.65))
 for i in range(66):
  x=2.261+i*.61
  shrub(t,x,-6.958,rng,rng.uniform(.81,1.006))
 for x in (12.85,24.249):
  p=t.child(x,9.439,-1j)
  p.cylinder('Post',0,0,.1,.043,2.343,'6f706a')
  p.box('Service post sign',0,0,1.984,.347,.052,.484,'e8e2d1','Metal')
  p.label('Service restrictions','SERVICE\nONLY',0,-.034,2.095,.321,.24,'943934','GothamBold','Back')
 for x,y in [(3.575,6.121),(1.936,5.732),(33.41,6.882),(35.129,6.744)]:
  shrub(t,x,y,rng,1.311)
 for x,y in [(33.155,-49.231)]:
  # Trimmed shrubs border the path behind the service stalls.
  for j in range(11):
   pt=S.Point(x-.337*j,y-.182*j)
   if pt.distance(walk)<.53 or pt.distance(S.Point(33.871,-49.587))<1.124:continue
   shrub(s,pt.x,pt.y,rng,.786)
 hydrant(s.child(33.871,-49.587,polar(.727)))
 rack(s.child(35.086,-44.966,polar(-.054)))
 for y in [-32.143,-20.162,-7.722,6.109,18.162]:
  florida.plant(s,47.382,y,7.54+rng.random()*2.272,4.581+rng.random()*.682,'Fan',278+round(y))
 for j in range(84):
  y=-35.787+.693*j
  if -29.321<y<-23.408:continue
  shrub(s,46.908+.035*(y+23.118),y,rng,rng.uniform(.67,.973))
  if j%3==0:tuft(s,43.189+.005*(y+23.118),y,.074,rng,.669)
 for x,y in [(-10.212,-82.42),(-9.87,-76.29),(-4.914,-79.438)]:
  pt=S.Point(x,y)
  if pt.distance(asphalt)<.63 or pt.distance(walk)<.5:continue
  florida.plant(s,x,y,5.26,3.92,'Myrtle',round(132-y))
def build(s,paths,layer,fill):
 walk,asphalt=paving(s,paths,fill,layer)
 planters(s,paths,asphalt,walk)
 shelter(s)
