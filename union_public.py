"""Student Union public corridors, service counters and study spaces.
Program adjacency follows the visitor map. Staff-only spaces are frontages.
"""
from union_space import *
from union_dining import chair, cafe_table, table, counter, register, display, graphite, mustard, seat_colors
from union_rooms import screen, plank_finish

def frontage(s,x,y,u,L,title,line='',accent='6b523e',glass=True):
 # A public counter or a closed office front facing local -y.
 t=s.child(x,y,u)
 tall=3.454 if s.h>2 else 4.192
 t.box('Tenant wall',0,.129,0,L,.242,tall,'eadbc5','SmoothPlastic',solid=True)
 if glass:
  t.box('Interior glazing',0,-.012,.198,L-.276,.099,2.301,'45565b','Glass',Reflectance=.078)
  N=max(2,round(L/1.407))
  for i in range(N+1):
   t.box('Anodized mullion',(L-.26)*(i/N-.5),-.088,.156,.067,.087,2.393,'75675d','Metal')
  for z in (.152,1.018,2.438):t.box('Head and sill',0,-.079,z,L-.219,.106,.064,'8d7d6e','Metal')
 t.box('Header',0,-.106,2.555,L,.284,.767,accent,'SmoothPlastic')
 t.label('Destination',title,0,-.263,2.746,L*.868,.374,'fff0d4',face='Back')
 if line:
  sign(t,line,0,-.143,1.383,L*.611,.273,False,'372e26')
 if not glass:
  for a in (-.494,.494):leaf(t,a,-.044,.016,.947,2.27,'b27e52',True)
 for j in range(max(1,int(L/1.8))):
  k=max(1,int(L/1.8))
  disk(t,L*((j+.5)/k-.5),-.201,2.558,.064)
def retail_front(s,x,y,L,title,shop=False):
 # UCF's 2024 existing-condition photograph shows full-height shop
 # glazing, dark LaunchPad framing, a pale Knight Stop header and shelves.
 # Use the visitor-map frontage registration; the deeper tenant plan is unknown.
 t=s.child(x,y,-1j)
 frame='a1a3a0' if shop else '282b2c'
 gold='c6a342'
 opening=1.8 if shop else 1.62
 door_x=L*.24 if shop else 0
 left,right=door_x-opening/2,door_x+opening/2
 t.box('Retail gold fascia',0,.055,2.58,L,.219,.72,'e0c593' if shop else gold)
 t.label('Retail name',title,0,-.065,2.78,L*.87,.32,'302c28',face='Back')
 for a,b in [(-L/2,left),(right,L/2)]:
  if b-a<.09:continue
  N=max(1,round((b-a)/1.04))
  for j in range(N):
   p,q=a+(b-a)*j/N,a+(b-a)*(j+1)/N
   t.box('Retail storefront glass',(p+q)/2,0,.08,q-p-.044,.043,2.43,'ccd8d9','Glass',Transparency=.82,solid=True)
   t.box('Retail shop mullion',p,0,.025,.051,.089,2.54,frame,'Metal',solid=True)
  t.box('Retail shop mullion',b,0,.025,.051,.089,2.54,frame,'Metal',solid=True)
  for z in (.057,1.03,2.51):
   t.box('Retail frame rail',(a+b)/2,0,z,b-a,.085,.047,frame,'Metal')
 for side in (-1,1):
  v=t.child(door_x+side*(opening/2-.065),.42,1j)
  v.box('Parked glazed shop leaf',0,0,.081,.78,.045,2.36,'cbd4d5','Glass',Transparency=.8,solid=True)
  for k in (-1,1):v.box('Shop leaf stile',k*.408,0,.03,.05,.078,2.45,frame,'Metal')
  for h in (.04,1.02,2.43):v.box('Shop leaf rail',0,0,h,.85,.086,.05,frame,'Metal')
  v.rod('Door pull',(side*.21,-.061,.94),(side*.21,-.061,1.25),.026,frame)
 t.box('Retail head rail',0,0,2.55,L,.10,.056,frame,'Metal')
 for side in (-1,1):t.box('Shop return',side*(L/2-.07),1.44,.014,.14,2.88,3.28,'e3d5ba',solid=True)
 t.box('Shop rear partition',0,2.85,.014,L,.129,3.28,'e2d5bd',solid=True)
 t.box('Retail ceiling',0,1.41,3.21,L,2.9,.12,'eeeae2','SmoothPlastic')
 if shop:
  # Only the shallow public-facing portion seen in the photo is modeled.
  for j in range(3):
   v=t.child(-L/2+.65+j*1.12,2.46)
   v.box('Store shelving back',0,.14,.025,1.01,.083,1.97,'696563','Metal',solid=True)
   for h in (.13,.58,1.03,1.48,1.93):
    v.box('Store shelf',0,-.055,h,1.02,.48,.048,'9b9890','Metal',solid=True)
    if h<1.9:
     for k in range(5):
      v.box('Packaged merchandise',-.39+k*.19,-.065,h+.048,.145,.20,.26,('c8b56b','904b45','e4d7bc','6e807b','a8936d')[(j+k)%5],'SmoothPlastic')
  t.box('Retail sales counter',2.56,2.09,.022,1.16,.65,.99,'725343','Wood',solid=True)
  t.box('Retail checkout top',2.56,2.09,1.012,1.22,.72,.077,'b8a28a','SmoothPlastic',solid=True)
  register(t,2.56,2.09,1.09)
 else:
  t.box('LaunchPad entry panel',-L*.31,-.047,.08,.36,.038,2.42,'252729','SmoothPlastic')
  t.label('LaunchPad glass lettering','START\nSOMETHING',L*.31,-.031,.45,L*.29,.44,'ffffff',face='Back')
  t.box('LaunchPad reception counter',0,2.42,.022,1.43,.52,.99,'453e36','Wood',solid=True)
 for p in (-L*.28,L*.28):disk(t,p,1.46,3.21,.115,True)

