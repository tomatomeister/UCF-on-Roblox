"""Public counters and two-level food hall based on the UCF expansion plans,
CPPI completion photos and the Food and Vendors directory. No stock photos
or menus are embedded. The counter lengths and seating positions are inferred.
"""
from union_space import *
from math import radians

stair_origin=-12.65+17.37j
stair_axis=polar(radians(20))
stairs_end=stair_origin+10.482j*stair_axis
ash='a09b8f'
bone='efece3'
mustard='f3b51b'
graphite='65686a'
iron='777c7d'
seat_colors=[mustard,graphite,'dedbd2',mustard]
def stair_space(extra=.012):
 return world(S.box(-1.351-extra,-extra,1.351+extra,10.484+extra),stair_origin,stair_axis)
def stair(root,fill):
 t=root.child(*xy(stair_origin),stair_axis,floors[0])
 dz=(floors[1]-floors[0])/2
 stride=.352
 reach=12*stride
 t.box('Food hall landing',0,5.241,dz-.165,2.712,2.046,.165,'746f6c','Granite',solid=True)
 for i,start in enumerate((0,6.258)):
  v=t.child(0,start,z=dz*i)
  for j in range(12):
   y=(j+.5)*stride
   h=(j+1)*dz/12
   v.box('Tread',0,y,h-.19,2.698,stride+.006,.19,'77746f','Granite',solid=True)
   v.box('Aluminum edge',0,y-.158,h,2.517,.038,.018,'c5c5c2','Metal')
   for x in (-.675,0,.675):v.box('Stair tile joint',x,y,h-.009,.017,.31,.018,'595957','SmoothPlastic')
  for d in (-1,1):
   x=d*1.292
   for h in (-.122,.224,.408,.603,.816,1.073):
    v.rod('Steel stair rail',(x,0,h+.071),(x,reach,h+dz+.071),.168 if h<0 else .068 if h>1 else .048,'a8adae','Metal',h>=0,width=.126 if h<0 else None)
   for j in range(5):
    v.cylinder('Newel',x,reach*j*.25,dz*j*.25,.083,1.14,'a8adae','Metal')
   v.rod('Flight guard',(x,0,.622),(x,reach,dz+.622),1.08,iron,'Metal',False,.077,solid=True,Transparency=1,CastShadow=False)
 for d in (-1,1):
  x=d*1.291
  t.box('Landing guard',x,5.241,dz,.088,2.149,1.1,iron,'Metal',solid=True,Transparency=1)
  for h in (.27,.48,.67,.861,1.132):t.rod('Round landing rail',(x,4.19,dz+h),(x,6.29,dz+h),.076 if h>1 else .049,'a8adae','Metal')
  for h in (.196,.382,.569,.757,.947,1.123):
   t.rod('Food gallery rail',(d*1.398,-.027,2*dz+h),(d*1.398,10.503,2*dz+h),.083 if h>1 else .049,'a8adae','Metal')
   if d==1:t.rod('Food gallery rail',(-1.408,-.054,2*dz+h),(1.408,-.054,2*dz+h),.083 if h>1 else .049,'a8adae','Metal')
  t.box('Gallery guard',d*1.397,5.238,2*dz,.079,10.584,1.13,iron,'Metal',solid=True,Transparency=1)
  t.box('Stair reveal',d*1.405,5.245,2*dz-.66,.115,10.581,.677,bone,'SmoothPlastic')
  for j in range(9):t.box('Rail post',d*1.397,-.053+1.311*j,2*dz,.068,.064,1.158,iron,'Metal')
 t.box('Stair guard',0,-.053,2*dz,2.817,.079,1.132,iron,solid=True,Transparency=1)
 t.box('Stair reveal',0,-.061,2*dz-.66,2.817,.129,.677,bone)
 t.box('Rail post',0,-.053,2*dz,.068,.064,1.158,iron,'Metal')
