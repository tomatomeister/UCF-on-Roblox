import washington
import tower_shell,tower_court,student_union,union_gardens
import community127
import memory_mall,knights_plaza,arena_shell,arena,plaza_crossings
import millican,reflecting,hitt,florida
import greenhouse126 as gh126
import arrival122
import studies121 as s121
import studies120 as s120
import studies119 as s119
import elevations118 as ext118
import transit
import ballpark
import greek_fronts as gp
import site_studies as study
import portals
import canopy
import elevations
from validate import *
import landscape,district,podium,plaza,facades,grades,parking,honors,details,landmarks,residence,public_spaces
import argparse,math,random
parser=argparse.ArgumentParser(description='Generate campus geometry from cached research.')
parser.add_argument('--building',action='append',default=[],metavar='AREA_ID',help='Regenerate existing non-garage building models using cached terrain; repeat for multiple buildings.')
parser.add_argument('--union-interior',action='store_true',help='Retain the existing Student Union shell and generate only the public interior.')
args=parser.parse_args()
selected=set(args.building)
if args.union_interior and selected!={student_union.key}:
 parser.error('--union-interior requires --building '+student_union.key)
random.seed(132)
C=areas['a2318457'][1]
if selected:
 existing={r['area']:r for r in csv.DictReader(open('generated.csv'))}
 for ident in selected:
  if ident not in existing or ident not in B or not C.covers(B[ident][1].centroid):
   parser.error(f'Unknown existing campus building: {ident}')
  if B[ident][0].get('parking')=='multi-storey' or existing[ident]['name'].startswith('Parking Garage'):
   parser.error(f'{ident} requires a full build to regenerate parking rows')
 grades.load()
else:
 grades.fit(areas,C,dem,proj,toDEM)
S=3.57
base=None
parts=[]
def write(name,cls='Folder'):
 if name in ("Landscape","Promenade"):print(name,"crowns adjusted",canopy.fit(parts,B,C))
 Path('world/'+name+'.model.json').write_text(json.dumps(dict(ClassName=cls,Children=parts),separators=(',',':')))
 parts.clear()
def part(name,p,y,size,col,mat='Concrete',u=1,cls='Part',rot=None,**kw):
 if min(size)<.015:return
 if kw.get('CanCollide')==False:
  kw.setdefault('CanTouch',False)
  kw.setdefault('CanQuery',False)
 if min(size)<.09:kw.setdefault('CastShadow',False)
 R=rot or [u.real,0,u.imag,0,1,0,-u.imag,0,u.real]
 pos=[p.real*S,(y+(grades.z(p) if base is None else base))*S,-p.imag*S]
 prop=dict(Anchored=True,Size=[round(a*S,4) for a in size],Color=[v/255 for v in bytes.fromhex(col)],Material=mat,CFrame=[round(x,6) for x in pos+R],**kw)
 assert max(prop['Size'])<=2048,(name,size)
 parts.append(dict(ClassName=cls,Name=name,Properties=prop))
def fill(g,y,h,col,mat,detail=.4):
 outline=g.simplify(detail)
 try:
  triangles=s.constrained_delaunay_triangles(outline)
 except s.errors.GEOSException:
  # GEOS on Linux can retain near-coincident vertices after rotations.
  # Snap only on failure, at sub-micrometre precision, and check coverage.
  snapped=s.set_precision(outline,1e-7)
  assert outline.symmetric_difference(snapped).area<.0001
  triangles=s.constrained_delaunay_triangles(snapped)
  assert snapped.symmetric_difference(s.union_all(s.get_parts(triangles))).area<.0001
 for tri in s.get_parts(triangles):
  v=[complex(*p) for p in list(tri.exterior.coords)[:3]]
  a,b,c=max(((v[j],v[j-2],v[j-1]) for j in range(3)),key=lambda t:abs(t[0]-t[1]))
  u=(b-a)/abs(b-a); foot=a+u*((c-a)/u).real
  if abs(c-foot)<.015:continue
  up=(c-foot)/abs(c-foot)
  for end in (a,b):
   if abs(foot-end)<.015:continue
   back=(foot-end)/abs(foot-end)
   rot=[0,up.real,back.real,up.real*back.imag-up.imag*back.real,0,0,0,-up.imag,-back.imag]
   part('Section',(end+c)/2,y-h/2,(h,abs(c-foot),abs(foot-end)),col,mat,cls='WedgePart',rot=rot)