def retail_arcade_finish(t):
 # Existing-condition photograph: glossy pale tiles, suspended white ceiling
 # grid and rectangular flush light panels at the two storefronts.
 x0,x1=-23.82,-17.62
 y0,y1=-29.88,-18.96
 t.box('Retail arcade floor finish',(x0+x1)/2,(y0+y1)/2,.002,x1-x0,y1-y0,.018,'e2ded4','Marble')
 for j in range(1,11):
  x=x0+(x1-x0)*j/11
  t.box('Retail floor joint',x,(y0+y1)/2,.019,.015,y1-y0,.015,'bcb9b1','SmoothPlastic')
 for j in range(1,19):
  y=y0+(y1-y0)*j/19
  t.box('Retail floor joint',(x0+x1)/2,y,.019,x1-x0,.015,.015,'bcb9b1','SmoothPlastic')
 t.box('Retail arcade ceiling',(x0+x1)/2,(y0+y1)/2,3.34,x1-x0,y1-y0,.12,'f0eee8','SmoothPlastic')
 for j in range(1,11):
  x=x0+(x1-x0)*j/11
  t.box('Retail ceiling grid',x,(y0+y1)/2,3.323,.025,y1-y0,.019,'bebdb7','Metal')
 for j in range(1,19):
  y=y0+(y1-y0)*j/19
  t.box('Retail ceiling grid',(x0+x1)/2,y,3.323,x1-x0,.025,.019,'bebdb7','Metal')
 for x in (-22.17,-19.35):
  for y in (-28.17,-24.72,-21.28):
   lamp(t.box('Retail ceiling light',x,y,3.306,.544,.574,.026,'fff9ed','Neon'),.62,16,'fff6e3')

