"""Student Union library walk, south patio and north food court terrace.
Mapped beds, field edges, steps and walkways registered to the same datum as
building 52. Tree forms, banners and individual table positions are estimates.
"""
from union_space import *
from metric_surfaces import Overlay
from tower_court import shrub,shade_table
from plaza_landscape import tuft
from random import Random
import florida
import grades

# North terrace relief, relative to the existing Union foundation. CPPI's
# completion view shows three risers, tubular rails, a wide brick landing
# and a smaller sloping return beside the curved wall. The 10 m DEM cannot
# resolve these. Distances are estimates registered to the mapped door,
# boardwalk and face of the building. Local +y points away from the door.
edge_origin=-4.82+42.30j
edge_axis=polar(.061)
stair_width=16.68
terrace_width=22.82
tread=.365
landing=2.38
outer=7.78
high=.122
riser=.14
low=high-3*riser
terrace_recess=world(S.box(-terrace_width,0,0,outer),edge_origin,edge_axis)

def terrace_cut():
 return world(terrace_recess)

def terrace_level(p):
 """Height above the nominal pad on the recessed part of the north walk."""
 q=(rel(p)-edge_origin)/edge_axis
 t,d=-q.real,q.imag
 if not (0<=t<=terrace_width and 0<=d<=outer):return 0.
 if t<stair_width and d<2*tread:
  return high-riser*(1+int(d/tread))
 return high-(high-low)*min(1,(outer-d)/(outer-landing),
                             (terrace_width-t)/(terrace_width-stair_width))

def entrance_steps(site):
 import numpy as np
 s=site.child(*xy(edge_origin),edge_axis)
 w,W=stair_width,terrace_width
 # Solid steps and the lower landing occupy the cut in both the pedestrian
 # slab and the terrain. Leave the long, mapped walking line between rails.
 for j in range(2):
  h=high-(j+1)*riser
  s.box('North stair tread',-w/2,tread*(j+.5),low-.164,w,tread+.004,h-low+.164,'c7c4b9','Concrete',solid=True)
  s.box('North stair nosing',-w/2,tread*(j+1)-.016,h-.057,w,.041,.06,'90928c','Concrete')
 s.box('North top riser',-w/2,-.048,low-.10,w,.10,high-low+.10,'c9c4bb','Concrete',solid=True)
 s.box('North landing',-w/2,(2*tread+landing)/2,low-.17,w,landing-2*tread+.005,.17,'ad7b69','Pavement',solid=True)
 for i in range(1,9):
  s.box('Saw cut',-w*i/9,-.238,high+.003,.017,.411,.017,'9d9586','Concrete')
  for j in range(2):
   h=high-(j+1)*riser
   s.box('Saw cut',-w*i/9,tread*(j+.5),h-.014,.016,tread-.025,.016,'9d9586','Concrete')
 # The slope at the far side returns to the undisturbed plaza grade. The
 # shorter perpendicular ramp connects directly back to the upper terrace.
 def slope(name,a,b,width,colour,mat):
  s.rod(name,(*a,low-.068),(*b,high-.068),.136,colour,mat,False,width,overlap=.012,solid=True)
 slope('North approach',(-w/2,landing),(-w/2,outer),w,'aaa191','Concrete')
 slope('North terrace ramp',(-w,landing/2),(-W,landing/2),landing,'c8c5bb','Concrete')
 # Two inclined triangular prisms meet at the diagonal of the corner.
 # Offset the centre down the face normal to keep the walking face flush.
 def corner(b):
  def vec(x,y,z):
   p=s.u*complex(x,y)
   return np.array([p.real,z,-p.imag])
  A=vec(-w,landing,low)
  B=vec(*b,high)
  C=vec(-W,outer,high)
  v=C-B;u=B-A
  length=np.linalg.norm(u);width=np.linalg.norm(v)
  up,back=v/width,u/length
  normal=np.cross(up,back)
  pos=(C+A)/2-normal*np.sign(normal[1])*.068
  q=complex(pos[0],-pos[2])/s.u
  rot=np.stack((normal,up,back),axis=1)
  assert abs(np.linalg.det(rot)-1)<1e-7
  s.add('North apron corner',*xy(q),float(pos[1]),(.136,float(width),float(length)),'aaa191','Concrete',
        rot=rot.ravel().tolist(),cls='WedgePart',solid=True)
 corner((-w,outer))
 corner((-W,landing))
 # The retaining cheek closes the east edge beside the service return.
 s.box('Terrace edge',.042,outer/2,low-.175,.176,outer+.01,high-low+.175,'ac9e8d','Concrete',solid=True)
 s.box('Terrace coping',.042,outer/2,high,.206,outer+.006,.043,'e2d9c9','Concrete')
 # Radiused returns on the low and high extensions of the rail. Round posts
 # and the actual sloping grasp rails carry collision; the bends are trim.
 steel='bcc0be'
 for i,t in enumerate((.16,1.73,3.56,5.42,7.28,9.14,11.,12.86,14.72,16.5)):
  x=-t
  for y,h in ((-.49,high),(1.23,low)):
   s.cylinder('North rail socket',x,y,h,.125,.032,'767c7c')
   s.cylinder('North rail post',x,y,h,.05,.806,steel,solid=True)
  for j in range(5):
   a,b=j*pi/10,(j+1)*pi/10
   for y,h,direction in ((-.365,high,-1),(1.105,low,1)):
    def arc(angle):return (x,y+direction*.125*cos(angle),h+.806+.125*sin(angle))
    s.rod('North rail bend',arc(a),arc(b),.05,steel)
  for y,Y,h,H in ((-.365,-.097,high,high),(-.097,.827,high,low),(.827,1.105,low,low)):
   s.rod('North handrail',(x,y,h+.931),(x,Y,H+.931),.05,steel,solid=True)
 # Light cast caps over two curved, darker concrete walls. The inner side
 # remains open at both ends, so a visitor can ascend without using stairs.
 for side in (0,1):
  def point(t):
   f=(t-w)/(W-w)
   return complex(-t,(landing-.069 if side else .04)-.454*f*f)
  for j in range(8):
   a,b=(point(w+(W-w)*k/8) for k in (j,j+1))
   wall(s,'Terrace retaining wall',a,b,low-.13,high-low+.56,'817e75','Concrete',.229,True)
   wall(s,'Terrace stone cap',a,b,high+.43,.067,'d2cbba','Concrete',.263,False)