def edges(g):
 for poly in s.get_parts(g):
  for r in s.get_rings(poly):
   pts=[complex(*p) for p in r.coords]
   yield from zip(pts,pts[1:])
if not selected:
 base=0
 grades.terrain(part,reflecting.basin().union(hitt.terrain_cut(areas[hitt.key][1])).union(union_gardens.terrace_cut()),fill)
 base=None
 part('Tower III • East walk',356+507j,.11,(2,.1,2),'FFFFFF',cls='SpawnLocation',Transparency=1,Duration=0,Neutral=True)
 write('Ground')
 for i,(t,g) in areas.items():
  if not C.intersects(g) or 'building' in t:continue
  if t.get('highway')=='pedestrian' and t.get('area')=='yes':
   if i=='a669775858':
    fill(g.intersection(C).difference(union_gardens.terrace_cut()),.082,.1,'cbbda6','Concrete',.016)
   else:fill(g.intersection(C),.082,.1,'cbbda6','Concrete',.16)
  elif i=='a545437624':continue
  elif t.get('natural')=='water':fill(g.intersection(C),.038,.14,'264755','Glass',.7)

  elif t.get('leisure')=='swimming_pool':landscape.water(part,parts,g,fill,edges,i)
  elif i=='a37023055':
   fill(g,.036,.09,'a84940','Concrete',.23)
   district.lanes(part,parts,g)
  elif t.get('leisure')=='pitch':
   tennis=t.get('sport')=='tennis'
   fill(g,.063,.1,'527996' if tennis else '41734a','Concrete' if tennis else 'Grass')
   if i=='a315876530':ballpark.diamond(part,fill,g)
   if i!='a315876472' and C.covers(g.centroid):district.stripe(part,parts,g,t.get('sport'))
 pavement=parking.surface(areas,C)
 fill(pavement,.02,.1,'64686c','Asphalt',.08)
 write('Surfaces')
 base=grades.z(millican.position(reflecting.X,reflecting.Y))
 assert abs(base-reflecting.datum)<.001,'Check water elevation against the new terrain.'
 reflecting.build(part,parts,areas,fill)
 write('ReflectingPond')
 base=grades.z(memory_mall.O)
 memory_mall.build(part,parts,fill,areas,data,local)
 write('MemoryMall')
 base=grades.z(knights_plaza.O)
 knights_plaza.build(part,parts,fill,areas,data,local)
 write('KnightsPlaza')
 base=grades.z(tower_shell.O)
 assert abs(base)<.001
 tower_court.build(part,parts,fill,areas,data,local)
 write('TowerCourt')
 base=grades.z(student_union.O)
 assert abs(base-.245)<.001
 union_gardens.build(part,parts,fill,areas,{i:local(s.from_wkt(g)) for i,t,g,*_ in data if i in union_gardens.bridges})
 write('UnionGrounds')
 base=0
 transit.paving(part,grades.road)
 s121.paving(part,grades.road)
 for i,t,raw,*_ in data:
  if not i.startswith('w') or 'highway' not in t:continue
  # These two crossings and the paved median are made as one assembly.
  if i in plaza_crossings.crossings or i in ('w479401357','w479401358','w157935030','w304987983','w1416775260'):continue
  h=t['highway']
  g=local(s.from_wkt(raw)).intersection(C.buffer(10))
  if i=='w1416775259':
   from mensa_walk import side,E,A
   g=s.LineString([g.coords[0],*[details.pair(E+A*z) for z in side[1:]],*list(g.coords)[7:]])
  if i=='w1416775261':
   from mensa_walk import east_sidewalk
   g=east_sidewalk(g.coords)
  if i=='w479401356':
   from mensa_walk import adjusted
   g=adjusted(g.coords)
  if i in plaza_crossings.carriageways:g=plaza_crossings.corridor(i,g,knights_plaza)
  if g.is_empty:continue
  foot=h in ('footway','path','cycleway','steps','pedestrian','bridleway')
  width=parking.width(t)
  if i in ('w208580236','w334887931'):
   # The recessed stairs and approach supply the walking surface here.
   # Clip the underlying path including its shoulder and end overrun.
   g=g.difference(union_gardens.terrace_cut().buffer(width/2+.68))
  # Keep the full clear width across the sloping northern edge of the Mall.
  if i in ('w159918713','w159918716'):width=memory_mall.walks[int(i[1:])]
  if i in ('w1416801657','w1312695363','w1416801658'):width=5.64
  if t.get('area')=='yes' or i=='w334901079':continue
  for line in s.get_parts(g.simplify(.16).segmentize(450)):
   pts=[complex(*p) for p in line.coords]
   for a,b in zip(pts,pts[1:]):
    if abs(a-b)<.05:continue
    u=(b-a)/abs(b-a)
    grades.road(part,a,b,width,.066 if foot else .025,.1,'d5cdba' if foot else '505358','Concrete' if foot else 'Asphalt',t.get('name',h),min(.6,width*.22))
    if t.get('footway')=='crossing':
     for j in range(int(abs(a-b))):grades.road(part,a+u*(j+.275),a+u*(j+.725),width,.132,.025,'faf4de','SmoothPlastic','Crosswalk',paint=True)
  if h in ('primary','secondary','tertiary','unclassified') and not g.is_empty:
   for line in s.get_parts(g.simplify(.3).segmentize(430)):
    pts=[complex(*v) for v in line.coords]
    for a,b in zip(pts,pts[1:]):
     if abs(b-a)<1:continue
     u=(b-a)/abs(b-a)
     if t.get('oneway')!='yes':
      grades.road(part,a,b,.13,.092,.021,'edc65b','SmoothPlastic','Lane',paint=True)
     else:
      for n in range(int(abs(b-a)/9)):
       grades.road(part,a+u*(n*9+1.5),a+u*(n*9+4.5),.12,.092,.021,'ede9da','SmoothPlastic','Lane',paint=True)
 write('Ways')
 base=None
 planner=parking.Planner(part,*parking.features(data,local,C,areas))
 for j,lot in enumerate(s.get_parts(pavement)):
  if lot.area>400:planner.layout(lot,.02,'surface-'+str(j))
 parking.islands(part,fill,areas,pavement,C,parking.features(data,local,C,areas,True))
 parking.garage_d_refuge(part,fill,planner.rows)
 write('Parking')
 plaza.shade(part,parts,fill,areas)
 write('Plaza')