def reflection_room(root):
 # UCF's public Reflection Room brochure shows a recessed gold entrance,
 # gray privacy screens, striped gray carpet, a dark armchair and cushions.
 # The visitor map registers the room; its exact depth and fixture positions
 # are not measured, so fit the documented furnishings within that bay.
 t=root.child(-43.48,-28.584)
 first=len(t.parts)
 width,depth,height=7.66,9.35,3.18
 door_y=.73
 for side in (-1,1):
  outer=side*width/2
  t.box('Reflection side wall',outer-.072*side,depth/2,.012,.144,depth,4.18,'bfc1c4','SmoothPlastic',solid=True)
  # Short sloped walls form the recessed doorway seen in the brochure.
  a=side*2.14+0j
  b=side*1.06+door_y*1j
  end=side*width/2+0j
  for start,finish in [(end,a),(a,b)]:
   wall(t,'Reflection entrance wall',start,finish,0,4.17,'dfd1b3','SmoothPlastic',.16,True)
   d=finish-start
   outward=d/abs(d)*(-1j if side<0 else 1j)
   face=(start+finish)/2+outward*.091
   v=t.child(*xy(face),d/abs(d))
   v.box('Reflection ochre wall',0,0,.138,abs(d),.029,1.36,'c8a365','SmoothPlastic')
   v.box('Reflection dark dado',0,0,1.487,abs(d),.035,.052,'28292b','Metal')
   v.box('Reflection kick trim',0,0,.014,abs(d),.041,.136,'353338','Granite')
  t.box('Reflection side skirting',outer-.17*side,depth/2,.01,.058,depth,.129,'39383a','SmoothPlastic')
 t.box('Reflection doorway header',0,door_y,2.425,2.13,.174,1.745,'e2d2af','SmoothPlastic',solid=True)
 open_pair(t,0,door_y,0,2.35,'252529',2.03,False)
 sign(t,'REFLECTION ROOM',0,door_y-.119,2.54,1.963,.454,False,'c5a366','242326')
 # Mount the display parallel to the left angled wall; the viewer sees the
 # complete poster instead of a screen crossing the wall at an angle.
 left_axis=complex(1.08,.73)/abs(complex(1.08,.73))
 left_face=complex(-1.60,.365)-left_axis*1j*.114
 v=t.child(*xy(left_face),left_axis)
 v.box('Reflection information display',0,-.081,1.35,.677,.111,1.107,'27282b','Metal')
 v.box('Reflection information screen',0,-.144,1.412,.55,.025,.973,'9cc8d0','SmoothPlastic')
 v.label('Reflection display words','REFLECTION\nA SPACE FOR EVERYONE',0,-.167,1.759,.502,.399,'24363d',face='Back')
 right_axis=complex(1.08,-.73)/abs(complex(1.08,-.73))
 right_face=complex(1.60,.365)-right_axis*1j*.114
 v=t.child(*xy(right_face),right_axis)
 v.label('Reflection welcome','A SPACE FOR\nEVERYONE',0,-.023,1.95,.96,.445,'252528',face='Back')
 v.label('Reflection quiet use','MEDITATION\nPRAYER · REFLECTION',0,-.023,.77,.91,.39,'252528',face='Back')
 # Interior color, quiet-use seating and photographed mobile partitions.
 t.box('Reflection ceiling',0,depth/2,height,width,depth,.13,'f1efeb','SmoothPlastic')
 for j in range(1,13):t.box('Reflection ceiling grid',width*(j/13-.5),depth/2,height-.022,.018,depth,.018,'bdbfc1','Metal')
 for j in range(1,16):t.box('Reflection ceiling grid',0,depth*j/16,height-.022,width,.018,.018,'bdbfc1','Metal')
 for x in (-1.92,1.92):
  for y in (2.2,5.6,8.2):
   panel=t.box('Reflection ceiling light',x,y,height-.036,.605,.601,.031,'fff9ee','Neon')
   lamp(panel,.46,14,'fff9ee')
 for y in (3.0,7.1):wash(t,0,y,height-.047,width*.83,3.8,.72,23,'f7f7fb')
 t.box('Reflection rear lining',0,depth-.091,0,width,.12,height,'bfc1c4','SmoothPlastic')
 t.box('Reflection rear skirting',0,depth-.166,.012,width,.047,.135,'39383a','SmoothPlastic')
 t.box('Reflection carpet',0,5.27,.006,width-.31,7.68,.021,'979499','Fabric')
 for j in range(28):
  y=1.44+j*.274
  t.box('Reflection carpet stripe',0,y,.025,width-.34,.035,.016,('bab9bb','a7a5a8','a09da1')[j%3],'Fabric')
 for j in range(3):
  v=t.child(-2.39,3.84+j*1.52,1j)
  v.box('Reflection privacy frame',0,0,.207,1.39,.082,1.68,'383a3c','Metal',solid=True)
  for d in (-1,1):v.box('Reflection fabric screen',0,d*.046,.267,1.275,.024,1.56,'d1cfd1','Fabric')
  for x in (-.53,.53):
   v.box('Reflection screen foot',x,0,.074,.08,.54,.075,'48494a','Metal')
   for y in (-.235,.235):v.ball('Reflection caster',x,y,.023,.078,.071,.081,'282a2a')
 # The dark armchair, cushions and small kneeling benches are visible in
 # the brochure photograph. Keep the main path from the doorway open.
 arm=t.child(2.74,7.895,-1j)
 arm.box('Reflection armchair',0,0,.425,.73,.71,.13,'323235','Fabric',cls='Seat',solid=True,CanTouch=False)
 arm.box('Reflection upholstered base',0,0,.079,.75,.71,.35,'37373b','Fabric')
 arm.box('Reflection chair back',0,.37,.42,.82,.164,.64,'303135','Fabric')
 arm.rod('Reflection rounded chair back',(-.36,.37,1.025),(.36,.37,1.025),.13,'303135','Fabric')
 for side in (-1,1):
  arm.box('Reflection chair arm',side*.4,0,.43,.13,.71,.25,'34343a','Fabric')
  arm.rod('Reflection rounded chair arm',(side*.4,-.29,.67),(side*.4,.29,.67),.12,'34343a','Fabric')
 for x,y in [(1.47,8.25),(.54,8.23),(-.36,8.24)]:
  t.box('Reflection floor cushion',x,y,.037,.861,.56,.101,'d7474b','Fabric')
 for x,y in [(2.75,5.92),(2.75,6.65)]:
  t.box('Reflection kneeling bench',x,y,.195,.54,.72,.059,'865742','Wood')
  for side in (-1,1):t.box('Reflection bench foot',x,y+side*.252,.019,.47,.076,.177,'684c3b','Wood')
 # Wash station and shoe storage are explicitly listed by UCF. Their
 # positions in the entrance zone are inferred; no private fixture plan.
 for j in range(4):
  x=-3.13+j*.32
  for h in (.12,.48,.84):t.box('Reflection shoe shelf',x,1.18,h,.298,.42,.045,'87786b','Wood')
  t.box('Reflection shelf divider',x-.15,1.18,.11,.033,.42,.81,'87786b','Wood')
 t.box('Reflection wash vanity',2.6,1.56,.12,1.36,.65,.685,'92897d','Wood',solid=True)
 t.box('Reflection vanity top',2.6,1.56,.8,1.43,.72,.062,'e0ded5','SmoothPlastic')
 for x in (2.26,2.94):
  t.box('Reflection wash bowl bottom',x,1.47,.859,.42,.43,.026,'d6d6d0','SmoothPlastic')
  for side in (-1,1):
   t.box('Reflection wash bowl rim',x+side*.203,1.47,.884,.047,.443,.059,'f4f2e9','SmoothPlastic')
   t.box('Reflection wash bowl rim',x,1.47+side*.2,.884,.407,.047,.059,'f4f2e9','SmoothPlastic')
  t.cylinder('Reflection basin drain',x,1.47,.888,.075,.017,'a4a39b','Metal')
  t.rod('Reflection faucet',(x,1.78,.862),(x,1.78,1.03),.037,steel)
  t.rod('Reflection faucet spout',(x,1.78,1.03),(x,1.56,1.03),.033,steel)
 for x in (-1.6,0,1.6):
  t.box('Reflection framed artwork',x,depth-.179,1.77,.347,.052,.534,'3c3b3c','Wood')
  t.box('Reflection artwork mat',x,depth-.211,1.821,.277,.017,.432,'e3ded4','SmoothPlastic')
 for part in t.parts[first:]:
  if not part['Name'].startswith('Reflection '):part['Name']='Reflection '+part['Name']