bridges={'w829543207':'West','w334887933':'North','w208580235':'East'}

def cypress_gate(s,deck):
 # The master plan p. 30 looks out through the brick arch. CPPI shows
 # its outer face and a circular blue-green relief over the clear span.
 # Register it across the mapped short end of the timber deck. The two
 # returns and decorative panel are photo fits, independent of the doors.
 end=sorted((complex(*p) for p in list(deck.exterior.coords)[:-1] if p[0]>-56),key=lambda p:p.imag)
 assert len(end)==3
 a,b=end[0],end[-1]
 axis=(b-a)/abs(b-a)
 t=s.child(*xy((a+b)/2),axis)
 span=abs(b-a)
 opening=span-1.49
 brick='a25d49'
 for sign in (-1,1):
  x=sign*(span+opening)/4
  t.box('Boardwalk arch pier',x,.11,-.04,.745,1.012,2.59,brick,'Brick',solid=True)
  t.box('Boardwalk plinth',x,.11,.005,.792,1.054,.338,'996153','Brick')
  t.box('Boardwalk spring line',x,.11,2.455,.79,1.064,.115,'d4bf9d','Concrete')
 t.arch('Boardwalk arch',0,.11,2.55,opening,1.012,.983,3.874,brick,'Brick',24)
 for side in (-1,1):
  t.box('Boardwalk arch shoulder',side*(opening+.745)/2,.11,2.55,.745,1.012,1.324,brick,'Brick')
  for j in range(24):
   def edge(k):
    u=k/12-1
    return u*opening/2,.11+side*.522,2.56+.983*(1-u*u)
   t.rod('Arch soldier course',edge(j),edge(j+1),.166,'c18369','Brick',False,.054)
 t.box('Cypress parapet',0,.11,3.874,span,1.012,3.782,brick,'Brick',solid=True)
 for z,h,col in ((3.79,.15,'dec5a6'),(4.15,.059,'c49273'),(7.312,.085,'c89476'),(7.575,.183,'ddc9ad')):
  t.box('Cypress parapet trim',0,.11,z,span+.13,1.115,h,col,'Concrete')
 # The crop resolves three pale squares along the top band, a deep
 # rectangular recess, a stone surround and a turquoise circular form.
 # Individual raised curves are an original interpretation of the relief.
 for d in (-1,1):
  y=.11+d*.54
  t.box('Cypress high string course',0,y,7.216,span,.083,.067,'d2b7a0','Concrete')
  for x in (-2.086,0,2.086):
   t.box('Arch inset square',x,y+d*.062,7.051,.36,.054,.377,'dec8ae','Concrete')
   t.box('Arch recessed center',x,y+d*.091,7.119,.232,.027,.239,'986654','Brick')
  t.box('Medallion inset',0,y,4.235,3.04,.119,2.756,'342e2c','SmoothPlastic')
  for sign in (-1,1):
   t.box('Medallion cast jamb',sign*1.513,y,4.144,.189,.201,2.898,'d3bda5','Concrete')
   t.box('Medallion cast ledge',0,y,5.53+sign*1.449,3.212,.221,.172,'dfc8aa','Concrete')
   t.box('Medallion belt',sign*(span+3.2)/4,y,5.56,(span-3.2)/2,.13,.073,'d0a788','Concrete')
  for j,(diameter,tone) in enumerate(((2.453,'ab9279'),(2.358,'325462'),(2.17,'144552'))):
   t.rod('Cypress roundel',(0,y+d*(.059+j*.04),5.585),(0,y+d*(.101+j*.04),5.585),diameter,tone)
  for j in range(6):
   def curl(i):
    v=i/18
    q=polar(1.62+.092*j+3.861*v)*(.984-.136*j-.11*v)
    return q.real,y+d*(.214+.012*j),5.585+q.imag
   for i in range(18):
    t.rod('Roundel bronze',curl(i),curl(i+1),.061+.079*sin(pi*(i+.5)/18),
          ('437d80','538e91','38777e','449096','33757e','387b84')[j])
 for side in (-1,1):
  t.box('Arch light frame',side*(span+opening)/4,-.436,1.71,.204,.148,.264,'76523e','Metal')
  t.box('Arch lantern',side*(span+opening)/4,-.531,1.754,.13,.086,.156,'ffe5b2','Neon')