levels={'132':7,'137':2,'50':5,'40':3,'91':4,'95':2,'52':3,'2':5,'1':4,'88':3}
info={r[2]:(r[0],r[1]) for r in audit}
inventory=[]
for i,(tags,g) in B.items():
 if not C.covers(g.centroid):continue
 # Keep the original seeded colour sequence when skipping unrelated buildings.
 if selected and i not in selected:
  random.choice(['bc795b','d6bc98','d3c3a8','cc956e'])
  continue
 base=grades.z(complex(*g.representative_point().coords[0]))
 if args.union_interior:
  model=json.loads(Path('world/Buildings/'+i+'.model.json').read_text())
  first=next(j for j,obj in enumerate(model['Children']) if obj['Name']=='Union carpet')
  parts.extend(model['Children'][:first])
  student_union.skylight_finish(parts)
  student_union.indoor(part,parts,fill,g)
  row=existing[i]
  inventory.append([i,row['name'],row['UCF'],row['estimated_m'],len(parts),row['status']])
  write('Buildings/'+i,'Model')
  continue
 k,name=info.get(i,('',tags.get('name',i)))
 if i==s120.center:name='Wayne Densch Center for Student-Athlete Leadership'
 if i==s121.lab:name='MMAE Laboratory'
 if i in s119.names:name=s119.names[i]
 if i in transit.shelters:name='LYNX transit shelter '+str(1+transit.shelters.index(i))
 if i==transit.station:name='Fire Station 65'
 if i=='a315876490':name='John Euliano Park'
 if i=='a1839585488':name='Celeste Hotel entrance wing'
 if k=='95':g=honors.court(part,parts,fill,g)
 if i=='a4228005':name='Bounce House';k='135'
 count=levels.get(k,int(float(tags.get('building:levels','2').split(';')[0])))
 revised=i in study.baseline and not k
 if revised:count=study.levels(i,tags,g)
 if i==gp.F:count=1
 if i in elevations.profiles:count=elevations.profiles[i][1]
 if district.lake(name):count=3
 height=count*3.7
 if study.shelter(i,tags):height=3.6
 if k=='95':height=4.57;count=1
 if k=='1':height=millican.H;count=3
 if k=='2':height=hitt.south_height;count=4
 if k=='52':height=student_union.stage_top
 if i=='a4228005':height=16
 if i=='a1839585488':height=5.06
 col={'132':'e6b493','135':'e8e3d6','137':'e1b18b','88':'c4a179','50':'d7b899','2':'9e5844','1':'a36b45','95':'965b44','40':'923b42','91':'8f5146','52':'d3ae86'}.get(k,random.choice(['bc795b','d6bc98','d3c3a8','cc956e']))
 if i in facades.towers:col='edbd9a'
 if district.lake(name):col='935c47'
 col=facades.brick.get(i,col)
 if i in elevations.profiles:col=elevations.profiles[i][2]
 garage=tags.get('parking')=='multi-storey' or name.startswith('Parking Garage')
 if revised:col=study.finish(i,tags,g)
 if i==ext118.sprk:height=12.33;count=3
 if i in ext118.colors:col=ext118.colors[i]
 if i in s120.colors:
  col=s120.colors[i]
  count=3 if i==s120.center else 1
  height=11.1 if i==s120.center else 5.92
 if i==s119.house:col='e6dfca'
 if i in gp.colors:col=gp.colors[i]
 if i==washington.key:
  washington.build(part,parts,fill,g,areas)
  inventory.append([i,name,k,height,len(parts),'reference-based sample interior'])
  write('Buildings/'+i,'Model')
  continue
 if garage:
  col='bdb6a6'
  count=parking.levels(name,g)
  height=(count-1)*3.35
 roof=podium.silhouette(part,parts,fill,g,edges) if k=='132' else g
 if k=='135':
  district.stadium(part,parts,fill,g)
  for a,b in edges(g.simplify(.44)):
   if abs(b-a)<2:continue
   c=(a+b)/2
   if abs(c-(719+691j))<87:continue
   u=(b-a)/abs(b-a)
   for z in (6.26,11.8,15.84):
    part('Rim beam',c,z,(abs(b-a)+.1,.32,.89),'c2c0b7','Metal',u,CanCollide=False)
   part('Bowl rib',a,8.05,(.42,15.8,.89),'9b9b97','Metal',u,CanCollide=False)
 elif k=='132':
  roof=tower_shell.roof(part,parts,fill,roof)
  tower_shell.cap(tower_shell.Site(part,parts,residence.O,residence.U))
 elif k=='50':
  arena_shell.roof(part,parts,g,fill)
  height=arena_shell.top
 elif k=='2':hitt.roof(part,parts,fill,g)
 elif k=='52':student_union.roof(part,parts,g,fill)
 elif i==gh126.key:height=gh126.create(part,parts,g)
 elif i in s121.custom:height=s121.create(part,parts,i,g,fill)
 elif i in s119.custom:height=s119.create(part,parts,i,g)
 elif i in transit.shelters:
  transit.platform(part,parts,g,i,areas)
  height=4.4
 elif i==transit.station:
  transit.firehouse(part,parts,g)
  height=7.4
 elif i in study.seating:
  if i=='a315876490':ballpark.stadium(part,parts)
  else:study.stands(part,fill,i,g)
  height=13.81 if i=='a315876490' else 4.512
 else:fill(roof,height,.22,'aaa799' if garage else '747879' if k=='2' else 'e1dfd3','Concrete',.18)
 if i in elevations.profiles:
  profile=elevations.profiles[i][0]
  if profile in elevations.houses:elevations.portico(part,g,profile,height)
  if profile==74:
   center=complex(*g.centroid.coords[0])
   part("Observatory dome",center,height,(10.41,10.41,10.41),"a7acb2","Metal",Shape="Ball",CanCollide=False)
 if k=='88':district.rwc(part,parts)
 if garage:planner.layout(g,height,i,True)
 elif i=='a309479674':district.pale_hip(part,g,height,'8c4634','9e5441')
 elif i in ('a542581696','a319837354'):district.pale_hip(part,g,height)
 elif i=='a1652843846':
  # Low administration roof. Separate the longer service wing from the main block.
  district.pale_hip(part,s.Polygon([(278,-937),(304,-933),(301,-907),(275,-911)]),height)
  district.pale_hip(part,s.Polygon([(259,-926.9),(275.9,-924.5),(273.8,-909),(256.9,-911.4)]),height)
  district.pale_hip(part,s.Polygon([(248,-929),(260,-927.4),(259,-919.4),(247,-921)]),height)
 elif i in elevations.profiles and elevations.profiles[i][0] in elevations.pitched:elevations.roof(fill,g,elevations.profiles[i][0],height)
 elif k in ('2','52') or i==gh126.key or i in s121.custom or i in s119.custom or i==transit.station or i in study.seating or study.shelter(i,tags) or i==study.tank:pass
 elif i in study.greek or i in study.green or tags.get('roof:shape')=='gabled':elevations.roof(fill,g,115 if i in gp.colors else 100 if i in study.greek else 105,height)
 elif district.lake(name):district.hip(part,g,height)
 elif k!='50' and i!='a4228005' and g.area>450 and tags['building']!='roof':landmarks.roof(part,parts,tower_shell.shifted_equipment(roof) if k=='132' else roof,height,i)
 entry=[d for n,d,_ in doors if g.boundary.distance(d)<.6] if k else []
 if k=='50':
  assert len(entry)==1
  entry.extend(arena_shell.more_doors(g))
 if (entry or k=='137') and k!='2':fill(g,.149,.15,"d9cec0","Marble",.17)
 shops={}
 if k=='132':
  shops=plaza.tenants(g)
  entry.extend(shops)
 if k=='137':
  for fid,meta,raw,*_ in data:
   if fid.startswith('n') and meta.get("name") in ["Domino's","Subway","Dunkin'","West Plaza Mail Center","KC Beauty Lounge"]:
    loc=local(s.from_wkt(raw))
    if g.covers(loc):
     d=g.boundary.interpolate(g.boundary.project(loc))
     entry.append(d);shops[d]=meta["name"]
 holes=s.union_all([d.buffer(1.24) for d in entry])
 shell=s.Polygon(max(s.get_parts(g),key=lambda p:p.area).exterior) if k=='135' else g
 for a,b in edges(shell.simplify(.4 if i==gp.K else .18)):
  L=abs(b-a)
  if L<.05:continue
  u=(b-a)/L;p=(a+b)/2
  if i==gh126.key or i in s121.custom or i in s119.custom or i in study.seating or i in transit.shelters or i==transit.station:continue
  if study.shelter(i,tags):
   if L>1:
    part('Support',a,height/2,(.21,height,.21),'6a6864','Metal')
    part('Shelter edge',p,height-.175,(L+.08,.39,.245),'856853' if i=='a542574626' else '646963','Metal',u)
   continue
  if k=='2':
   hitt.shell(part,parts,a,b,g,entry)
   continue
  if k=='50':
   arena_shell.edge(part,parts,a,b,g,entry)
   continue
  if k=='52':
   student_union.edge(part,parts,a,b,g,entry)
   continue
  if k=='1':
   millican.wall(part,parts,a,b,g,entry)
   continue
  if k in ('40','91') and abs(p-public_spaces.joint)<1.2 and L>50:
   if k=='40':
    part('Shared header',p,(height+3.89)/2,(L,height-3.89,.34),'dad1bb','Concrete',u)
    for end in (-1,1):
     part('Atrium connection',p+end*u*(L/4+1.4),1.945,(L/2-2.8,3.89,.36),'a76a51','Brick',u)
   else:
    part('Upper atrium',p,(height+11.1)/2,(L,height-11.1,.34),'ead7ae','Concrete',u)
   continue
  if k=='95' and (honors.west_side(part,parts,a,b) or
                  honors.interior_windows(part,parts,a,b,height,col)):continue
  if k=='132' and tower_shell.edge(part,parts,a,b,g,holes):continue
  if k=='132' and residence.wall_span(a,b):
   residence.frontage(part,parts,a,b)
   continue
  line=s.LineString([details.pair(a),details.pair(b)])
  cut=bool(entry and holes.intersects(line))
  rear=(p-residence.O)/residence.U
  retail=k=='132' and rear.imag>44.1 and abs((u/residence.U).real)>.95 and L>3 and (-53<rear.real< -15 or rear.real>32)
  short=k=='132' and podium.low(a,b)
  if retail:plaza.storefront(part,parts,a,b,cut)
  low=3.03 if cut or retail else 0
  mat='Brick' if k not in ('2','50','132') else 'Concrete'
  if i in facades.towers:mat='Concrete'
  west_stands=k=='135' and p.real<644 and 641<p.imag<746
  if west_stands:mat='Metal'
  if i in elevations.profiles and 101<=elevations.profiles[i][0]<=114:mat="Concrete"
  if revised and (i==s119.house or i in gp.colors or i in study.industrial or i in study.hotel or i in study.green or i==study.tank or i in study.arts or i=='a319837340'):mat='Concrete'
  walltop=5.65 if short else height
  part('Facade',p,(walltop+low)/2,(L+.08,walltop-low,.28),'303237' if west_stands else col,mat,u)
  if cut and not retail:
   for seg in s.get_parts(line.difference(holes)):
    if seg.length>.03:part('Entry wall',complex(*seg.centroid.coords[0]),low/2,(seg.length,low,.28),'303237' if west_stands else col,mat,u)
  if short:
   podium.shop(part,parts,a,b,cut,retail)
   continue
  if k=='132' and L>2:
   part('Stucco',a,height/2,(.56,height,.56),'fff3df','Concrete',u)
   for h in range(1,7):part('Trim',p,h*3.7,(L,.28,.39),'fff2dd','Concrete',u)
   part('Masonry',p,1.65,(L,3.3,.38),'ac7161','Brick',u) if not cut and not retail else None
  if revised and not garage and (L>=3 or i==study.tank):
   if i in s120.colors:
    s120.draw(part,parts,i,a,b,g,height)
    continue
   if i==s119.house:s119.portico(part,parts,a,b)
   if i in ext118.colors:
    ext118.draw(part,parts,i,a,b,g,height)
    continue
   if i in gp.colors and gp.draw(part,parts,i,a,b,height):continue
   study.detail(part,i,a,b,g,height,count)
   continue
  if L<3:continue
  part('Coping',p,height,(L+.1,.42,.53),'eee5ce','Concrete',u)
  if i in elevations.profiles:
   elevations.finish(part,i,a,b,g)
   continue
  if district.lake(name):
   district.apartments(part,parts,a,b,g)
   continue
  if k=='95' and L>3 and p.real< -229 and p.imag>29:
   if not cut and p.imag>34 and L>10:
    part('Brick course',p,3.96,(L,.145,.42),'785047','Brick',u)
   continue
  if not k and (i in facades.towers or i in facades.brick):
   facades.dress(part,i,a,b,count)
   continue
  skin=k and landmarks.elevations(part,parts,k,a,b,g,height,cut)
  if k and not skin:landmarks.facade(part,parts,k,a,b,g,height,cut)
  if i=='a4228005':continue
  if garage:
   parking.structure(part,parts,a,b,g,height,count-1,name)
   continue
  if k=="132" and abs((p-residence.O)/residence.U)<1 and 10<L<12:continue
  for f in range(count):
   if retail and not f:continue
   if skin and f:continue
   if skin and k=="95":continue
   n=max(1,int(L/(4 if k else 6.4)))
   for j in range(n):
    q=a+u*L*(j+.5)/n
    width=L/n*(.58 if k=='132' else .98 if k=='40' else .79)
    if f==0 and cut and any(abs(complex(d.x,d.y)-q)<width/2+1.46 for d in entry):continue
    if f==0 and k=='137':continue
    part('Glazing',q,2.05+3.7*f,(width,.85 if k=='40' else 1.65,.45 if k in ('91','132') else .33),'355b6b','Glass',u)
    if k=='95' and width>.74:honors.glazing(part,parts,q,u,width)
    if not k and width>2:
     part('Window sill',q,1.175+3.7*f,(width+.17,.118,.5),'dfd5bc','Concrete',u,CanCollide=False)
     part('Center bar',q,2.05+3.7*f,(.092,1.67,.38),'8c8377','Metal',u,CanCollide=False)
    if k=='132':
     part('Divider',q,2.05+3.7*f,(.25,1.68,.48),'fff3df','Concrete',u)
    if k=='40':
     for z in (-.45,.45):part('Ribbon rail',q,2.05+3.7*f+z,(width+.08,.062,.39),'ada7a4','Metal',u,CanCollide=False)
     for dx in (-.25,.25):part('Ribbon mullion',q+dx*width*u,2.05+3.7*f,(.059,.87,.39),'a5a5a0','Metal',u,CanCollide=False)
    elif k:part('Sill',q,1.17+3.7*f,(L/n*.81,.13,.46),'e8dcc1','Concrete',u)
 if not k and not garage and i!=gh126.key and i not in s121.custom and i not in s119.custom and i!=transit.station and tags["building"]!="roof":portals.add(part,g,edges,doors,i)
 for d in entry:
  q=complex(d.x,d.y)
  a,b=min(edges(g.simplify(.18)),key=lambda ab:s.LineString([details.pair(z) for z in ab]).distance(d))
  u=(b-a)/abs(b-a)
  if not g.contains(Point(*details.pair(q+u*.45j))):u=-u
  if k=="88":landmarks.entry_arch(part,parts,k,q,u)
  if k=="137" and d in shops:landmarks.shop(part,parts,q,u,shops[d])
  part('Sliding entry',q,1.55,(2.43,2.99,.14),'315461','Glass',u,Transparency=.35)
  parts[-1]['Children']=[dict(ClassName='ProximityPrompt',Name='Open',Properties=dict(ActionText='Open',ObjectText=('BHC • Garden' if q.real>-220 else 'BHC • Main entrance') if k=='95' else shops.get(d,name),MaxActivationDistance=14,RequiresLineOfSight=False))]
  if (k=='132' and abs(q-residence.O)<.5) or (k=='95' and q.real<-220):arrival122.glass(part,parts,parts[-1],q,u)
  if k=='2':hitt.sliding_glass(part,parts,parts[-1],q,u)
  if k=='50':arena_shell.hardware(part,parts,parts[-1],q,u)
  if k=='52':student_union.doors(part,parts,parts[-1],q,u)
  for x in (-1.29,1.29):part('Jamb',q+u*x,1.53,(.11,3.05,.42),'28373c','Metal',u)
  if (k=='95' and q.real<-220) or k in ('1','2','50','52') or k=='132' and (d in shops or abs(tower_shell.loc(q).real)>40):continue
  # Keep the garden entrance canopy out of the Honors window reveal.
  span=2.871 if k=='95' else 4.6
  part('Transom',q-.78j*u,3.32,(span,.2,2.3),'508677','Metal',u)
  if k=='95':
   if q.real>-220:details.kit(part,parts,q,u)[1]('GARDEN',0,-1.96,3.12,2.64)
  elif k!='132' or abs(q-(351.35668+509.65365j))>1:details.kit(part,parts,q,u)[1](shops.get(d,name).upper(),0,-2.4 if d in shops else -1.99,3.08,5.8)
 if not k and i!=gh126.key and i not in s121.custom and i not in s119.custom and i!=s119.house and i not in ext118.colors and i not in gp.colors and not district.lake(name) and i!=study.tank and tags.get('name') and height>=4:
  a,b=max(edges(g.simplify(.24)),key=lambda ab:abs(ab[1]-ab[0]))
  u=(b-a)/abs(b-a);q=(a+b)/2
  if not g.contains(Point(*details.pair(q+u*.44j))):u=-u
  details.kit(part,parts,q,u)[1](name.upper(),0,-.35,3.16,min(abs(b-a),8))
 if k=='132':
  details.tower(part,parts,fill,g)
  residence.courtyard(part,parts)
  arrival122.court(part,parts)
  plaza.furnish(part,parts)
  plaza.sidewalk(part,parts)
  landscape.streets(part,parts)
  landscape.frontage(part,parts)
 if k=='2':hitt.interior(part,parts,fill,g)
 if k=='52':student_union.indoor(part,parts,fill,g)
 if k in ['40','91']:public_spaces.engineering(part,parts,fill,g,k)
 if k=='95':
  honors.garden(part,parts,fill,areas['a1659067816'][1],areas['a2725354844'][1])
  import honors_rooms
  honors_rooms.build(part,parts,fill,g)
  honors.planting(part,parts)
 if k=='50':arena.public(part,parts,fill)
 if k in ['88','1']:details.commons(part,parts,fill,g,k,name)
 inventory.append([i,name,k,height,len(parts),'reference-based sample interior' if k in ('132','2','52','95') else 'estimated common area' if entry else 'photo-informed exterior' if i in elevations.profiles or district.lake(name) or i in facades.towers or i in facades.brick else study.classify(i,tags)])
 write('Buildings/'+i,'Model')