def desk(s):
 # The map puts the information desk on the east edge of the open floor.
 t=s.child(7.93,-3.479,-1j)
 for j in range(5):
  a=(j-2)*.303
  d=polar(a)
  t1=t.child(*xy(1j*(4.297-5.123*d)),d)
  t1.box('Information base',0,0,.018,1.578,.828,.112,ink)
  t1.box('Information desk',0,0,.122,1.615,.881,.892,'926143','Wood',solid=True)
  t1.box('Stone counter',0,0,1.008,1.695,1.041,.091,'d9c5a2','Marble',solid=True)
  if j%2:register(t1,0,.053,1.107)
  for z in (.221,.879):t1.box('Brass inlay',0,-.451,z,1.707,.037,.037,'ccae79','Metal')
 t.label('Counter name','INFO',0,-1.299,.389,1.338,.365,'fff4e0',face='Back')
 t.box('Information wall',0,2.851,0,8.085,.188,4.192,'b58562','Wood',solid=True)
 for j in (-1,1):
  for k in (0,1):
   p=t.child(1.139*j,2.719,z=1.418+k*1.249)
   p.box('Display frame',0,0,0,2.257,.116,1.239,'1e2225')
   p.box('Display',0,-.069,.052,2.16,.041,1.124,'333d43' if k==0 else '493835')
   p.label('Screen heading',('EVENTS' if j<0 else 'FOOD COURT') if k else ('STUDY' if j<0 else 'KNIGHTS MALL'),0,-.098,.661,1.945,.295,'ffcd62',face='Back')
   p.label('Screen detail',('BALLROOMS' if j<0 else 'DINING') if k else ('FLOOR 3' if j<0 else 'FLOOR 1'),0,-.097,.324,1.628,.199,'f8f5ea',face='Back')