def bridge_rails(s,line,side,style):
 # Composite horizontal rails, squared posts and a continuous cap.
 # Short returns leave the two end plazas open at their path junctions.
 from shapely.ops import substring
 if style=='Terrace':edge=substring(line,.51,line.length-2.724)
 else:edge=substring(line,.56 if style=='West' else 1.49,line.length-1.37)
 knots=[complex(*p) for p in edge.coords]
 timber='877462'
 for j,(a,b) in enumerate(zip(knots,knots[1:])):
  length=abs(b-a)
  if length<.06:continue
  t=s.child(*xy(a),(b-a)/length)
  count=max(1,round(length/2.022))
  for k in range(count+int(j==len(knots)-2)):
   x=k*length/count
   t.box('Boardwalk upright',x,0,-.052,.151,.151,1.293,'786756','Wood',solid=True)
   t.box('Boardwalk post cap',x,0,1.241,.174,.174,.052,'a59079','Wood')
  for z in (.193,.445,.695,.945):
   t.box('Boardwalk rail',length/2,-side*.084,z,length+.052,.058,.113,timber,'Wood')
  t.box('Boardwalk handrail',length/2,0,1.159,length+.058,.189,.079,'b19d84','Wood',solid=True)
  t.box('Boardwalk fascia',length/2,0,-.043,length+.047,.184,.185,'605549','Wood')
  if style in ('West','Terrace') or length<5.2 or (j+side)%4!=1:continue
  # A few rest positions on the long flights, inside the railing.
  seat=t.child(length/2,-side*.399,-side)
  for k in range(5):
   seat.box('Boardwalk bench slat',0,(k-2)*.111,.54,2.129,.105,.059,'a4927d','Wood')
  for x in (-.83,.83):
   seat.box('Boardwalk seat bracket',x,0,.426,.103,.609,.116,timber,'Wood')
   seat.box('Boardwalk seat leg',x,.159,.105,.102,.107,.36,timber,'Wood')
  seat.box('Boardwalk bench',0,0,.469,2.11,.497,.131,'a4927d','Wood',cls='Seat',solid=True,Transparency=1)

def decking(s,fill,name,footprint,pairs):
 # Straight courses cut along the mitre where two deck runs meet. Fan-
 # shaped runs of constant-width boards overlap on the inside of a bend.
 floor(s,fill,footprint,.141,.168,'695b50','Wood',name+' timber deck',True,.006)
 colors=('a4927f','a88f78','ac9883','998775','ae9c85','a4907c')
 rng=Random(5231+len(name))
 for (left,right),(L,R) in zip(pairs,pairs[1:]):
  direction=L+R-left-right
  if abs(direction)<.08:continue
  axis=direction/abs(direction)
  t=s.child(*xy(left),axis)
  outline=S.Polygon([xy((q-left)/axis) for q in (left,right,R,L)])
  start,y,end,Y=outline.bounds
  n=max(1,round((end-start)/.157))
  step=(end-start)/n
  for k in range(n):
   x=start+k*step+.004
   span=step-.008
   color=rng.choice(colors)
   board=outline.intersection(S.box(x,y-.01,x+span,Y+.01))
   if board.is_empty or board.area<.003:continue
   lo,v,hi,V=board.bounds
   if abs((V-v)*(hi-lo)-board.area)<.005:
    t.box('Composite board',(lo+hi)/2,(v+V)/2,.136,hi-lo,V-v,.024,color,'Wood')
   else:
    floor(t,fill,board,.16,.024,color,'Wood','Board end cut',False,.001)