base=None
if selected:
 updated={row[0]:row for row in inventory}
 assert updated.keys()==selected
 header=['area','name','UCF','estimated_m','parts','status']
 save('generated.csv',' '.join(header),[updated.get(ident,[row[key] for key in header]) for ident,row in existing.items()])
 print('Regenerated',', '.join(sorted(selected)))
 raise SystemExit(0)
planner.save()
save('generated.csv','area name UCF estimated_m parts status',inventory)
print(len(inventory))
# Mapped woodland samples and individual trees. Keep routes clear.
exclude=s.union_all([g.buffer(1) for tags,g in areas.values() if tags.get('natural')=='water' or tags.get('amenity') in ('fountain','parking') or tags.get('leisure')=='pitch']+[g for i,(t,g) in B.items() if C.covers(g.centroid)]+[local(s.from_wkt(w[2])).buffer(3) for w in data if w[0].startswith('w') and 'highway' in w[1] and local(s.from_wkt(w[2])).intersects(C)])
s.prepare(exclude)
def tree(q):
 localQ=(complex(q.x,q.y)-residence.O)/residence.U
 if -40<localQ.imag<0 and abs(localQ.real)<25:return
 if exclude.intersects(q) or areas["a37023055"][1].convex_hull.contains(q) or any(areas[i][1].contains(q) for i in ["a480308570","a542574612"]):return
 p=complex(q.x,q.y)
 h=random.uniform(4,8)
 if reflecting.crown_exclusion(p) or memory_mall.managed(p) or knights_plaza.managed(p) or tower_court.managed(p) or union_gardens.managed(p):return
 part('Trunk',p,h/2,(.46,h,.46),'796146','Wood')
 if areas['a677132960'][1].covers(q):
  details.palm(part,p,6.34+h*.32)
  part('Tree grate',p,.092,(1.94,.02,1.94),'4f4b42','Metal',CanCollide=False)
  return
 if abs(p-residence.O)<110 or abs(p)<360:
  for j in range(5):
   t=complex(math.cos(2.4*j+h),math.sin(2.4*j+h))
   part('Bough',p+t*h*.106,h*.76,(h*.28,.19,.21),'765643','Wood',t,CanCollide=False)
   part('Oak',p+t*h*.26,h*(.82+.049*j),(h*.72,h*.34,h*.62),['456936','526f3b','365937','557444','56793b'][j],'Grass',t,Shape='Ball',CanCollide=False)
 elif h>0:part('Canopy',p,h,(h*1.08,h*.68,h),'426a38','Grass',Shape='Ball',CanCollide=False)
 part('Crown',p+1.3+.7j,h+.67,(h*.79,h*.46,h*.74),'628340','Grass',Shape='Ball',CanCollide=False)