def ground(root):
 t=root.child(0,0,z=floors[0])
 desk(t)
 # Pegasus Hall runs north to south. The two cross aisles lead to the
 # ballroom, the retail arcade and the two west-side exits.
 for a,b,c in [(-56.97+13.62j,-56.97+17.61j,'d9c6a6'),(-56.99-19.85j,-56.99-24.96j,'d9c6a6'),(-46.74+17.69j,-46.74+5.51j,stone),(-46.74+5.51j,-37.738+5.51j,stone),(-41.992-44.68j,-41.992-34.723j,'cbb18f'),(-19.528-44.66j,-19.528-34.723j,'cbb18f'),(-47.4-28.67j,-47.4-18.979j,'e4d8c5'),(-47.4-18.979j,-32.117-18.979j,stone),(-32.117-18.979j,-26.56-14.443j,stone)]:
  wall(t,'Hall return',a,b,.004,4.191,c)
 for j in range(4):
  x=-52.888
  t.box('Terrazzo compass',x,-15.2+j*9.221,.005,2.267,2.267,.024,'6e5a4c','Granite',axis=polar(pi/4))
  t.box('Inset tile',x,-15.2+j*9.221,.025,1.873,1.873,.019,'d8c5ad','Marble',axis=polar(pi/4))
 for x in (-55.273,-49.374):t.box('Arcade inlay',x,-4.16,.007,.139,42.91,.023,'58493e','Granite')
 for j in range(4):
  y=-19.085+j*9.966
  t.cylinder('Pegasus Hall column',-47.711,y,0,.681,4.198,paper,'SmoothPlastic',solid=True)
  t.cylinder('Pegasus Hall plinth',-47.711,y,0,.758,.543,'483c35','Granite')
 # Directional blades at aisle junctions.
 for x,y,text in [(-51.26,2.83,'PEGASUS BALLROOM'),(-42.06,-31.546,'KNIGHTS MALL'),(-23.376,1.476,'ATRIUM    /    FOOD COURT')]:
  for d in (-1,1):t.cylinder('Suspension',x+2.171*d,y,3.485,.028,.746,steel)
  sign(t,text,x,y,3.116,4.74,.46)
  t.label('Return direction',text,x,y+.041,3.187,4.376,.301,'ffeed6')
 frontage(t,-42.238,5.306,1,8.43,'RESTROOMS','',trim,False)
 reflection_room(t)
 frontage(t,-35.731,-28.584,1,7.55,'FAMILY ROOM','',trim,False)
 frontage(t,-44.633,-34.653,-1,5.082,'COMMUNITY OUTREACH','153','555256',False)
 frontage(t,-39.551,-34.653,-1,5.082,'VOLUNTEER UCF','154','555256',False)
 retail_front(t,-17.546,-20.756,3.478,'BLACKSTONE LAUNCHPAD')
 retail_front(t,-17.546,-26.438,6.958,'KNIGHT STOP',True)
 retail_arcade_finish(t)
 frontage(t,-34.933,-34.653,-1,4.089,'BIKE N’ GOLD','102 H','7a592f')
 frontage(t,-23.277,-34.653,-1,7.49,'COLLEGE OPTICAL','102 G','4c6768')
 frontage(t,-16.573,-32.846,-1,4.911,'TICKET CENTER','',trim,False)
 frontage(t,-24.336,-5.438,1,5.206,'RESTROOMS','',trim,False)
 frontage(t,13.787,4.032,1,8.276,'RESTROOMS','',trim,False)
 for x,y,d,L,title,color,labels in [
  (-25.44,-23.104,1j,7.46,'PURPLE OCEAN','4c3659',('BOWLS','FRUIT','DRINKS')),
  (8.777,-15.566,-1j,6.274,'LOCAL BITES','a15231',('LOCAL','SPECIALS','SIDES')),
  (13.243,-26.646,1,6.171,'SMOOTHIE KING','9a3430',('FRUIT','BLENDS','EXTRAS'))
 ]:counter(t,x,y,d,L,title,color,labels)
 # Local Bites and Knight Cade share the east wing. The eight mapped exterior
 # entries stay in open aisles, including the two at the south patio.
 frontage(t,16.39,-12.458,1,7.62,'KNIGHT CADE','RECREATION','42394b')
 for j in range(4):
  p=t.child(13.374+j*1.695,-13.275)
  p.box('Arcade cabinet',0,0,.021,.894,.787,1.924,'373444','SmoothPlastic',solid=True)
  p.box('Game screen',0,-.407,1.003,.782,.038,.589,('265459','703959','533874','475642')[j],'Neon')
  p.box('Control panel',0,-.478,.903,.89,.373,.086,steel,'Metal')
  for i in range(3):p.cylinder('Button',i*.148,-.592,.981,.079,.038,('b74430','459160','e8b337')[i])
  p.label('Play',('HOOPS','RALLY','FLIGHT','RACE')[j],0,-.413,1.662,.772,.146,'ffcf5b',face='Back')
 for x,y in [(-39.682,1.709),(-35.732,1.773),(-31.89,1.668),(-39.579,-13.524),(-35.748,-13.42),(-31.764,-13.42),(4.742,-10.337),(4.798,-16.315),(2.36,-22.697)]:
  cafe_table(t,x,y,polar(.314*x))
 for x,y in [(-45.967,4.312),(-47.975,-22.987),(1.414,-17.891),(-19.313,-31.493),(-30.389,-17.937)]:
  planter(t,x,y,.024,.418,1.794)
def study(root):
 for f in (1,2):
  t=root.child(0,0,z=floors[f])
  # Four groups along the edge allow a view of the whole rotunda.
  if f==2:
   for j in range(8):
    a=polar((j*33-81)*pi/180)
    v=atrium+12.578*a
    if v.imag< -16 or v.real< -17 or v.imag>6.34:continue
    cafe_table(t,*xy(v),a)
  title='ACTIVITY & SERVICE FEE   •   215' if f==1 else 'STUDENT UNION   •   313'
  frontage(t,11.369,-3.249,-1j,9.393,title,'',trim,False)
  frontage(t,10.658,6.712,-1j,7.51,'RESTROOMS','',trim,False)
  frontage(t,-24.566,-5.59,1,6.359,'RESTROOMS','',trim,False)
  frontage(t,-28.281,-21.052,-1,10.676,'STUDENT INVOLVEMENT   •   208' if f==1 else 'STUDENT LEGAL SERVICES','',trim)
  frontage(t,6.446,-16.241,-1,11.319,'CULTURAL CENTER    214' if f==1 else 'ADMINISTRATION    312','',trim)
  for x in (-44.096,-38.562,-32.815,-26.763):
   for y in (-1.922,-9.453):
    if x>-28 and y< -6:continue
    if x< -41 or (f==1 and y== -1.922):continue
    table(t,x,y,1,int(x%3))
  for j in range(3):
   for k in range(3):
    x=-43.46+j*4.333
    y=-38.43+k*4.765
    table(t,x,y,1,j+k)
  for v in (-41.67,-34.297,-26.934):
   for y in (-29.771,-40.282):
    if v< -33:continue
    cafe_table(t,v,y)
  sign(t,'GINSBURG LOUNGE' if f==1 else 'OPEN STUDY',-38.711,-26.157,2.784,5.079,.421,True)
  if f==2:
   frontage(t,-19.033,-27.47,1j,9.006,'ESPORTS LAB','',trim)
   for j in range(3):
    b=t.child(-23.854,-30.479+j*3.333)
    table(b,0,0,1,j)
    b.box('Console',0,.097,.787,1.027,.129,.481,ink,solid=True)
    b.box('Display',0,.028,.836,.948,.031,.389,'375067','Glass')
  for x,y in [(-20.63,-18.47),(-8.073,10.334),(7.524,-9.105),(-40.637,-22.573),(-31.817,-42.648)]:
   if x>-9 and y<-9 and x<0:continue
   planter(t,x,y,.027,.319,1.527)
