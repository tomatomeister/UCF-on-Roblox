"""UCF 52. Register shell, voids and interiors using a common local frame."""
from union_space import *
import union_rooms as events
import union_atrium as core
import union_dining as food
import union_public as public

brick='a66955'
shade='804f42'
cream='d8bc9c'
sand='c9a181'
bronze='6b4035'
glass='345365'
buff='e0c49d'
terrace=4.39
west_mask=S.union_all([S.box(-150,-80,-48.32,85),S.box(-52,-25.05,-41.844,85)])
patio_mask=S.box(-2.05,-55,26,-25.911)
high_mask=room_shape('Cape Florida',.368)
chamber_mask=world(S.box(-7.615,-8.382,7.615,8.382).intersection(S.Point(0,.59).buffer(9.494,quad_segs=16)),-26.054+17.671j,polar(.798)).buffer(.119)
def upper(g):return local(g).difference(west_mask.union(patio_mask))
def edge_lines(s,geom,z,h,name,c,solid=False):
 for line in S.get_parts(geom):
  if not isinstance(line,S.LineString):continue
  for a,b in zip(line.coords,list(line.coords)[1:]):
   wall(s,name,complex(*a),complex(*b),z,h,c,'Brick',.228,solid)
def skylight_finish(records):
 # Existing-condition skylight photographs confirm amber translucent glass.
 # Maintain all serialized shell geometry and edit only pane finish.
 for item in records:
  if item['Name']=='Skylight panel':
   item['Properties'].update(Color=rgb(core.skylight_color),Transparency=core.skylight_transparency)

def roof(part,parts,g,fill):
 s=here(part,parts)
 region=local(g)
 main=upper(g)
 op=S.Point(*xy(atrium)).buffer(7.986,quad_segs=16)
 floor(s,fill,main.difference(S.union_all([high_mask,op,chamber_mask])),top,.218,'eeeae0','Concrete','Union roof')
 for area,z,title in [(west_mask,west,'Pegasus roof'),(patio_mask,terrace,'South patio roof')]:
  floor(s,fill,region.intersection(area),z,.208,'e2dfd3','Concrete',title)
  transition=area.boundary.intersection(region)
  if area is patio_mask:
   for ln in S.get_parts(transition):
    if not isinstance(ln,S.LineString):continue
    for a,b in zip(ln.coords,list(ln.coords)[1:]):
     left,right=sorted((a,b))
     if abs(left[1]-right[1])<.05 and right[0]-left[0]>15:
      south_bank(s,left[0],right[0],left[1])
     else:wall(s,'Patio return',complex(*a),complex(*b),z-.18,top-z+.34,cream,'Brick',.224)
  else:edge_lines(s,transition,z-.17,top-z+.347,'Step in roof',cream,True)
  # Close the upper storeys at the roof step without slicing the main hall.
  if area is west_mask:
   edge_lines(s,transition,floors[1]-.235,west-floors[1]+.162,'Upper level return',stone,True)
 for area,z in [(high_mask,stage_top),(chamber_mask,13.508)]:
  floor(s,fill,area,z,.211,'dad8cf','Concrete','High roof')
  edge_lines(s,area.boundary,top-.215,z-top+.229,'High room',brick,True)
  edge_lines(s,area.boundary,z-.033,.144,'Coping',paper)
 core.skylight(s)
 # Tall brick parapet around the lantern, with two chamfered corners.
 curb=S.Polygon([(-18,-14.08),(1.58,-14.08),(6.262,-9.522),(6.262,8.539),(-13.74,8.539),(-18,4.205)])
 annulus=curb.difference(op)
 floor(s,fill,annulus,top+1.216,.183,'dad8cd','Concrete','Lantern cap')
 edge_lines(s,curb.boundary,top-.101,1.382,'Lantern drum',brick)
 edge_lines(s,curb.boundary,top+1.21,.146,'Lantern coping',paper)
 for x,y in [(-41.98,-32.031),(35.776,21.475),(-46.77,-33.62),(-24.59,-38.17),(-78.54,-21.78)]:
  z=west if x<-48 else top
  s.box('Mechanical base',x,y,z,2.876,1.931,.198,'b3aca0')
  s.box('Air handler',x,y,z+.133,2.762,1.78,.794,'bbbeb9','Metal')
  for dx in (-.649,.649):
   s.cylinder('Fan',x+dx,y,z+.909,1.067,.098,'535456')
   s.cylinder('Fan hub',x+dx,y,z+1,.193,.072,'abaead')