def terrace_deck(site,fill,areas):
 # CPPI's photograph shows a pale stone strip between the brick landing
 # and the boards. The mapped outside arc is also the edge of the woods.
 # Keep all finishes directly on the two inclined collision faces.
 s=site.child(*xy(edge_origin),edge_axis)
 w,W=stair_width,terrace_width
 depth=outer-landing
 rng=Random(57124)
 colors=('a4927f','a88f78','ac9883','998775','ae9c85','a4907c')
 def z(d):return low+(high-low)*d
 def skin(name,a,b,width,tone,mat):
  s.rod(name,(*a[:2],a[2]+.005),(*b[:2],b[2]+.005),.023,tone,mat,False,width,overlap=0)
 border=.415
 for i in range(9):
  x=-w*(i+.5)/9
  skin('Landing stone band',(x,landing,low),(x,landing+border,z(border/depth)),w/9-.009,'e7dcc4','Concrete')
 # The first few boards run with the landing, the main field across it.
 for j in range(3):
  a,b=border+j*.154,border+j*.154+.145
  skin('Apron edge board',(-w/2,landing+a,z(a/depth)),(-w/2,landing+b,z(b/depth)),w,rng.choice(colors),'Wood')
 start=border+3*.154
 n=round(w/.159)
 for j in range(n):
  x=-w*(j+.5)/n
  mid=min(depth-.73,max(start+.71,((j*1.117)%3.18)+1.27))
  for a,b in ((start,mid-.005),(mid+.005,depth)):
   skin('Apron board',(x,landing+a,z(a/depth)),(x,landing+b,z(b/depth)),w/n-.008,rng.choice(colors),'Wood')
 # Two board fields with mitred ends at the diagonal of the ramp landing.
 for j in range(40):
  f=(j+.5)/40
  x,y=-w-(W-w)*f,landing+depth*f
  skin('Apron mitre',(x,y,z(f)),(x,outer,high),(W-w)/40-.008,rng.choice(colors),'Wood')
  skin('Apron mitre',(x,y,z(f)),(-W,y,high),depth/40-.008,rng.choice(colors),'Wood')
 s.rod('Mitre cover',(-w,landing,low+.017),(-W,outer,high+.017),.025,'877361','Wood',False,.165)
 # Register the outer rim to the actual plaza and the two deck junctions.
 plaza,=S.get_parts(local(areas['a669775858'][1]))
 ring=[complex(*p) for p in list(plaza.exterior.coords)[:-1]]
 first=min(range(len(ring)),key=lambda j:abs(ring[j]-(-53.823+24.402j)))
 last=min(range(len(ring)),key=lambda j:abs(ring[j]-(-4.519+55.965j)))
 step=1 if (last-first)%len(ring)<len(ring)/2 else -1
 edge=[ring[(first+k*step)%len(ring)] for k in range((step*(last-first))%len(ring)+1)]
 assert len(edge)==9,edge
 def pt(t,d):return edge_origin+edge_axis*complex(-t,d)
 inside=[-50.12+22.77j,-45.81+29.69j,-41.67+34.77j,-37.11+39.26j,pt(W,landing),
         pt(W,outer),pt(9.58,outer),pt(2.68,outer),pt(0,outer)]
 apron=S.Polygon([xy(q) for q in edge+inside[::-1]])
 assert apron.is_valid and apron.intersection(terrace_recess).area<.002
 # This end meets the recessed ramp and the upper pavers at grade.
 decking(site.child(0,0,z=high-.141),fill,'Plaza',apron,list(zip(edge,inside)))
 bridge_rails(site,S.LineString([xy(p) for p in edge[:-1]]),1,'Terrace')
 for a,b in zip(inside[:4],inside[1:5]):
  wall(site,'Plaza stone border',a,b,.109,.039,'e3d4bc','Concrete',.298,False)
 return apron