def chair(s,x,y,axis,c,name='Dining chair'):
 v=s.child(x,y,axis)
 v.box(name,0,0,.438,.48,.443,.058,c,'SmoothPlastic',cls='Seat',solid=True,CanTouch=False)
 # Injection-moulded shell from the photographed yellow/gray chairs: the
 # back flares toward the rounded shoulder and its sides curl forward.
 for side in (-1,1):
  v.rod('Moulded seat edge',(side*.218,-.176,.468),(side*.218,.172,.468),.047,c,'SmoothPlastic')
 for a,b in [(-.225,-.132),(-.132,0),(0,.132),(.132,.225)]:
  mid=(a+b)/2
  curl=.055*(abs(mid)/.225)**1.7
  v.rod('Moulded seat back',(mid,-.209+curl,.49),(mid*1.04,-.273+curl,.866),.043,c,'SmoothPlastic',False,b-a+.006)
 v.rod('Moulded rim',(-.225,-.226,.866),(.225,-.226,.866),.052,c,'SmoothPlastic')
 for d in (-1,1):
  v.rod('Seat frame',(d*.208,-.222,.039),(d*.208,-.164,.459),.032,iron)
  v.rod('Seat frame',(d*.208,.21,.039),(d*.208,.151,.459),.032,iron)
  v.rod('Glide',(d*.208,.223,.038),(d*.208,-.234,.038),.03,iron)
def table(s,x,y,axis=1,index=0):
 t=s.child(x,y,axis)
 t.box('Dining top',0,0,.754,1.571,.838,.041,'eeeae2','SmoothPlastic',solid=True)
 t.box('Edge tape',0,0,.735,1.568,.835,.024,'bdbab4','Metal')
 for side in (-1,1):
  for dy in (-.331,.331):t.rod('Dining table leg',(side*.697,dy,.022),(side*.651,dy,.743),.036,iron,'Metal')
  t.rod('Dining underframe',(side*.651,-.331,.707),(side*.651,.331,.707),.043,iron,'Metal')
  for d in (-1,1):
   chair(t,.394*d,.773*side,-side,seat_colors[(index+int(d+side/2+2.5))%4])
def cafe_table(s,x,y,a=1,r=.54):
 t=s.child(x,y,a)
 t.cylinder('Tulip foot',0,0,.023,.608,.041,'383438')
 t.cylinder('Table pedestal',0,0,.058,.087,.678,ink)
 t.cylinder('Café table',0,0,.729,r*2,.064,'c18f58','Wood',solid=True)
 for k in range(3):
  ax=polar(2*k*pi/3)
  chair(t,*xy(-1j*ax*(r+.346)),ax,'373538','Café chair')
def display(s,x,y,z,words,c):
 v=s.child(x,y,z=z)
 v.box('Menu casing',0,0,0,1.191,.089,.717,ink)
 v.box('Backlit menu',0,-.054,.036,1.126,.033,.647,c,'SmoothPlastic')
 v.label('Category',words,0,-.081,.469,1.02,.158,'fff6dc',face='Back')
 for i in range(4):
  v.box('Menu print',-.101,-.073,.101+i*.084,.682-.061*(i%3),.017,.023,'e2d9c7')
  v.box('Menu price',.417,-.073,.101+i*.084,.124,.017,.023,'e3ccb2')
def register(t,x,y,z):
 v=t.child(x,y,z=z)
 v.box('Terminal base',0,0,0,.337,.279,.049,'302e2e')
 v.cylinder('Swivel',0,0,.047,.063,.23,'3c3e42')
 v.box('Register',0,0,.189,.376,.081,.241,'23272b')
 v.box('Register display',0,-.046,.22,.33,.023,.183,'4c7982')
 v.box('Card reader',.21,-.159,.052,.136,.116,.143,'333337')
