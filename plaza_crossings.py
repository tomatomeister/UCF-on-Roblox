"""Gemini Boulevard North, Knights Plaza approaches.

OSM fixes the carriageways and the two crossings. Curb and median dimensions
come from a scale comparison of the aerial and the arena approach photograph.
All furniture and signals are visual estimates, in the plaza coordinate frame.
"""
from math import ceil,pi
from random import Random
import shapely as S
import grades
from commons_geometry import polar,xy
from plaza_landscape import tuft

carriageways=('w140302118','w548603149','w1074982793')
crossings=('w1312695362','w338566481')
width=8.238
paint='e6e2d6'
cream='bcb6a9'
iron='393c3e'
def corridor(k,g,kp):
 if k not in carriageways:return g
 # Replace only the piece inside the area of the measured comparison.
 return g.difference(kp.transform(S.box(-65.8,-57.44,65.8,-26.31)))

def signal(q,name,arm,span):
 # Local +X is the direction of the arm and -Y faces approaching traffic.
 q.cylinder('Signal footing',0,0,.087,.679,.427,'9b9589','Concrete',solid=True)
 q.cylinder('Signal mast',0,0,.358,.282,7.262,iron,solid=True)
 for i in range(7):
  v=polar(i*2*pi/7)
  q.cylinder('Anchor bolt',*xy(v*.213),.517,.038,.089,'6c6862')
 q.cylinder('Mast collar',0,0,.461,.495,.083,'444842')
 q.cylinder('Pole cap',0,0,7.59,.322,.112,'252a2a')
 q.cylinder('Peak',0,0,7.691,.198,.071,'4f5353')
 q.rod('Signal arm',(0,0,6.718),(arm,0,6.978),.217,iron,'Metal')
 for x in span:
  z=6.696+.26*(x/arm)
  t=q.child(x,-.193,1,z)
  t.box('Signal housing',0,0,-.766,.48,.248,1.356,'252927','Metal')
  t.box('Signal backing',0,.094,-.808,.57,.078,1.459,'373939','Metal')
  for j,c in enumerate(['a23830','644c27','1e4035']):
   h=.284-.395*j
   t.rod('Lamp bezel',(0,-.12,h),(0,-.227,h),.319,'181c1b')
   t.rod('Signal lens',(0,-.22,h),(0,-.251,h),.264,c,'Neon' if not j else 'Glass')
   for k in range(7):
    v=polar(k*pi/6)
    t.rod('Light visor',(v.real*.153,-.198,h+v.imag*.15),(v.real*.153,-.472,h+v.imag*.15),.024,'222426','Metal',False,width=.087)
 plate=q.child(span[-1],-.233,1,5.471)
 plate.box('Street sign',0,0,0,3.228,.142,.541,'315544','Metal')
 plate.label('Street name',name,0,-.09,.058,3.029,.42,'eeeede',face='Back')
 for side in [-.851,.851]:
  plate.cylinder('Sign rod',side,.218,.456,.047,1.078,'515756')
 t=q.child(0,0,1,1.731)
 t.box('Pedestrian signal',.351,0,0,.572,.281,.541,iron,'Metal')
 t.box('Pedestrian lens',.351,-.175,.039,.493,.109,.453,'222221','SmoothPlastic')
 t.box('Signal brow',.351,-.218,.472,.591,.433,.063,iron,'Metal')
 t.box('Button panel',0,-.167,-.912,.193,.106,.378,'d9c580','Metal')
 t.rod('Button',(0,-.216,-.732),(0,-.251,-.732),.143,'585756')
 # Static stop indication for the empty road scene.
 t.box('Stop icon',.352,-.243,.161,.15,.028,.141,'e7974c','Neon')
 for i in range(4):t.box('Finger',.298+i*.036,-.242,.29,.026,.027,.09+.037*(i%2),'e7974c','Neon')