for t,g in areas.values():
 if t.get('natural')=='wood' or t.get('landuse')=='forest':
  g=g.intersection(C)
  if g.is_empty:continue
  x,z,X,Z=g.bounds
  for _ in range(int((X-x)*(Z-z)/420)):
   q=Point(random.uniform(x,X),random.uniform(z,Z))
   if g.contains(q):tree(q)
for i,t,w,*_ in data:
 if not i.startswith('n'):continue
 q=local(s.from_wkt(w))
 if not C.covers(q):continue
 if t.get('natural')=='tree':tree(q)
 if t.get('amenity')=='bicycle_parking':
  for j in range(4):
   p=complex(q.x+j*.62,q.y)
   for end in (-.42,.42):part('Rack',p+end*1j,.48,(.05,.96,.05),'606365','Metal')
   part('Rail',p,.95,(.05,.05,.9),'606365','Metal')
# Add overlapping off-path crowns within woodland. Preserve seeded layout of all collision geometry.
rng=random.Random(2307)
for t,g in areas.values():
 if t.get('natural')!='wood' and t.get('landuse')!='forest':continue
 g=g.intersection(C)
 if g.is_empty:continue
 for sub in s.get_parts(g):
  x,z,X,Z=sub.bounds
  for _ in range(int((X-x)*(Z-z)/138)):
   q=Point(rng.uniform(x,X),rng.uniform(z,Z))
   if not sub.contains(q) or exclude.intersects(q):continue
   center=complex(q.x,q.y);r=rng.uniform(8,13.4)
   part('Woodland',center,r*.88,(r,r*.76,r),rng.choice(['304c33','476237','445736','375440','536738']),'Grass',Shape='Ball',CanCollide=False)
   part('Woodland trunk',center,r*.32,(.47,r*.64,.48),'645749','Wood',CanCollide=False)
landscape.planting(part,parts,areas,C,exclude)
write('Landscape')
florida.emit(part,parts)
write('Botanical')
community127.grow(part,parts,areas)
write('CommunityGarden')
for meta,g in areas.values():
 if meta.get('landuse')=='grass' and g.area>65 and C.covers(g.centroid):
  for _ in range(min(6,int(g.area/175)+1)):
   x,y,X,Y=g.bounds
   q=Point(random.uniform(x,X),random.uniform(y,Y))
   if g.covers(q) and not g.intersects(areas['a8237463'][1]):tree(q)
landmarks.grounds(part,parts,areas,edges,fill,exclude)
landmarks.fixtures(part,parts,paths,local,exclude,areas)
write('Promenade')