def cypress_understory(s,fill,woodland,plaza,decks,trees):
 # Match the continuous woods shown in the landscape plan and overhead
 # imagery. Clip the planting to the mapped scrub and woodland, and keep
 # the boardwalks, patios and grass outside the Dome undisturbed.
 rng=Random(522618)
 boundary=plaza.union(S.union_all(decks))
 ground=woodland.intersection(boundary.buffer(11.76,quad_segs=4)).difference(boundary)
 ground=S.set_precision(ground,.012).simplify(.108)
 assert all(abs(grades.z(s.loc(*p))-.245)<.002 for p in S.get_coordinates(ground))
 floor(s,fill,ground,.032,.06,'665a44','Ground','Cypress duff',False,.058)
 # On the inner wetland edge, clumps of low plants and a second tier
 # of smaller trees break up the straight view through bare trunks.
 margin=ground.buffer(-.16)
 S.prepare(margin)
 picks=[]
 for ring in S.get_parts(boundary.boundary):
  count=round(ring.length/2.035)
  for j in range(count):
   dist=(j+rng.uniform(.18,.82))*ring.length/count
   p=complex(*ring.interpolate(dist).coords[0])
   tangent=p-complex(*ring.interpolate(max(0,dist-.31)).coords[0])
   if abs(tangent)<.001:continue
   normal=1j*tangent/abs(tangent)
   if not ground.contains(S.Point(*xy(p+normal*.92))):normal=-normal
   for tier in range(3):
    depth=rng.uniform(*((.78,1.87),(2.64,4.29),(5.24,10.51))[tier])
    v=p+normal*depth+normal*1j*rng.uniform(-.38,.38)
    q=S.Point(*xy(v))
    if not margin.contains(q):continue
    radius=rng.uniform(*((.64,1.32),(1.15,2.15),(1.8,3.55))[tier])
    if boundary.distance(q)<radius*.63:continue
    if any(abs(u-v)<.37*(radius+r) for u,r in picks[-28:]):continue
    picks.append((v,radius))
    if depth>3.3 and min(abs(v-u) for u in trees)>4 and rng.random()<.28:
     seed=5291+len(trees)
     trees.append(v)
     t=s.child(*xy(v),polar(2.4*seed))
     if rng.random()<.47:
      florida.tree(t,rng.uniform(2.34,3.94),rng.uniform(2.37,3.93),'Fan'+str(1+seed%2),seed)
     else:
      florida.tree(t,rng.uniform(6.04,11.86),rng.uniform(5.84,8.77),'Magnolia'+str(1+seed%2),seed)
    elif tier==0 and rng.random()<.58:
     tuft(s,*xy(v),.032,rng,radius)
    else:
     shrub(s.child(0,0,z=-.092),*xy(v),rng,radius)
 print('Cypress Dome understory',len(picks),'clumps',round(ground.area),'m2')

def cypress_walks(s,fill,areas,paths):
 # Width is explicit for the west deck. The other two mapped centerlines
 # lack width tags. Register their estimated widths to the path bends.
 woodland=local(areas['a669764884'][1].union(areas['a669764888'][1]))
 woods=woodland.buffer(-.7)
 rng=Random(520633)
 trees=[]
 decks=[]
 for ident,style in bridges.items():
  path=local(paths[ident])
  if style=='West':
   deck,=S.get_parts(local(areas['a1659877546'][1]))
   cypress_gate(s,deck)
   a,b=map(lambda p:complex(*p),path.coords)
   axis=(b-a)/abs(b-a)
   vertices=[complex(*p) for p in list(deck.exterior.coords)[:-1]]
   sides=[]
   for d in (1,-1):
    bank=sorted((v for v in vertices if d*((v-a)/axis).imag>1),key=lambda v:((v-a)/axis).real)
    sides.append(S.LineString([xy(v) for v in bank]))
   fractions=sorted({line.project(S.Point(p),normalized=True) for line in sides for p in line.coords})
   pairs=[tuple(complex(*line.interpolate(f,normalized=True).coords[0]) for line in sides) for f in fractions]
  else:
   r=2.31 if style=='North' else 2.03
   sides=[path.offset_curve(d*r,join_style='mitre') for d in (1,-1)]
   assert all(len(edge.coords)==len(path.coords) for edge in sides)
   pairs=[(complex(*a),complex(*b)) for a,b in zip(sides[0].coords,sides[1].coords)]
   deck=path.buffer(r,cap_style='flat',join_style='mitre')
  assert deck.is_valid
  assert all(abs(grades.z(s.loc(*q))-.245)<.002 for q in deck.exterior.coords)
  decks.append(deck)
  decking(s,fill,style,deck,pairs)
  for side,line in zip((1,-1),sides):
   bridge_rails(s,line,side,style)
   for k in range(int(line.length/6.9)):
    dist=3.35+6.9*k+rng.uniform(-1.14,1.14)
    p=complex(*line.interpolate(dist).coords[0])
    v=p-complex(*line.interpolate(dist-.3).coords[0])
    q=p+side*1j*v/abs(v)*rng.uniform(2.22,5.333)
    if not woods.contains(S.Point(*xy(q))) or deck.distance(S.Point(*xy(q)))<2.05:continue
    if any(abs(q-x)<3.8 for x in trees):continue
    trees.append(q)
    seed=52131+len(trees)
    tree=s.child(*xy(q),polar(seed*2.39996),z=grades.z(s.loc(*xy(q)))-.245)
    florida.tree(tree,rng.uniform(11.1,19.7),rng.uniform(6.6,10.4),'Cypress'+str(1+seed%2),seed)
 print('Cypress Dome boardwalks',len(paths),'cypress trees',len(trees))
 cypress_understory(s,fill,woodland,local(areas['a669775858'][1]),decks,trees)

def managed(p):
 x,y=xy(rel(p))
 return (-47<x<26 and -55.85<y< -18.5) or (-52.5<x< -6 and 18.1<y<43.44)