def opening(s,center,width,base,h,n,traditional=True,ring=False):
 # True through-glass bays replace opaque walls under the exterior trim.
 t=s.child(center,0)
 c=bronze if traditional else 'c8c7bc'
 t.box('Window glass',0,0,base,width,.083,h,glass,'Glass',Transparency=.47,Reflectance=.12,solid=True)
 for i in range(n+1):
  t.box('Vertical mullion',width*(i/n-.5),-.028,base,.071,.156,h,c,'Metal')
 for z in (base,base+.32*h,base+h-.062):
  t.box('Horizontal mullion',0,-.027,z,width+.043,.157,.071,c,'Metal')
 t.box('Recessed sill',0,-.035,base-.128,width+.126,.398,.126,cream)
 if ring:
  for i in range(32):
   r=min(width,h)*.43
   a,b=i*pi/16,(i+1)*pi/16
   t.rod('Portal roundel',(r*cos(a),-.128,base+h*.503+r*sin(a)),(r*cos(b),-.128,base+h*.503+r*sin(b)),.057,bronze)
def south_bank(s,a,b,y):
 # Glazed band above the low cafe. The library walk sees the lettering
 # against the lighter corner of the upper wall.
 t=s.child(a,y)
 L=b-a
 def courses(x,w,z,h):
  t.box('Buff facing',x,0,z,w,.295,h,'deb893','Brick',solid=True)
  t.box('Plaster',x,.153,z,w,.053,h,'ede2cf','SmoothPlastic')
 for z,h,x0,x1 in [(terrace-.082,floors[2]-terrace+.082,2.409,L-3.712),(floors[2],top-floors[2],5.61,L-2.269)]:
  w=x1-x0
  courses(x0*.5,x0,z,h)
  courses((x1+L)/2,L-x1,z,h)
  courses((x0+x1)/2,w,z,1.127)
  courses((x0+x1)/2,w,z+3.233,h-3.233)
  opening(t,(x0+x1)/2,w,z+1.127,2.106,max(6,round(w/1.051)))
  for r in (.029,.229,.576,1.011,3.347):
   t.box('Stringcourse',L/2,-.164,z+r,L,.065,.062,'b28369','Brick')
  for j in range(5):
   t.box('Horizontal masonry',x0*.49,-.162,z+1.21+j*.413,x0-.437,.073,.06,'c0987b','Brick')
  t.box('Sill band',(x0+x1)/2,-.165,z+1.037,w+.214,.083,.102,'a76956','Brick')
 t.box('Roof coping',L/2,0,top-.077,L+.18,.518,.237,stone)
 t.label('Union sign shadow','Student Union',3.009,-.203,11.835,5.061,.71,'704026',face='Back')
 t.label('Union sign','Student Union',2.984,-.248,11.886,5.061,.719,'efb857',face='Back')

def bay(s,start,end,z,H,level,arched,solid_wall,modern):
 L=end-start
 if L<.019:return
 t=s.child((start+end)*.5,0)
 c=brick if level==0 or arched or modern else cream
 def lining(x,z0,w,h):
  t.box('Painted lining',x,.159,z0,w,.048,h,'f0e9dc' if not level or modern else 'efe4d2','SmoothPlastic')
  if z0==z:
   t.box('Base trim',x,.187,z0+.015,w,.034,.153,'544d49','Metal')
   if not modern:t.box('Wall dado',x,.187,z0+.172,w,.032,min(h-.182,.707),'d8b995','SmoothPlastic')
 if L<2.92 or solid_wall:
  t.box('Brickwork',0,0,z,L+.029,.296,H,c,'Brick',solid=True)
  lining(0,z,L,H)
  return
 # Conventional facade runs use grouped red-metal ribbon windows. The
 # renovation wall on the curved dining side has taller full-height panes.
 count=1 if arched else max(1,round(L/((3.52 if level<2 else 4.38) if modern else 11.286)))
 module=L/count
 for j in range(count):
  x=module*(j+.5-count*.5)
  width=module*(.714 if not modern else .49 if level<2 else .68)
  if arched:width=min(3.879,module-.453)
  h=min(H-.338,2.979 if modern else 2.51 if arched else 1.944 if level else 2.327)
  sill=H-h-.624 if arched else (.439 if modern else .913 if not level else .893)
  sill=max(.206,min(H-h-.13,sill))
  t.box('Spandrel',x,0,z,module+.029,.288,sill,c,'Brick',solid=True)
  t.box('Window head',x,0,z+sill+h,module+.029,.288,H-sill-h,c,'Brick',solid=True)
  lining(x,z,module,sill)
  lining(x,z+sill+h,module,H-sill-h)
  for d in (-1,1):
   t.box('Brick reveal',x+d*(width+module)*.25,0,z+sill,(module-width)*.5+.014,.296,h,c,'Brick',solid=True)
   lining(x+d*(width+module)*.25,z+sill,(module-width)*.5,h)
  opening(t,x,width,z+sill,h,max(2,round(width/1.044)),not modern,arched)
  if not modern:
   for a in (-.131,h+.093):
    t.box('Soldier course',x,-.165,z+sill+a,width+.24,.071,.121,'b97e64','Brick')
   for d in (-1,1):
    t.box('Recess block',x+d*(width/2+.185),-.166,z+sill+h-.361,.293,.061,.284,'e2c39e')