def conference_chair(s,x,y,axis,name):
 # The completion photo shows dark upholstered rolling mesh-back chairs.
 t=s.child(x,y,axis)
 t.box(name,0,0,.439,.474,.445,.083,'36383b','Fabric',cls='Seat',solid=True,CanTouch=False)
 t.box('Chair back frame',0,-.222,.52,.462,.071,.445,'b8b9b7','Metal')
 for j in range(9):
  t.box('Chair mesh',0,-.266,.552+j*.042,.381,.023,.026,'55585a','Fabric')
 for side in (-1,1):
  t.rod('Chair arm support',(side*.229,-.12,.45),(side*.252,-.09,.687),.039,ink)
  t.box('Chair arm',side*.252,.01,.681,.054,.305,.044,'333537','SmoothPlastic')
 t.cylinder('Gas lift',0,0,.077,.071,.362,'727476')
 for j in range(5):
  p=polar(2*pi*j/5)*.259
  t.rod('Caster spoke',(0,0,.114),(*xy(p),.082),.038,ink)
  t.ball('Caster',*xy(p),.043,.073,.045,.075,'343537','SmoothPlastic')

def chamber_desk(t,span,name,chair_name,microphone,desktop=True,support=True):
 if desktop:
  t.box(name,0,0,.746,span,.601,.065,'68513e','Wood',solid=True)
  t.box('Desk front panel',0,.219,.056,span,.067,.704,'494740',solid=True)
 if support:
  t.box('Desk end support',-span*.43,.016,.029,.061,.527,.72,'494740','Wood',solid=True)
 else:
  t.rod('Desk metal support',(-span*.42,.19,.026),(-span*.42,.19,.746),.038,'57585a','Metal')
 if microphone:
  t.rod('Conference microphone',(.15,.206,.801),(.15,-.031,1.102),.023,ink)
  t.cylinder('Microphone base',.15,.206,.811,.114,.027,'333438')
 t.cylinder('Cable grommet',-.15,.14,.811,.056,.018,'6c6b62')
 conference_chair(t,0,-.71,1,chair_name)