def counter(s,x,y,a,L,title,accent,labels,material='SmoothPlastic',rear=True):
 # Customer stands on the -y side. Cabinet, glass sneeze shield, pass,
 # overhead menu, lit soffit, checked wall and return at the ends.
 v=s.child(x,y,a)
 v.box('Toe kick',0,.031,.008,L-.075,.842,.143,ink)
 v.box('Counter facing',0,0,.139,L,.866,.809,'a87542' if material=='Wood' else '373635',material,solid=True)
 v.box('Counter trim',0,-.439,.139,L,.031,.063,accent,'Metal')
 if material=='Wood':
  # Warm illuminated timber slats visible on the completed coffee counter.
  n=round(L/.117)
  for j in range(n):
   v.box('Coffee counter slat',L*((j+.5)/n-.5),-.454,.19,L/n-.018,.039,.741,'b9854b','Wood')
  v.box('Amber toe-kick light',0,-.45,.15,L-.08,.033,.037,'ffce83','Neon')
 v.box('Quartz top',0,0,.938,L+.065,1.054,.098,'eeebe3','Marble',solid=True)
 v.box('Tray slide',.417,-.547,.773,L*.62,.257,.037,steel,'Metal')
 for side in (-1,1):
  v.box('Side casing',side*(L/2-.097),1.192,.003,.191,2.738,2.874,'eae0d1',solid=True)
  v.box('Glass support',side*L*.28,-.259,1.029,.037,.046,.582,steel,'Metal')
 v.box('Display glass',0,-.261,1.091,L*.558,.031,.484,'cadddc','Glass',Transparency=.658)
 v.box('Canopy rail',0,-.266,1.574,L*.578,.063,.048,steel,'Metal')
 if material=='Wood':
  # The photographed warm cafe bar has a pale soffit, a modest name sign
  # and timber face; retain the directory name without asserting a surveyed brand finish.
  v.box('Cafe soffit',0,.098,3.14,L,.539,.477,'e0c49e','SmoothPlastic')
  v.box('Cafe name fascia',0,-.012,2.88,L*.842,.071,.35,accent,'SmoothPlastic')
  v.label('Vendor name',title,0,-.064,2.921,L*.80,.254,'fff6dd',face='Back')
 else:
  v.box('Upper fascia',0,.098,2.769,L,.539,.848,accent,material)
  v.box('Aluminum sill',0,-.161,2.756,L,.088,.054,'e6ded2','Metal')
  v.label('Vendor name',title,0,-.192,2.957,L*.873,.426,'fff6dd',face='Back')
 v.box('Recessed cove',0,-.03,3.578,L,.45,.087,'fff3e6','Neon')
 lamp(v.box('Under counter glow',0,-.449,.175,L*.975,.033,.039,'fcebca','Neon'),.295,10)
 if rear:
  v.box('Back counter',0,2.267,.028,L,.724,.929,'92847b','Metal',solid=True)
  v.box('Backbar wall',0,2.576,0,L,.184,3.632,'d5ba99' if material=='Wood' else accent,material,solid=True)
  if material=='Wood':
   # Warm small-format backsplash tiles and lit wood canopy are visible in CPPI's café photograph.
   for j in range(1,round(L/.19)):
    v.box('Backbar tile joint',L*(j/round(L/.19)-.5),2.475,.935,.018,.018,2.48,'bda180')
   for k in range(13):v.box('Backbar tile joint',0,2.474,.935+k*.19,L,.018,.018,'bda180')
   for x in (-3.75,-1.25,1.25,3.75):disk(v,x,1.26,3.29,.086,True)
  else:
   for k in range(6):v.box('Tile line',0,2.476,1.052+.142*k,L,.023,.02,'cfbdb6')
  for k in range(3):display(v,(k-1)*1.266,2.287,1.922,labels[k],'303338')
  v.box('Prep shelf',0,2.192,.929,L,.88,.118,steel,'Metal')
  for k in range(4):
   v.box('Prep bin',(k-1.5)*.621,2.114,1.033,.566,.411,.175,'b0aaa3','Metal')
   v.box('Prep insert',(k-1.5)*.621,2.09,1.197,.479,.342,.033,['c18b4e','52683e','834b39','e8d0a5'][k])
 register(v,-.381*L,-.059,1.041)
 for j in (-1,0,1):disk(v,j*.341*L,.047,2.764,.078,j==0)