def north_portal(s,door,L,primary):
 # The north food court entrance straddles two short mapped facade edges.
 # CPPI's completed-building photograph shows a two-storey glazed portal,
 # cream pilasters, a tall transom and a continuous glazed middle level.
 # Keep the mapped sliding door seam and the building's existing floors.
 a,b=-L/2,L/2
 left,right=max(a,door-2.02),min(b,door+2.02)
 for x0,x1 in ((a,left),(right,b)):
  if x1-x0>.02:bay(s,x0,x1,0,floors[2],0,False,True,True)
 # Lower sidelights share the panel datum but leave its full travel clear.
 for x0,x1 in ((left,min(right,door-1.245)),(max(left,door+1.245),right)):
  if x1-x0<.04:continue
  w=x1-x0;x=(x0+x1)/2
  s.box('North entry plinth',x,0,0,w,.288,.15,brick,'Brick',solid=True)
  opening(s,x,w,.15,2.927,1,False)
 panes=4 if L>3 else 2
 opening(s,(left+right)/2,right-left,3.078,floors[1]-3.078,panes,False)
 opening(s,(left+right)/2,right-left,floors[1]+.065,3.36,panes,False)
 s.box('North entry glass head',(left+right)/2,0,floors[1]+3.425,right-left,.288,floors[2]-floors[1]-3.425,cream,'Brick',solid=True)
 s.box('North entry intermediate rail',(left+right)/2,-.07,floors[1]-.07,right-left,.182,.138,'c6c9c5','Metal')
 # The facade above the portal remains in red brick with a wide top window.
 width=L*.73;x=(a+b)/2;z=floors[2]
 s.box('North upper spandrel',x,0,z,L+.018,.288,.505,brick,'Brick',solid=True)
 s.box('North upper head',x,0,z+3.05,L+.018,.288,top-z-3.05,brick,'Brick',solid=True)
 for side in (-1,1):s.box('North upper brick pier',x+side*(L+width)/4,0,z+.505,(L-width)/2+.008,.288,2.545,brick,'Brick',solid=True)
 opening(s,x,width,z+.505,2.545,2,False)
 s.box('Dining cornice',x,-.139,top-.94,L+.1,.919,.894,'e1d1b5')
 if primary:
  # Use one continuous frame at the shared mapped vertex, not two subtly
  # rotated copies from the short edge segments.
  p=s.loc(door,0)
  t=Site(s.put,s.parts,p,-U*polar(.061))
  for side in (-1,1):
   t.box('Food hall portal pier',side*2.284,-.46,.02,.574,1.014,8.371,'e4d8c4','SmoothPlastic',solid=True)
   for j in range(1,12):
    t.box('Food hall stone joint',side*2.284,-.979,j*.677,.576,.028,.016,'c2b8a7','SmoothPlastic')
  t.box('Food hall portal lintel',0,-.46,7.84,5.142,1.079,.65,'e8ddc8','SmoothPlastic')
  t.box('Food hall lintel coping',0,-.508,8.448,5.234,1.139,.097,'f0e6d6','SmoothPlastic')
  t.box('Food hall portal soffit',0,-.471,7.817,4.02,1.002,.052,'e6dfd2','SmoothPlastic')
  for x in (-1.17,1.17):disk(t,x,-.458,7.811,.103,False)