def chamber(root,fill):
 # Room 340: 50 x 55 x 15 ft in the room schedule. Its 107-place
 # inventory is 5 head, 18 fixed conference, 58 classroom and 26 theater.
 # The photograph shows curved desk banks and gray wood-look floor tiles.
 c=-26.054+17.671j
 u=polar(.798)
 t=root.child(*xy(c),u,floors[2])
 L=50*ft;D=55*ft;H=15*ft
 outline=S.box(-L/2,-D/2,L/2,D/2).intersection(S.Point(0,.59).buffer(9.494,quad_segs=16))
 floor(t,fill,outline,.027,.028,'a8a19a','WoodPlanks','Charge On floor')
 plank_finish(t,fill,outline,.029,.19,('a79d91','b2a89c','938b80','b8b0a4','9d958b'),340)
 floor(t,fill,outline,H+.161,.134,'f0efed','SmoothPlastic','Chamber ceiling')
 for side in (-1,1):
  color='e8e7e3'
  t.box('Chamber partition',side*(L/2-.31),-.389,.02,.166,10.384,H,color,'SmoothPlastic',solid=True)
  t.box('Chamber front',side*4.89,-7.466,0,4.89,.113,H,'d8b44c',solid=True)
  t.box('Chamber entry dark skirting',side*4.89,-7.536,0,4.89,.045,.149,'4b4743')
 # The official existing-condition photograph shows crossed luminous lines
 # against the gold entrance wall and dark dimensional lettering.
 for j in range(4):
  for direction in (-1,1):
   a=(-7.04+j*.64,-7.548,.38 if direction>0 else 2.52)
   b=(-5.66+j*.64,-7.548,2.52 if direction>0 else .38)
   t.rod('Chamber lobby luminous diagonal',a,b,.042,'fff1ac','Neon',False)
 t.label('Chamber lobby letters','CHARGE ON\nCHAMBER',4.92,-7.549,1.48,3.39,.63,'38332c',face='Back')
 sign(t,'340    CHARGE ON CHAMBER',0,-7.561,2.893,4.12,.375)
 # CPPI's chamber photo shows large glazed bays beside gold-painted
 # piers. The prior solid presentation wall hid the actual exterior.
 # The transferred façade has intact existing glazing at local y~10.7;
 # use transparent inner sidelights aligned in x with the three existing
 # north façade bays. Their setback is an unresolved schematic registration,
 # so preserve the exterior and nominal room footprint rather than inventing an outdoor view.
 back=7.86
 bays=[(-3.44,2.59),(.70,2.76),(4.95,2.76)]
 edge=-6.37
 def pier(a,b):
  if b-a>.02:t.box('Mustard window pier',(a+b)/2,back,0,b-a,.18,H,'d8ad43','SmoothPlastic',solid=True)
 for x,w in bays:
  left,right=x-w/2,x+w/2
  pier(edge,left)
  t.box('Window sill wall',x,back,0,w,.171,.435,'d0a64f','SmoothPlastic',solid=True)
  t.box('Window head wall',x,back,3.415,w,.171,H-3.415,'d8ad43','SmoothPlastic',solid=True)
  t.box('Chamber view glazing',x,back,.435,w,.052,2.98,'d4e5e8','Glass',Transparency=.76,solid=True,Reflectance=.055)
  for side in (-1,0,1):t.box('Window mullion',x+side*w*.5,back-.025,.435,.057,.104,2.98,'cacbc8','Metal')
  for h in (.435,1.925,3.415):t.box('Window transom',x,back-.026,h,w,.104,.066,'cacbc8','Metal')
  edge=right
 pier(edge,6.67)
 # Side returns close the room towards the actual windows without covering them.
 for side in (-1,1):
  wall(t,'Chamber back return',complex(side*6.6,back),complex(side*7.31,5.0),0,H,'e8e7e3','SmoothPlastic',.164,True)
 for k in range(5):
  v=t.child(1.225*(k-2),5.28,-1)
  chamber_desk(v,1.225,'Head table','Committee seat',True)
 # The official Chamber gallery shows a straight central conference table
 # with nine places facing nine, surrounded by separate outer desk banks.
 t.box('Central conference tabletop',0,0,.746,1.39,6.52,.065,'514138','Wood',solid=True)
 t.box('Central conference pedestal',0,0,.04,.29,6.26,.705,'403b35','Wood',solid=True)
 for side in (-1,1):
  for j in range(9):
   y=(j-4)*.724
   conference_chair(t,side*1.10,y,side*1j,'Conference seat')
   t.rod('Conference microphone',(side*.35,y,.817),(side*.65,y,1.102),.023,ink)
   t.box('Microphone base',side*.35,y,.811,.17,.13,.043,'333438')
   t.box('Voting control',side*.46,y+.18,.811,.112,.089,.027,'343941')
 # The published room inventory identifies installed microphones at all
 # five head, eighteen conference and fifty-eight classroom places.
 for radius,count,angle,name,seat,mic in [
  (4.49,14,1.02,'Classroom desk','Classroom seat',True),
  (6.18,15,.88,'Classroom desk','Classroom seat',True)
 ]:
  pitch=2*angle/(count-1)
  span=2*radius*sin(pitch*.5)-.012
  for side in (-1,1):
   for j in range(count):
    radial=side*polar(-angle+j*pitch)
    v=t.child(*xy(radial*radius),radial*1j)
    chamber_desk(v,span,name,seat,mic,desktop=False,support=j%3==0 or j==count-1)
   # Continuous curved timber tabletop as in the photograph; narrow black
   # facing and individual dark support panels replace the segmented slabs.
   phase=0 if side==1 else pi
   def sector(r0,r1):
    steps=48
    angles=[phase-angle-pitch*.48+(2*angle+pitch*.96)*j/steps for j in range(steps+1)]
    return S.Polygon([xy(polar(a)*r1) for a in angles]+[xy(polar(a)*r0) for a in reversed(angles)])
   floor(t,fill,sector(radius-.30,radius+.30),.811,.065,'68513e','Wood',name+' continuous top',True,.006)
   floor(t,fill,sector(radius-.30,radius-.24),.749,.125,'484543','SmoothPlastic','Curved desk edge',False,.006)
   band=sector(radius+1.095,radius+1.119).intersection(outline)
   floor(t,fill,band,.031,.015,'c0bab0','Metal','Curved floor transition trim',False,.005)
 # Two audience rows, split by a continuous center aisle at the main entry.
 for y in (-5.98,-7.05):
  for side,count in ((-1,6),(1,7)):
   for j in range(count):
    conference_chair(t,side*(.96+j*.614),y,1,'Theater seat')
 # Elliptical reflected ceiling: two dropped rings with an exposed white
 # acoustic grid above the chamber and suspended linear lighting.
 inner=S.Point(0,.18).buffer(1,quad_segs=32)
 from shapely.affinity import scale
 core=scale(inner,4.68,5.52)
 outer=scale(inner,5.85,6.58)
 floor(t,fill,outer.difference(core),H-.303,.252,'eeede9','SmoothPlastic','Chamber soffit',False,.01)
 floor(t,fill,outer.buffer(.154).difference(outer),H-.185,.104,'d6d5d0','SmoothPlastic','Chamber cove',False,.01)
 floor(t,fill,outer.buffer(.23).difference(outer.buffer(.154)),H-.153,.025,'f7f3e8','Neon','Indirect chamber light ring',False,.01)
 for j in range(24):
  a=polar(2*pi*j/24)
  disk(t,a.real*5.28,a.imag*6.01+.18,H-.315,.091,j%3==0)
 for x in range(-4,5):
  extent=5.52*sqrt(1-(x/4.68)**2)
  t.box('Ceiling grid',x,.18,H-.024,.021,extent*2,.024,'b9b9b6','Metal')
 for y in range(-5,6):
  extent=4.68*sqrt(1-(y/5.52)**2)
  t.box('Ceiling grid',0,y+.18,H-.024,extent*2,.021,.024,'b9b9b6','Metal')
 for x in (-2.52,2.52):
  light=t.box('Suspended linear light',x,.83,H-.736,.126,4.86,.084,'fff7e9','Neon')
  lamp(light,.74,30,'fff8ea')
  for y in (-1.27,2.94):t.cylinder('Light suspension',x,y,H-.716,.023,.72,'a8aaa8')
 frontage(root.child(0,0,z=floors[2]),-11.656,22.271,-1j,12.73,'STUDENT GOVERNMENT','',trim)