def build(s,transform,data,local):
 ways={k:transform(local(S.from_wkt(raw)),False) for k,t,raw,*_ in data if k in (*carriageways,*crossings)}
 assert set(ways)==set((*carriageways,*crossings))
 road=S.box(-65.8,-57.44,65.8,-26.31)
 n=ways[carriageways[0]].intersection(road)
 south=S.line_merge(S.union_all([ways[k].intersection(road) for k in carriageways[1:]]))
 def pt(x,g):
  cut=S.LineString([(x,-62),(x,-25)]).intersection(g)
  assert cut.geom_type=='Point' and not cut.is_empty,(x,cut)
  return complex(x,cut.y)
 def graded(name,a,b,w,z,d,color,mat='Concrete',extra=0,detail=False):
  grades.road(s.put,s.loc(*xy(a)),s.loc(*xy(b)),w,z,d,color,mat,name,extra,paint=detail)
 def ongrade(p,u=1):return s.child(*xy(p),u,grades.z(s.loc(*xy(p))))
 for line,side in [(n,1),(south,-1)]:
  # The cycle shoulder occupies the curb side of each one-way carriageway.
  if line.coords[0][0]*side<line.coords[-1][0]*side:line=S.reverse(line)
  points=[complex(*p) for p in line.coords]
  for a,b in zip(points,points[1:]):
   u=(b-a)/abs(b-a)
   graded('Gemini Boulevard North',a,b,width,.025,.097,'676764','Asphalt',.752)
   shoulder=-2.648j*u
   if abs((a+b).real/2)<47:
    graded('Shoulder stripe',a+shoulder,b+shoulder,.099,.086,.022,paint,'SmoothPlastic',.023,True)
  # Use a single chainage across nodes, so a change in curvature does
  # not restart the paint pattern or create extra dashes at the join.
  def interp(d):return complex(*line.interpolate(d).coords[0])
  for i in range(ceil(line.length/9)):
   a=interp(i*9+1.121)
   b=interp(i*9+4.113)
   if abs(b-a)<1 or abs((a+b).real/2)>43:continue
   u=(b-a)/abs(b-a)
   graded('Lane',a+u*.649j,b+u*.649j,.133,.089,.023,paint,'SmoothPlastic',0,True)
  for x in ([-45.621,52.103] if side>0 else [-51.624,40.625]):
   a=pt(x,line)
   u=pt(x+1,line)-pt(x-1,line)
   u/=abs(u)
   v=u*3.653j
   graded('Stop bar',a-v,a+v,.323,.094,.019,paint,'SmoothPlastic',0,True)
  # Split the slab at the two mapped crosswalks and leave clear ramps.
  for ix,(a,b) in enumerate([(-45.421,44.548)] if side>0 else [(-42.932,40.057)]):
   samples=max(1,round((b-a)/3))
   edge=[]
   for j in range(samples+1):
    x=a+(b-a)*j/samples
    tangent=pt(x+.25,line)-pt(x-.25,line)
    outside=1j*side*tangent/abs(tangent)
    edge.append((pt(x,line)+outside*(width*.5-.03),outside))
   for ((a,u),(b,v)) in zip(edge,edge[1:]):
    graded('Gemini curb',a,b,.168,.094,.135,'c8c2b5','Concrete',.034)
    w=3.146 if side<0 else 2.622
    graded('North apron',a+u*w*.5,b+v*w*.5,w,.071,.098,'d0c7b4','Concrete',.138)
 # Raised, pale median with inset grasses in three broad beds. Leave a
 # flush walking surface through each of the two crossing refuges.
 def center(x):return (pt(x,n)+pt(x,south))*.5
 def band(x):
  a,b=pt(x,n),pt(x,south)
  return (a+b)*.5,max(1.33,(a-b).imag-width-.277)
 # Around the two intersections the public aerial shows uninterrupted paving.
 # Extend the flush asphalt through the median to the side streets, below the
 # stripes. The southern centerline ends at West Plaza, so do not extrapolate it.
 for lo,hi in [(-56.518,-45.358),(40.534,65.676)]:
  steps=ceil((hi-lo)/1.65)
  ends=[band(lo+(hi-lo)*i/steps) for i in range(steps+1)]
  for (a,w),(b,h) in zip(ends,ends[1:]):
   graded('Intersection apron',a,b,max(w,h)+1.615,.018,.092,'636362','Asphalt',.388)
 # Sample each crossing once along the whole way. Node splits should not
 # leave an extra gap in the zebra pattern. Set back the paint at both ramps.
 for key in crossings:
  way=ways[key]
  if way.coords[0][1]>way.coords[-1][1]:way=S.reverse(way)
  assert way.geom_type=='LineString' and len(way.coords)>=4
  def walk(d):return complex(*way.interpolate(d).coords[0])
  one,two=(way.project(S.Point(p)) for p in (way.coords[1],way.coords[2]))
  a=one-3.945
  b=two+4.075
  assert 0<a<b<way.length
  # Ramped ends meet the existing concrete apron. The tactile fields
  # sit on the pedestrian side of the paint, outside the traffic lanes.
  for distance,side in ((a,-1),(b,1)):
   at=walk(distance+side*.525)
   tangent=walk(distance+.116)-walk(distance-.116)
   q=ongrade(at,tangent/abs(tangent)*1j)
   q.box('Warning pad',0,0,.121,2.912,.578,.033,'aa5942','Pavement')
   for row in range(4):
    for col in range(20):
     q.cylinder('Raised dot',(col-9.5)*.142,(row-1.5)*.128,.15,.071,.019,'c8805d','Concrete')
  count=round((b-a)/.957)
  for j in range(count):
   mid=a+(j+.5)*(b-a)/count
   p,q=walk(mid-.224),walk(mid+.224)
   graded('Crosswalk',p,q,3.48,.108,.023,'faf5e7','SmoothPlastic',0,True)
  for i,(u,v) in enumerate([(0,a),(b,way.length)]):
   waypoints=[u]+[way.project(S.Point(p)) for p in way.coords[1:-1] if u<way.project(S.Point(p))<v]+[v]
   for d,e in zip(waypoints,waypoints[1:]):
    graded('Curb ramp',walk(d),walk(e),4.031,.063,.101,'d3c9b8','Concrete',.415)
 # The northeast approach turns sharply toward the corner. Fit the
 # paved fan between the sidewalk and the existing ramp, keeping the
 # mast out of the pedestrian strip and the turning lane clear.
 corner=complex(38.553,-50.58)
 goal=complex(39.039,-56.14)
 graded('Corner landing',corner,goal,4.36,.071,.105,'d0c7b4','Concrete',.167)
 tangent=(goal-corner)/abs(goal-corner)
 for j in range(1,4):
  mid=corner+(goal-corner)*j/4
  graded('Corner joint',mid-2.115j*tangent,mid+2.115j*tangent,.031,.126,.019,'a89886','Concrete',0,True)
 # A slim band links the scored sidewalk to the crossing.
 for side in (-1,1):
  shift=2.12j*side*tangent
  graded('Landing border',corner+shift,goal+shift,.185,.128,.018,'b1967c','Pavement',.051,True)
 sections=[band(-45.42+86*i/43) for i in range(44)]
 for (a,w),(b,h) in zip(sections,sections[1:]):
  u=1j*(b-a)/abs(b-a)
  graded('Median paving',a,b,.5*(w+h)+.172,.071,.116,'c2b8aa','Pavement',.236)
  for i in [1,-1]:
   p=a+i*u*w*.5
   q=b+i*u*h*.5
   graded('Median curb',p,q,.214,.086,.14,'b6b1a5','Concrete',.171)
   graded('Median line',p+u*i*.394,q+u*i*.394,.099,.089,.023,'dbc28a','SmoothPlastic',.061,True)
 rng=Random(104433)
 for x,X in [(-34.116,-17.716),(-5.53,10.88),(20.372,34.851)]:
  count=round((X-x)/2.641)
  for i in range(count):
   a=center(x+(X-x)*i/count)
   b=center(x+(X-x)*(i+1)/count)
   z=ongrade((a+b)/2,(b-a)/abs(b-a))
   graded('Median planting',a,b,1.917,.131,.058,'755b44','Ground',.038)
   for j in range(6):
    tuft(z,(j%3-1)*.78,rng.uniform(.16,.586)*(1 if j<3 else -1),.145,rng,.954)
 # Street-side granite balls and accessible walk. Positions inferred from
 # the viewpoint on the northmost lawn, clear of the crosswalks.
 for x in [-6.279,-3.683,-1.087,1.509,4.105,6.701]:
  q=ongrade(complex(x,-49.721+.017*x))
  q.cylinder('Stone foot',0,0,.09,.284,.092,cream)
  q.ball('Stone bollard',0,0,.453,.593,.593,.593,'efe6db','Concrete',solid=True)
 for x in [-36.71,-33.284,-29.858,-26.432,-23.006,-19.58,-16.154]:
  q=ongrade(complex(x,-25.392+.047*(x+29.14)))
  q.ball('Plaza border stone',0,0,.442,.603,.603,.603,'eee4d6','Concrete',solid=True)
 # Mast positions offset from the mapped crossing nodes to keep the
 # pedestrian routes clear. Blade text follows the street photographs.
 for p,u,label,arm,span in [
  (-53.867-34.199j,polar(-1.238),'West Plaza Dr',11.271,[3.184,6.342,9.688]),
  (52.56-29.108j,polar(-1.762),'East Plaza Dr',11.574,[3.376,6.728,9.954]),
  (-43.26-54.659j,polar(1.834),'West Plaza Dr',10.637,[3.356,6.644,9.729]),
  (36.194-52.446j,polar(1.48),'East Plaza Dr',11.814,[3.665,7.374,10.552]),
  (-55.264-49.547j,polar(3.427),'Gemini Blvd N',10.77,[3.461,7.711]),
  (50.949-43.751j,polar(-.257),'Gemini Blvd N',11.078,[3.397,7.67])]:
  adjust=-1 if 'Plaza' in label else 1
  signal(ongrade(p,u*adjust),label,arm*adjust,[x*adjust for x in span])