def walk_light(t,banner=False):
 col='333237'
 t.cylinder('Union lamp shoe',0,0,.104,.413,.297,col,solid=True)
 t.cylinder('Column base',0,0,.334,.231,.375,col)
 t.cylinder('Twin light',0,0,.652,.123,5.482,'35363a',solid=True)
 for sign_ in (-1,1):
  def arm(a):return sign_*(.356-.353*cos(a)),0,6.024+.52*sin(a)
  for i in range(12):t.rod('Swan neck',arm(i*pi/12),arm((i+1)*pi/12),.053,col)
  x=sign_*.703
  t.cylinder('Lamp holder',x,0,5.863,.192,.236,col)
  for j,d in enumerate((.678,.554,.437,.371)):
   t.cylinder('Enamel shade',x,0,5.654+j*.067,d,.071,'393938')
  t.cylinder('Lamp glass',x,0,5.62,.511,.048,'edeada','Glass',Transparency=.3)
  t.ball('Globe',x,0,5.62,.241,.229,.136,'fff7de','Neon')
 if banner:
  for j in (-1,1):
   x=j*.386
   t.box('Campus banner',x,0,3.164,.657,.048,1.545,'292930' if j>0 else 'd4a740','Fabric')
   for y in (3.17,4.725):
    t.rod('Banner mount',(-.751,0,y),(.751,0,y),.026,col)
   for face in (-1,1):
    t.label('Banner lettering','UCF' if j>0 else '1963',x,.034*face,4.206,.567,.249,'edc45a' if j>0 else '262429',face='Front' if face==1 else 'Back')
    for k in range(6):
     t.box('Banner stripe',x,face*.029,3.34+k*.085,.581-.057*k,.015,.042,'ebc260' if j>0 else '282523')

def bench(t):
 for i in range(8):
  t.box('Bench slat',0,.074*(i-3.5),.521,2.168,.061,.073,'423b35','Wood')
 for dx in (-.728,.728):
  t.box('Bench foot',dx,0,.147,.071,.502,.05,ink,'Metal')
  t.box('Bench upright',dx,0,.18,.078,.114,.367,ink,'Metal')
  t.box('Bench support',dx,0,.476,.081,.568,.073,ink,'Metal')
 t.box('Terrace bench',0,0,.457,2.125,.527,.135,ink,'Metal',solid=True,cls='Seat',Transparency=1)

def west_landing(s,areas,shell,beds,apron,face):
 # West entrance, the return around the triangular planter, and three
 # Pegasus Circle approaches. Survey lines in references/student-union.json.
 lawn=local(areas['a1659877540'][1])
 def strip(points,width):return S.LineString(points).buffer(width/2,cap_style='flat',join_style='round',quad_segs=4)
 step=complex(-52.86,-50.76)
 direction=complex(.75,1.75)
 axis=direction/abs(direction)
 door=strip([(-54.34,-54.22),xy(step),(-50.86,-46.08)],4.08)
 link=S.Polygon([(-53.61,-48.74),(-49.02,-46.42),(-46.86,-46.49),
                 (-42.82,-48.47),(-42.99,-51.60),(-49.63,-51.34),(-52.44,-52.14)])
 ramp=strip([(-46.43,-48.5),(-31.95,-48.35),(-31.6,-54.43),(-43.45,-50.73),(-45.78,-56.69)],2.12)
 south=strip([(-19.14,-63.04),(-16.01,-45.77)],3.86)
 zone=S.union_all([door,link,ramp,south]).difference(S.union_all([shell.buffer(.035),beds,lawn,apron]))
 # Match the two-tone running border on the main forecourt. The inner
 # sloping walk follows the long south edge of the raised garden.
 trim=S.union_all([g.boundary.buffer(.157,join_style='mitre') for g in (door,south,ramp)])
 face('West landing',zone.difference(trim),.131,'cbbba7','Herringbone','e7d4be',2.197,pi/4)
 face('West course',zone.intersection(trim),.133,'a9816b','Pavers','b5927c',1.803)
 # Mapped steps w1562070191. Short, rounded handrail returns clear of
 # the link from the garden and the automatic entrance.
 t=s.child(*xy(step),-1j*axis)
 for j in range(4):
  z=.137+.031*j
  t.box('West tread',0,.235+.47*j,.116,3.82,.478,z-.116,'d6cdbc')
  t.box('West nosing',0,.032+.47*j,z-.009,3.82,.056,.021,'938675','Pavement')
 for sign_ in (-1,1):
  x=sign_*1.79
  for y in (0,.94,1.88):
   t.cylinder('West rail base',x,y,.13,.148,.118,'767570')
   t.cylinder('West upright',x,y,.185,.053,.88+y*.062,steel)
  for h in (.69,1.057):
   t.rod('West step rail',(x,-.208,h),(x,2.096,h+.143),.055,steel)
   for y,z in ((-.208,h),(2.096,h+.143)):
    t.rod('West rail end',(x,y,z),(x,y,z-.122),.055,steel)
 # Photo-fit the low edging around the slanted return. No rail across
 # either end of the switchback or across the door approach.
 inner=max(S.get_parts(local(areas['a1659860840'][1])),key=lambda g:g.area)
 for a,b in zip(inner.exterior.coords,list(inner.exterior.coords)[1:]):
  if abs(complex(*b)-complex(*a))<1:continue
  wall(s,'Garden cheek',complex(*a),complex(*b),.169,.232,'ae7965','Brick',.198,False)
  wall(s,'Garden coping',complex(*a),complex(*b),.401,.07,'d3c5ac','Concrete',.239,False)
 # The aerial shows a row of palms along the lawn between the walks
 # and the circle. Do not place trunks inside the pedestrian paths.
 for i,(x,y,h,w) in enumerate([(-39.63,-54.61,5.7,3.6),(-31.33,-57.15,6.64,4.14),(-22.96,-56.55,5.22,3.73)]):
  assert lawn.buffer(-.4).covers(S.Point(x,y))
  florida.plant(s,x,y,h,w,'Fan',52642+i)