def dining_finish(t,fill,main,i,ceiling):
 # Photo registration follows the curved dining wing, its staircase and
 # vendor frontage. Finishes stop at a straight corridor transition.
 area=S.Polygon([(-44,5.7),(-19,5.7),(-11,10),(29,11),(29,29),(0,33),(-21,34),(-44,25)])
 if i==1:
  # The upper visitor plan shows the dining wing west of the meeting suite.
  # Do not paint terrazzo across Key West or the seven meeting rooms.
  area=area.intersection(S.box(-100,-100,-8.9,100)).union(S.box(-42,-4,-19,7.4))
 area=area.intersection(main).difference(S.Point(*xy(atrium)).buffer(11.34))
 floor_area=area.difference(stair_space(.045)) if i else area
 # Roblox Granite renders as a very dark, coarse stone even with a pale
 # tint. Concrete gives the photographed light, finely mottled finish.
 floor(t,fill,floor_area,.024,.018,'dedbd2','Concrete','Food hall polished terrazzo',False,.018)
 # The photo shows white acoustic ceiling tiles with wide black service
 # cuts and round recessed fixtures. Align the grid with the seating banks.
 from union_atrium import opening,stair_hole
 plafond=area.difference(opening(i+1).union(stair_hole()))
 if i==0:plafond=plafond.difference(stair_space(.025))
 anchor=-23.71+17.14j
 axis=polar(-pi/4)
 rect=world(plafond,-anchor/axis,axis.conjugate())
 v=t.child(*xy(anchor),axis)
 x,y,X,Y=rect.bounds
 cuts=S.union_all([S.box(x,-.35,X,.35),S.box(-.24,y,.24,Y)])
 channels=rect.intersection(cuts)
 floor(v,fill,channels,ceiling-.026,.038,'202327','SmoothPlastic','Open ceiling service channel',False,.018)
 grid=rect.difference(cuts.buffer(.018))
 pitch=.61
 for flip in (False,True):
  lo,hi=(x,X) if not flip else (y,Y)
  for j in range(int(lo/pitch)-1,int(hi/pitch)+2):
   q=j*pitch
   raw=[(q,y-1),(q,Y+1)] if not flip else [(x-1,q),(X+1,q)]
   for line in S.get_parts(S.LineString(raw).intersection(grid)):
    if line.geom_type!='LineString' or line.length<.07:continue
    a,b=map(lambda p:complex(*p),(line.coords[0],line.coords[-1]))
    v.box('Acoustic ceiling joint',*xy((a+b)/2),ceiling-.045,abs(b-a),.016,.015,'bfc0ba','SmoothPlastic',axis=(b-a)/abs(b-a))
 # Soft reflected light from the pale dining surfaces fills in the ceiling
 # under Roblox's directional lighting. Local omnidirectional sources
 # avoid sharp cones across the walls and the photographed dark slots.
 spacing=6.71
 interior=grid.buffer(-.36)
 for ix in range(int(x/spacing)-1,int(X/spacing)+1):
  for iy in range(int(y/spacing)-1,int(Y/spacing)+1):
   a,b=(ix+.5)*spacing,(iy+.5)*spacing
   if not interior.covers(S.Point(a,b)):continue
   p=v.box('Dining ceiling reflected light',a,b,ceiling-1.74,2.19,2.19,.025,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False)
   p['Children']=[dict(ClassName='PointLight',Name='Ceiling reflection',Properties=dict(Brightness=.68,Range=19,Color=rgb('fffaf4'),Shadows=False))]
 for ix in range(int(x/(pitch*3))-1,int(X/(pitch*3))+1):
  for iy in range(int(y/(pitch*3))-1,int(Y/(pitch*3))+1):
   a,b=(ix*3+.5)*pitch,(iy*3+.5)*pitch
   if not grid.buffer(-.22).covers(S.Point(a,b)):continue
   if (ix+iy)%7==0:
    v.box('Ceiling return air grille',a,b,ceiling-.055,.54,.54,.028,'cececa','Metal')
    for j in range(5):v.box('Air grille slot',a,b+(j-2)*.081,ceiling-.060,.44,.028,.016,'8c908e','Metal')
   else:disk(v,a,b,ceiling-.075,.102,(ix+2*iy)%5==0)