def edge(part,parts,a,b,g,entry):
 p=(a+b)*.5
 length=abs(a-b)
 u=(b-a)/length
 if not g.contains(S.Point(*xy(p+.117j*u))):u=-u
 s=Site(part,parts,p,u)
 mid=rel(p)
 line=S.LineString([xy(a),xy(b)])
 doors=sorted(((complex(d.x,d.y)-p)/u).real for d in entry if d.distance(line)<.31)
 main=abs(mid-complex(-5.77,-19.38))<1.12
 modern=-41<mid.real< -4.51 and mid.imag>18.132
 if modern and doors and length<6.1 and abs(mid-complex(-7.145,37.94))<2:
  north_portal(s,doors[0],length,length>3 or mid.real>-7.145)
  return
 if abs(mid.real+4.42)<.19 and 38.03<mid.imag<45.7:
  # Adjacent brick return and a narrow fixed service-door front in the
  # contractor's completed exterior photo. It is not a visitor entrance.
  s.box('North service brick return',0,0,0,length+.015,.296,top,brick,'Brick',solid=True)
  s.box('North service inner lining',0,.163,0,length,.041,top,'efe5d3','SmoothPlastic')
  s.box('North service frame',.61,-.175,.018,1.103,.12,2.228,'394a52','Metal')
  s.box('North service door',.61,-.249,.043,1.011,.066,2.18,'3d646f','SmoothPlastic')
  s.box('North service sight glass',.842,-.29,1.24,.138,.029,.448,'162b36','Glass')
  return
 buried=(mid.real<-53.4 and (mid.imag>14 or mid.real< -85 or mid.imag< -19)) or (mid.real>24 and mid.imag>3)
 # Only the long east and south walls change height within a single run.
 cuts=[-length*.5,length*.5]
 for mask in (west_mask,patio_mask):
  for q in S.get_parts(local(line).intersection(mask.boundary)):
   if not isinstance(q,S.Point):continue
   x=((complex(*q.coords[0])-mid)/(u/U)).real
   if abs(x)<length*.5-.13:cuts.append(x)
 cuts=sorted(set(cuts))
 for f0,f1 in zip(cuts,cuts[1:]):
  r=mid+(u/U)*(f0+f1)/2
  H=west if west_mask.covers(S.Point(*xy(r))) else terrace if patio_mask.covers(S.Point(*xy(r))) else top
  zs=[0]+[floor_z for floor_z in floors[1:] if floor_z+.916<H]+[H]
  for level,(start,end) in enumerate(zip(zs,zs[1:])):
   h=end-start
   lower=f0
   for d in doors if not level else []:
    if d+1.244<f0 or d-1.244>f1:continue
    a0,b0=max(f0,d-1.245),min(f1,d+1.245)
    bay(s,lower,a0,0,h,0,False,buried,modern)
    if b0-a0>.025:
     opening(s,(a0+b0)*.5,b0-a0,3.078,h-3.078,3,False)
    lower=max(lower,b0)
   bay(s,lower,f1,start,h,level,main,buried,modern)
   L=f1-f0
   c=(f0+f1)/2
   if level:
    if modern:
     s.box('Dining limestone spandrel',c,-.171,start-.54,L+.019,.107,.69,'dfc5a1','SmoothPlastic')
     s.box('Dining limestone lower joint',c,-.23,start-.54,L+.019,.025,.026,'b8a48d','SmoothPlastic')
    else:
     s.box('Belt course',c,-.089,start-.157,L+.018,.306,.211,buff)
     s.box('Brick welt',c,-.151,start+.115,L+.024,.085,.082,'b27f68','Brick')
   if level and not modern:
    for b in (.324,.657):
     s.box('Brick detail',c,-.151,start+b,L+.011,.04,.046,'ba866b','Brick')
   if level==len(zs)-2:
    s.box('Limestone cap',c,-.035,H-.104,L+.1,.432,.255,stone)
    if modern:s.box('Dining cornice',c,-.138,H-.94,L+.264,.919,.894,'e9dcc1')
 if main:
  s.arch('Cast stone arch',0,-.273,3.069,5.092,.428,.893,4.532,cream)
  for side in (-1,1):s.box('Arch spring',side*2.43,-.169,.01,.321,.546,3.073,cream)
 for d in doors:
  t=s.child(d,0)
  for dx in (-1.898,1.898):
   if abs(d+dx)<length*.5-.42:
    # Local trim at the entry. Sidelights only where the bay is long enough.
    if main:
     t.box('Portal frame',dx,-.171,.169,.975,.069,2.831,bronze,'Metal')
     t.box('Portal side light',dx,-.219,.26,.831,.035,2.574,glass,'Glass')
  if modern:
   for dx in (-2.24,2.24):
    t.box('Food hall portal',dx,-.38,0,.409,.873,8.371,'eadcbd')
   t.box('Food hall lintel',0,-.39,8.134,4.86,1.051,.514,stone)
  if abs(mid-complex(-46.441,18.062))<.8 and abs(rel(t.o)-complex(-52.57,17.78))<.8:
   # The smaller cream portal at the west end of the north facade is
   # visible in the same completion photograph. Retain the mapped opening.
   # Shallow returns at the boardwalk keep the mapped facade walk clear.
   for dx in (-1.63,1.63):
    t.box('North west portal pier',dx,-.082,.012,.382,.306,3.638,'e5dac5','SmoothPlastic',solid=True)
   t.box('North west portal lintel',0,-.113,3.36,3.68,.394,.452,'e7ddc9','SmoothPlastic')
   t.box('North west portal coping',0,-.143,3.79,3.77,.462,.092,'eee5d6','SmoothPlastic')