def partitions(root):
 """Close the unmodeled back-of-house strips and form real connecting
 passages. None of the public entrances is replaced by a barrier."""
 s=root.child(0,0,z=floors[0])
 def line(points,h=4.185,c='e7d9c1',material='SmoothPlastic'):
  for a,b in zip(points,points[1:]):
   wall(s,'Public partition',a,b,.01,h,'f0eae0',material)
   # Photo of the upper rotunda shows a light beige lower wall, broad
   # cream upper wall and a thin dark horizontal divider. Keep the base
   # partition and door positions, adding only finish layers.
   if h>1.6:
    wall(s,'Public corridor dado',a,b,.139,1.12,'d7ba96','SmoothPlastic',.188,False)
    wall(s,'Public corridor dark divider',a,b,1.247,.044,'4f4a43','SmoothPlastic',.203,False)
   wall(s,'Wall skirting',a,b,.015,.138,'594f48','SmoothPlastic',.202,False)
 # Double-height ballroom, single-height office and service areas.
 line([-57.338+16.58j,-57.338+17.721j],7.39)
 line([-57.338-19.38j,-57.338-24.959j],7.39)
 line([-46.74+17.64j,-46.74+5.51j,-37.788+5.51j,-37.788+20.927j],4.234)
 line([-47.314-28.664j,-47.314-19.125j,-32.117-19.125j,-26.541-14.532j,-26.541-5.262j,-24.59-5.262j])
 line([-31.976-28.55j,-28.014-28.55j,-28.014-19.165j,-31.976-19.165j])
 line([-47.117-34.704j,-47.117-44.803j])
 line([-32.899-34.704j,-32.899-44.803j])
 line([-27.018-34.723j,-27.018-44.786j])
 line([-14.099-32.926j,-14.099-33.461j])
 line([10.831+.52j,10.831+4.167j,25.562+4.167j])
 line([10.832-7.412j,23.07-7.412j])
 line([17.84+4.157j,17.84+11.482j,25.894+11.482j])
 line([19.321-12.669j,19.32-21.959j])
 # The rear of the retail volume follows the south patio cut in the footprint.
 line([8.872-23.023j,16.615-23.023j,16.615-26.571j])
 # Frame the routes around the gallery. Use generous openings at the
 # public counter and event rooms instead of inventing nearby offices.
 for f in (1,2):
  s=root.child(0,0,z=floors[f])
  h=(floors[2] if f==1 else top)-floors[f]-.213
  line([10.577+2.987j,10.577+10.482j,26.549+10.482j,26.549+3.881j],h)
  line([11.32+1.377j,11.32-7.898j,22.965-7.898j],h)
  line([-27.625-5.399j,-27.625-15.321j,-24.677-15.321j,-24.677-5.399j],h)
  line([-33.599-21.248j,-33.599-25.047j,-41.729-25.047j],h)
  line([-22.892-21.248j,-22.892-22.798j],h)
  line([.826-16.511j,.826-25.92j],h)
  line([12.158-16.511j,17.984-16.511j,17.984-21.924j],h)
  if f==2:
   line([32.392+10.678j,32.392+37.487j,-3.971+37.487j,-3.971+34.212j],h)
   line([-11.626+15.847j,-11.626+28.602j,-17.187+34.918j],h)
   for a in range(3):
    table(s,3.145+4.951*a,12.532,1,a)
   for y in (18.13,26.448):cafe_table(s,30.223,y,1)
  if f==1:
   for x in (-37.622,-33.847):
    for y in (-19.58,-15.525):cafe_table(s,x,y,1)
  for x in (-38.173,-34.587,-30.054):
   for y in (-4.961,-12.746):
    cafe_table(s,x,y,1)
  # Light trough and a continuous wall bench along the gallery windows.
  for i in range(5):
   v=s.child(15.153+1.664*i,-12.471)
   v.box('Window bar',0,0,.938,1.66,.664,.083,'c49968','Wood',solid=True)
   v.box('Support',-.618,0,.009,.063,.512,.932,'493d37','Metal')
   chair(v,0,-.682,1,'373636','Study chair')
  for x0,y0,a in [(-30.849,-39.584,.6)]:
   cafe_table(s,x0,y0,polar(a))
  for x,y in [(-29.738,-32.711),(-21.647,-30.978),(-34.759,-43.91)]:
   if x<-23 or f==1:planter(s,x,y,.01,.394,1.616)
 for y in (18.7,21.116,28.211):
  planter(s,30.118,y+2.117,.018,.298,1.55)