def pave(s,fill,areas,timber):
 layer=Overlay(s)
 shell=local(areas[key][1])
 north=local(areas['a669775858'][1]).difference(shell.buffer(.044))
 assert north.contains(terrace_recess)
 north=north.difference(terrace_recess)
 beds=[local(areas['a'+str(k)][1]).difference(shell.buffer(.022)) for k in (669802172,669802174,669802176,669802178,669802180,1659860840)]
 # The perpendicular connector, access to the service arcade and the curved
 # exit aisle are left clear. Avoid laying pavers through planted islands.
 bl=S.union_all(beds)
 upper=S.Polygon([(-31.88,-46.32),(-31.63,-54.611),(-27.4,-52.942),(-21.38,-55.184),(-6.829,-55.902),(-3.256,-55.432),(3.777,-54.701),(11.758,-51.329),(13.947,-52.332),(19.3,-50.341),(25.904,-46.731),(28.588,-43.263),(25.9,-36.072),(23.183,-33.161),(19.166,-28.03),(18.577,-22.187),(-1.08,-21.912),(-1.54,-19.344),(-9.488,-19.488),(-11.248,-29.86),(-18.829,-30.889),(-20.374,-44.173)])
 apron=upper.union(S.box(-47.736,-49.325,-12.661,-44.131)).difference(shell.buffer(.031)).difference(bl)
 # Secondary pavement at the entry uses a restrained two-tone running band.
 band=apron.intersection(S.LineString([(-5.605,-19.179),(-3.574,-57.3)]).buffer(2.417).boundary.buffer(.079))
 front=apron.difference(band)
 def face(name,r,z,c,kind,tone,scale,axis=0):
  r=S.set_precision(r,.002).simplify(.018)
  r=S.union_all([p for p in S.get_parts(S.make_valid(r)) if p.geom_type=='Polygon' and p.area>.021])
  assert r.area>.1 and r.is_valid
  floor(s,fill,r,z,.059,c,'Pavement',name,True,.016)
  layer.add(name,r,z+.011,kind,scale,tone,axis)
 west_landing(s,areas,shell,bl,apron,face)
 face('Union plaza',front,.119,'cbb7a0','Herringbone','ebdbc8',2.197,pi/4)
 face('Library walk border',band,.127,'ad8c75','Pavers','b0907d',1.803)
 face('North terrace',north.difference(timber),.122,'b9937e','Pavers','c78f77',2.593,-.423)
 for g in beds:floor(s,fill,g,.128,.101,'634c3c','Ground','Union planting bed',True,.052)
 layer.save('src/UnionGround.luau')
 return bl,apron,north

