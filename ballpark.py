"""John Euliano Park. Metres, reconstructed from mapped turf and facilities photos."""
import cmath,math
import shapely as s
from details import kit,pair

def diamond(part,fill,g):
 home=407+843j
 first=cmath.exp(-.1396j)
 def at(x,y):return home+first*complex(x,y)
 def disk(q,r):return s.Point(*pair(q)).buffer(r,quad_segs=16)
 def line(a,b,width,z,col):
  part('Chalk',(a+b)/2,z,(abs(b-a),.022,width),col,'SmoothPlastic',(b-a)/abs(b-a),CanCollide=False)
 d=27.432
 bases=[at(0,0),at(d,0),at(d,d),at(0,d)]
 diamond=s.Polygon([pair(q) for q in bases])
 mound=at(13.07,13.07)
 arc=disk(mound,29).intersection(s.Polygon([pair(at(x,y)) for x,y in [(-.75,-.75),(62,-.75),(62,62),(-.75,62)]]))
 clay=s.union_all([arc.difference(diamond.buffer(-1.36)),disk(home,4),disk(mound,2.77),*[disk(q,3.18) for q in bases[1:]]])
 fill(clay,.099,.032,'bc7650','Ground',.09)
 fill(g.difference(g.buffer(-3.1)).intersection(s.box(387,820,515,943)),.092,.025,'9c6045','Ground',.16)
 for v in (first,first*1j):
  ray=s.LineString([pair(home),pair(home+v*155)]).intersection(g)
  end=complex(*ray.coords[-1])
  line(home,end,.114,.127,'f6eedf')
  part('Foul pole',end,6.1,(.152,12.2,.152),'f9c43e','Metal',CanCollide=False)
 for q in bases[1:]:part('Base bag',q,.158,(.48,.094,.48),'f5f0e7','SmoothPlastic',first,CanCollide=False)
 part('Home plate',home,.13,(.43,.03,.43),'f8f5ec','SmoothPlastic',first*cmath.exp(.7854j),CanCollide=False)
 part('Pitching rubber',mound,.13,(.61,.036,.15),'eeeadd','SmoothPlastic',first*cmath.exp(-.7854j),CanCollide=False)
 for side in (-1,1):
  o=home+side*first*complex(.62,-.62)
  u=first*cmath.exp(.7854j)
  pts=[o+u*complex(x,y) for x,y in [(-.91,-.59),(.91,-.59),(.91,.59),(-.91,.59)]]
  for a,b in zip(pts,pts[1:]+pts[:1]):line(a,b,.051,.146,'fffafa')

def stadium(part,parts):
 # Trace the front edge from third base to first. Positive local depth is into the stands.
 path=[398+873j,387+847j,388+837j,394+829j,402+825j,453+825j]
 for k,(a,b) in enumerate(zip(path,path[1:])):
  L=abs(a-b);u=(a-b)/L
  p,sign,*_=kit(part,parts,(a+b)/2,u)
  # Extend the two ends independently to meet their neighbours on the turn bisectors.
  def turn(v):
   return math.tan(.5*abs(cmath.phase(v/u)))
  left=turn(b-path[k+2]) if k+2<len(path) else 0
  right=turn(path[k-1]-a) if k else 0
  def add(name,x,y,z,w,d,h,col='989fa1',mat='Metal'):
   if name in ('Lower terrace','Ballpark bench','Club deck','Deck rail','Upper bleacher','Upper seat','Clubhouse','Press canopy'):
    span=y+d/2
    x+=(right-left)*span/2
    w=L+(right+left)*span+.045
   solid=name in ('Lower terrace','Club deck','Upper bleacher','Clubhouse','Dugout canopy','Backstop pad')
   p(name,x,y,z,w,d,h,col,mat,CanCollide=solid)
  add('Backstop pad',0,0,.12,L+.17,.38,1.46,'263136')
  for ix in range(1,math.ceil(L/1.65)):
   add('Pad seam',ix*1.65-L/2,-.204,.16,.026,.037,1.39,'141c23')
  for j in range(11):
   z=1.51+j*.32
   add('Lower terrace',0,1.52+j*.91,0,L+.21,.93,z,'7b7971','Concrete')
   add('Ballpark bench',0,1.65+j*.91,z,L-.37,.45,.21,'474d52')
  for end in (-1,1):
   # Aisle nosings and rails against the stepped dark bench profile.
   x=end*(L/2-.8)
   for j in range(11):
    add('Aisle nosing',x,1.65+j*.91,1.729+j*.32,.98,.47,.041,'cdcac1')
    if j%2==0:add('Rail post',x,1.65+j*.91,1.77+j*.32,.054,.054,.82,'bbbfbf')
   c=1/math.hypot(1,.32/.91);s=c*.32/.91
   p('Aisle rail',x,6.2,4.17,.071,9.66,.056,'c4c6c4','Metal',CanCollide=False,rot=[u.real,u.imag*s,u.imag*c,0,c,-s,-u.imag,u.real*s,u.real*c])
  if k in (0,4):
   add('Dugout rear',0,-.18,.07,20,.31,2.27,'30373e')
   add('Dugout fascia',0,-3.13,2.23,20,.18,.34,'222930')
   add('Dugout canopy',0,-1.46,2.32,20,3.32,.24,'c9cacc')
   add('Dugout bench',0,-.76,.49,19,.51,.19,'939799')
   for x in range(-9,10,3):add('Dugout post',x,-2.96,.09,.092,.092,2.26,'424849')
  if k==0:continue
  count=math.ceil(L/5)
  for j in range(count+1):
   x=L*(j/count-.5)
   add('Grandstand pier',x,7.4,0,.38,.45,7.38,'c3c2bd','Concrete')
   add('Deck baluster',x,5.24,7.4,.075,.075,1.08)
  add('Club deck',0,10.56,6.95,L+.6,10.82,.47,'e0dfd6')
  for h in (7.61,8.44):add('Deck rail',0,5.19,h,L+.5,.081,.071)
  for j in range(6):
   add('Upper bleacher',0,6.29+j*.88,7.42,L+.25,.905,.32+j*.32,'656869')
   add('Upper seat',0,6.29+j*.88,7.74+j*.32,L-.28,.43,.15,'30383b')
  if k==4:continue
  # Spread the bays at the rear of the curved home-plate corner.
  add('Clubhouse',0,15.42,0,L+5.2,6.9,13.52,'b4b3ab','Concrete')
  add('Press glass',0,11.89,10.25,L+4.6,.19,2.06,'344853','Glass')
  for j in range(-4,5):add('Press frame',j*(L+4.5)/8,11.75,10.2,.085,.13,2.21,'dde0dd')
  add('Press canopy',0,11.07,13.5,L+6.1,15.9,.31,'deded9')
  for side in (-1,1):
   add('Canopy post',side*(L/2-.25),6.01,7.42,.16,.18,6.1,'555d62')
   add('Roof beam',side*(L/2-.25),9.84,13.14,.22,13.51,.37,'565e64')
  add('Club fascia',0,11.67,12.41,L+4.5,.22,.87,'dfddcf','Concrete')
  if k==2:
   sign('JOHN EULIANO PARK',0,11.49,12.54,10.1)
   sign('JOHN EULIANO PARK',0,18.97,10.71,11.9,True)
   add('Entry awning',0,20.17,4.52,14.8,4.04,.29,'666866')
   for x in (-6,-3,0,3,6):
    add('Entrance pillar',x,21.6,0,.33,.33,4.54,'bdbdb4','Concrete')
    add('Entrance glass',x,18.94,.16,2.81,.09,3.84,'344750','Glass')