def dining(s,fill,main):
 stair(s,fill)
 g=s.child(0,0,z=floors[0])
 # The curve is faceted along the service front, away from the main aisle.
 stations=[
  (3.21,27.46,-8,7.297,'HALAL SHACK','a03b30',('BOWLS','WRAPS','SIDES')),
  (10.508,27.581,10,7.211,'QDOBA','486e50',('BURRITOS','BOWLS','TACOS')),
  (17.543,28.913,11,6.98,'PANDA EXPRESS','922f2c',('ENTRÉES','SIDES','BOWLS')),
  (22.347,25.855,-66,7.58,'HUEY MAGOO’S','694436',('TENDERS','SANDWICHES','SAUCES')),
  (23.471,17.779,-93,8.494,'THE 407 STACK','a56b39',('SANDWICHES','WRAPS','SALADS')),
  (2.561,10.791,0,5.095,'BENTO SUSHI','355a64',('ROLLS','BOWLS','SIDES'))]
 for x,y,deg,size,title,color,food in stations:
  counter(g,x,y,polar(radians(deg)),size,title,color,food)
 # Matte breaks in the terrazzo run parallel to the counter line.
 for x,y,deg,L,*_ in stations[:-1]:
  t=g.child(x,y,polar(radians(deg)))
  t.box('Food court inlay',0,-2.387,.006,L+.344,.104,.025,'877b70','Granite')
 wall(g,'Service wall',-.47+30.12j,22.55+32.142j,0,4.184)
 wall(g,'Back of house',-.53+30.12j,-.53+44.84j,0,4.189)
 wall(g,'Service wall',22.53+32.142j,25.998+25.911j,0,4.184)
 wall(g,'Back of house',25.998+25.911j,26.149+11.78j,0,4.184)
 wall(g,'Service wall',26.149+11.78j,34.217+11.78j,0,4.184)
 # High contrast tray rail, service portal and passage to the retail mall.
 for i in (0,1):
  t=s.child(0,0,z=floors[i]+.009)
  ceiling=floors[i+1]-t.h-.215
  z=floors[i]+.021
  dining_finish(t,fill,main,i,ceiling)
  rows=0
  for a in (-10.18,-6.074,-1.919,2.186,6.31,10.396):
   for b in (-8.037,-4.089,-.128,3.816,7.82):
    p=-23.71+17.14j+polar(-pi/4)*complex(a,b)
    if p.real> -11.75 or p.imag<7.23 or abs(p-atrium)<15.4:continue
    if (p.real+3.3)**2+(p.imag+6.6)**2>36.51**2:continue
    if stair_space(2.12).contains(S.Point(*xy(p))):continue
    if i and p.imag<11 and p.real< -24:continue
    # Join tables into the longer runs visible in the dining photograph.
    # Keep the same rows, preserve the straight stair approach, and only
    # extend banks into the clear seating zone away from the five piers.
    axis=polar(-pi/4)
    piers=[complex(x,y) for x,y in [(-32.77,16.334),(-25.374,24.52),(-18.481,14.097),(-9.857,28.355),(-15.792,6.166)]]
    bank=[p-axis*.802,p+axis*.802]
    if all(main.buffer(-1.24).covers(S.Point(*xy(q))) and not stair_space(2.4).covers(S.Point(*xy(q))) and min(abs(q-pier) for pier in piers)>1.63 and abs(q-atrium)>15.3 and q.real< -12.3 for q in bank):
     for q in bank:table(t,*xy(q),axis,rows+i)
    else:table(t,*xy(p),axis,rows+i)
    rows+=1
  for x,y in [(-32.77,16.334),(-25.374,24.52),(-18.481,14.097),(-9.857,28.355),(-15.792,6.166)]:
   t.box('Food hall pier',x,y,-.015,.644,.644,ceiling+.035,'ece9e0','SmoothPlastic',solid=True)
   t.box('Kick plate',x,y,-.01,.659,.659,.158,'aaa49d','Metal')
 # Starbucks serves the second-floor study tables, not the ground level.
 upper=s.child(0,0,z=floors[1])
 counter(upper,-31.36,4.76,1,10.37,'S T A R B U C K S','275446',('COFFEE','ESPRESSO','TEA'),'Wood')
 # The completion photograph shows gray lounge chairs in front of the coffee
 # counter and mustard accents around pale tables. Use one lounge group in
 # place of a cafe set while keeping the existing central aisle open.
 lounge=upper.child(-35.08,1.886)
 lounge.box('Lounge table',0,0,.462,.83,.69,.056,'c3a47b','Wood',solid=True)
 lounge.box('Lounge table base',0,0,.021,.242,.238,.431,'4c4945','Metal')
 for x in (-.87,.87):
  t=lounge.child(x,0,1j if x<0 else -1j)
  t.box('Coffee lounge seat',0,0,.408,.62,.585,.114,'777778','Fabric',cls='Seat',solid=True,CanTouch=False)
  t.box('Lounge chair back',0,-.308,.437,.69,.18,.49,'737476','Fabric')
  t.rod('Rounded lounge back top',(-.32,-.305,.915),(.32,-.305,.915),.118,'77797a','Fabric')
  for side in (-1,1):
   t.box('Lounge arm',side*.357,0,.405,.129,.67,.23,'797a7b','Fabric')
   t.rod('Rounded lounge arm', (side*.357,-.28,.634),(side*.357,.282,.634),.124,'77797a','Fabric')
  for dx in (-.27,.27):
   for dy in (-.24,.24):t.box('Lounge chair leg',dx,dy,.023,.043,.043,.385,'434345','Metal')
 for j in (1,2):cafe_table(upper,-35.08+j*4.158,1.886,polar(.65*j))
 for x,y in [(-14.269,7.958),(-19.15,4.181),(-10.119,9.205),(-2.394,9.209),(3.711,4.594),(6.85,2.313)]:
  if min(abs(complex(x,y)-complex(p,q)) for p,q,*_ in stations)>3.03:
   cafe_table(g,x,y,polar(.22*x))
 for x,y in [(-13.775,7.496),(-17.574,5.888),(-1.179,9.293),(4.533,6.823),(6.184,2.814),(7.142,-2.732)]:
  cafe_table(upper,x,y,polar(.18*y))