def doors(part,parts,door,q,u):
 # All hardware is parented to the activated panel. The shared server
 # controller tweens these and the glass together.
 t=Site(part,parts,q,u)
 ix=len(parts)
 frame='c3c7c4' if abs(rel(q)-complex(-7.145,37.94))<.1 else bronze
 for x in (-1.136,0,1.136):t.box('Union entry stile',x,0,.079,.071,.172,2.955,frame,'Metal')
 for z in (.079,1.012,2.939):t.box('Door rail',0,0,z,2.371,.171,.097,frame,'Metal')
 for side in (-1,1):
  for dy in (-.132,.134):
   t.cylinder('Entry pull',side*.154,dy,.938,.039,.694,'c7c1b7')
 door['Children'].extend(parts[ix:])
 del parts[ix:]
 exit_light(t,0,.203,3.161,True)
def indoor(part,parts,fill,g):
 s=here(part,parts)
 main=upper(g)
 for i in (1,2):
  void=core.opening(i).union(core.stair_hole())
  if i==1:void=void.union(food.stair_space())
  slab=main.difference(void)
  tone='585250' if i==1 else '6c6053'
  floor(s,fill,slab,floors[i],.205,tone,'Fabric','Union carpet',precision=.013)
  floor(s,fill,slab,floors[i]-.204,.022,'f2eee5','SmoothPlastic','Gallery soffit',False,.016)
  cap=floors[i]-.227
  excluded=S.union_all([room_shape('Key West',.295)]) if i==2 else S.Polygon()
  lamp_grid(s,slab.difference(excluded).buffer(-.32),cap,6.64)
 # The third-floor ceiling and both lighting wells are open through the roof.
 lit=main.difference(S.union_all([high_mask,chamber_mask,S.Point(*xy(atrium)).buffer(8.211)]))
 floor(s,fill,lit,top-.214,.028,'f6f4ec','SmoothPlastic','Union ceiling',False)
 lamp_grid(s,lit.buffer(-.46),top-.245,6.84)
 low=local(g).intersection(west_mask).difference(room_shape('Pegasus',.224))
 lamp_grid(s,low.buffer(-.31),west-.219,5.44)
 for x,y,z in [(-42.95,-30.313,3.183),(-40.332,1.213,3.414),(-51.948,-1.61,4.68),(-52.411,11.87,4.21),(-53.199,-14.48,4.66)]:
  lamp(s.box('Arcade light',x,y,z,.037,.034,.024,white,Transparency=1),.821,29)
 core.hall(s,fill,local(g))
 core.skylight_interior(s)
 core.elevator(s)
 events.events(s,fill)
 food.dining(s,fill,main)
 public.ground(s)
 public.study(s)
 public.chamber(s,fill)
 public.partitions(s)
 core.perimeter_seating(s,fill,local(g),main)