def build(part,parts,fill,areas,paths):
 s=here(part,parts)
 timber=terrace_deck(s,fill,areas)
 bl,apron,north=pave(s,fill,areas,timber)
 entrance_steps(s)
 cypress_walks(s,fill,areas,paths)
 rng=Random(5213208)
 trees=[(-9.62,-36.452,6.073,4.455,'Fan'),(-12.231,-37.63,5.111,4.139,'Fan'),
        (-10.007,-39.434,5.383,4.182,'Fan'),(-13.191,-42.728,6.705,4.182,'Date'),
        (-1.228,-32.21,5.084,4.135,'Fan'),(-.843,-34.806,6.011,4.773,'Fan'),
        (-.321,-36.189,4.546,4.161,'Fan'),(.173,-40.089,5.039,4.037,'Fan'),
        (-22.123,-49.104,5.214,4.237,'Date'),(-28.934,-50.305,5.977,4.132,'Fan'),
        (-12.516,-52.651,6.323,5.214,'Myrtle'),(15.029,-48.934,5.446,4.462,'Fan')]
 for i,(x,y,h,w,k) in enumerate(trees):
  assert bl.buffer(.084).covers(S.Point(x,y)),(x,y)
  florida.plant(s,x,y,h,w,k,521+i)
 library_walk_palms(s,bl)
 for p in S.get_parts(bl):
  if p.area<1:continue
  shape=p.buffer(-.277)
  if shape.is_empty:continue
  for ring in S.get_parts(shape.boundary):
   for j in range(round(ring.length/1.338)):
    q=ring.interpolate(j*1.339)
    if j%4==1:tuft(s,q.x,q.y,.125,rng,.647)
    else:shrub(s,q.x,q.y,rng,rng.uniform(.545,1.079))
  for line in S.get_parts(p.boundary):
   for a,b in zip(line.coords,list(line.coords)[1:]):
    if abs(complex(*a)-complex(*b))>.25:
     wall(s,'Edging',complex(*a),complex(*b),.098,.124,'aa7961','Brick',.179,False)
 for i,(x,y) in enumerate([(-8.717,-43.936),(-2.152,-31.413),(-13.451,-51.937),(4.238,-42.995),(-21.812,-48.394),(11.426,-40.268)]):
  walk_light(s.child(x,y,polar(pi*.107*i)),i in (1,2,4))
 for x,y,a in [(-24.39,-46.953,pi),(-13.16,-48.886,0),(-8.154,-42.694,pi/2),(9.532,-42.873,.313)]:
  bench(s.child(x,y,polar(a)))
 for i,(x,y) in enumerate([(2.526,-35.607),(4.073,-39.867),(-36.613,29.445),(-42.78,26.18),(-27.106,36.969),(-32.368,33.173)]):
  if i>=2:assert north.buffer(-1.36).contains(S.Point(x,y))
  shade_table(s.child(x,y,polar(.63*i)),['292c32','31353a'][i] if i<2 else None)
 # A small set of curving steps and handrails beside the elevated south patio.
 def rails(t,L):
  for side in (-1,1):
   x=side*1.631
   t.rod('Ramp rail',(x,-.021,1.013),(x,L,1.172),.057,'9c9c92')
   for j in range(3):t.cylinder('Stanchion',x,L*j/2,.103,.061,.91+j*.079,'919492')
 for a,b in [((-18.056,-45.776),(-19.41,-45.792)),((25.883,-33.628),(23.043,-30.407))]:
  d=complex(*b)-complex(*a)
  t=s.child(*a,d/abs(d)*-1j)
  rails(t,abs(d))
  for j in range(3):
   t.box('Paving step',0,abs(d)*(j+.5)/3,.102,3.219,abs(d)/3+.004,.021+.032*j,'cdb8a2','Concrete')
   t.box('Lip',0,abs(d)*j/3,.116+.032*j,3.22,.061,.023,'a5866a','Pavement')
 # Planter seating on the curved north terrace, leaving both mapped through routes open.
 for x,y,a in [(-39.284,30.843,2.354),(-31.31,39.296,2.128)]:
  t=s.child(x,y,polar(a+pi/2))
  t.box('Seat wall',0,0,.117,4.578,.501,.388,'b68570','Brick',solid=True)
  t.box('Seat wall cap',0,0,.505,4.645,.583,.088,'d7c5af','Concrete')

def library_walk_palms(s,beds):
 # SUout131-6: short fan palms growing together under the taller crowns.
 # Use the actual planting islands. Leave the paving, rail and seating alone.
 rng=Random(520312)
 inner=beds.buffer(-.268)
 for i,(x,y,h,w) in enumerate([
  (-8.994,-37.972,3.318,3.288),(-10.576,-35.775,4.491,3.226),
  (-11.152,-40.579,3.578,3.381),(-13.776,-36.818,4.242,3.443),
  (-1.188,-33.491,3.444,3.524),(-.636,-37.733,4.001,3.634),
  (.644,-41.299,3.677,3.261),(2.23,-43.01,3.575,3.728)]):
  assert inner.covers(S.Point(x,y)),(x,y)
  florida.tree(s.child(x,y,polar(i*2.41),.126),h,w,'Fan'+str(1+i%2),52560+i)
 # Close gaps below the palm trunks using staggered foliage instead of
 # a second row of equally sized shrubs. Keep the hardscape boundary visible.
 for i in range(198):
  x=rng.uniform(-15.9,-8.017) if i%2 else rng.uniform(-2.12,2.38)
  y=rng.uniform(-44.331,-29.947)
  if not inner.covers(S.Point(x,y)):continue
  if i%4==1:tuft(s,x,y,.126,rng,rng.uniform(.492,.829))
  else:shrub(s,x,y,rng,rng.uniform(.756,1.338))
 # A low edge of strap leaves along the walk between the two beds.
 for i in range(44):
  x,y=(-7.934,-35.253-.274*(i//2)) if i%2 else (-2.121+.047*(i//2),-30.573-.331*(i//2))
  if beds.buffer(-.137).covers(S.Point(x,y)):
   tuft(s,x,y,.126,rng,rng.uniform(.352,.553))
