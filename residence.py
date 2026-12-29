import shared125
"""Tower III courtyard wings. All horizontal dimensions in meters.
The 4/2 is a furnished demonstration, not an assignment or unit lookup.
"""
import honors_lab124
import bedroom123
from details import kit,cream,wood,dark,gold,sage,blue,palm
import math
O=351.3566835+509.6536464j
U=.509+.861j
U/=abs(U)
ivory='f4efe2'
oak='bb8957'
graphite='303337'
stone='d5c8ad'
white='fbfaf5'
bronze='514337'
teal='3c827b'
def location(x,y):return O+U*complex(x,y)
def wall_span(a,b):
 m=((a+b)*.5-O)/U
 return 12<abs(m.real)<20 and 4.3<m.imag<5.4 and 20<abs(a-b)<23

def joinery(put,parts,o,u,h):
 p,sign,light,table,chair,lift=kit(put,parts,o,u,h)
 def fine(name,x,y,z,w,d,t,c,mat='SmoothPlastic',**kw):
  p(name,x,y,z,w,d,t,c,mat,CanCollide=False,CanTouch=False,CanQuery=False,**kw)
 def frame(x,y,width,side=1):
  for end in [-1,1]:
   fine('Casing',x+end*width/2,y,0,.079,.21,2.47,white)
  p('Header',x,y,2.45,width+.12,.15,1.01,ivory)
  fine('Lintel',x,y,2.38,width+.17,.22,.1,white)
  fine('Switch plate',x+width/2+.16,y-.09*side,1.21,.09,.02,.14,white)
 def door(x,y,width,label):
  frame(x,y,width)
  p('Suite panel',x,y,.059,width-.073,.08,2.36,'91633d','Wood')
  parts[-1]['Children']=[dict(ClassName='ProximityPrompt',Name='Open',Properties=dict(ActionText='Open',ObjectText=label,MaxActivationDistance=8,RequiresLineOfSight=False))]
 def art(x,y,z,w,side,colors):
  fine('Print frame',x,y,z,w,.06,w*.69,bronze)
  fine('Matte',x,y+side*.04,z+.04,w-.08,.035,w*.69-.08,white)
  for j,c in enumerate(colors):
   fine('Print',x,y+side*.065,z+w*(.09+.127*j),w*.87,.021,w*.13,c)
 def sofa(x,y,n,cloth):
  for a in (-1,1):
   for b in (-1,1):fine('Foot',x+a*n*.29,y+b*.32,.04,.08,.08,.17,bronze)
  p('Base',x,y,.17,n*.63+.25,.87,.21,cloth,'SmoothPlastic')
  for side in (-1,1):
   dx=x+side*(n*.315+.07)
   if n==1 and cloth=='9f9282':
    p('Chair wood arm',dx,y,.688,.096,.88,.062,oak,'Wood')
    for j in range(5):fine('Arm spindle',dx,y-.36+j*.18,.21,.045,.05,.48,oak,'Wood')
   else:p('Armrest',dx,y,.33,.14,.87,.43,cloth,'SmoothPlastic')
  for j in range(n):
   a=x+.63*(j-(n-1)/2)
   p('Upholstery',a,y+.101,.38,.61,.64,.17,cloth,'Fabric',cls='Seat',CanTouch=n==3 and j==1)
   fine('Seat seam',a,y+.421,.487,.597,.021,.022,'928b74','Fabric')
   p('Back cushion',a,y-.32,.37,.61,.2,.67,cloth,'Fabric')
  if cloth=='503939':
   for a in (-1,1):fine('Wood arm cap',x+a*1.015,y,.76,.144,.872,.046,oak,'Wood')
   for j in range(3):
    for dy in (.347,.371):fine('Seat piping',x+.63*(j-1),y+dy,.534,.579,.018,.016,'896b58','Fabric')
  if cloth=='9f9282':
   fine('Ivory pillow',x,y-.14,.557,.51,.22,.39,'e7e5da','Fabric')
  else:fine('Throw pillow',x-.63*(n-1)/2,y-.05,.56,.42,.21,.4,'dacabe','Fabric')
 def plant(x,y,z,r=.2):
  fine('Stoneware',x,y,z,r*1.7,r*1.7,r*1.45,'d8cdba','Concrete')
  for j in range(5):
   angle=j*2.4
   fine('Leaf',x+r*.76*math.cos(angle),y+r*.76*math.sin(angle),z+r,r,r,1.7*r+j*.095*r,['518057','365f43'][j%2],'SmoothPlastic',Shape='Ball')
 return p,fine,frame,door,art,sofa,plant,sign,light

def suite(put,parts,o,u,f,side):
 h=f*3.7
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,o,u,h)
 rich=f in (1,2)
 cloth=['596e80','b88e6a','445562','879485','697485','846866'][f-1]
 p('Carpet',8,2.94,.01,16,5.87,.05,'b9aa94','Fabric')
 p('Entry vinyl',8,.99,.06,7.65,1.92,.023,'c8bda4','Marble')
 for j in range(15):
  F('Grout',4.28+j*.498,1.029,.085,.018,1.788,.016,'988e80')
 for j in range(3):F('Grout',8,.522+j*.49,.085,7.63,.018,.016,'988e80')
 p('Ceiling',8,2.94,3.10,16,5.88,.12,'f6f2e7','Concrete')
 for x in (0,16):p('Party wall',x,2.95,0,.135,5.9,3.49,ivory)
 for a,b in ((0,9.52),(10.94,16)):
  p('Entry wall',(a+b)/2,0,0,b-a,.15,3.47,ivory)
  F('Baseboard',(a+b)/2,.09,.06,b-a,.043,.14,white)
 door(10.23,0,1.42,'Furnished 4/2 model')
 sign('4 / 2    •    MODEL '+side,10.23,-.129,2.49,2.76)
 F('Entry rug',10.23,.53,.088,1.29,.73,.026,'534f49','SmoothPlastic')
 art(8.8,.1,1.22,.75,1,['d8b468','dc8957','a95442','5a5145'])
 # Slab edges around the actual openings replace opaque window stickers.
 finish='ede7dc'
 p('Knee wall',8,5.9,0,16,.22,.87,finish,'Concrete')
 p('Soffit',8,5.9,2.62,16,.22,1.08,finish,'Concrete')
 prev=0
 for x,w in [(1.79,1.33),(5.18,1.043),(8,2.21),(10.82,1.043),(14.21,1.33)]:
  lo=x-w/2
  p('Stucco',(prev+lo)/2,5.9,.87,lo-prev,.22,1.75,finish,'Concrete')
  p('Courtyard glass',x,5.91,.87,w,.05,1.75,'8cb7c5','Glass',Transparency=.66)
  for dx in [-w/2,0,w/2]:p('Anodized frame',x+dx,5.9,.87,.066,.205,1.75,'514f4b','Metal')
  p('Sill',x,5.89,.83,w+.24,.49,.089,white)
  p('Window head',x,5.9,2.56,w+.17,.3,.13,white)
  F('Blind rail',x,5.72,2.52,w+.18,.13,.12,white)
  for j in range(4):
   for end in (-1,1):F('Vertical blind',x+end*(w/2-j*.06),5.74-j*.009,.93,.074,.025,1.61,ivory,'SmoothPlastic')
  prev=x+w/2
 p('Stucco',(16+prev)/2,5.9,.87,16-prev,.22,1.75,finish,'Concrete')
 for x in (3.05,6.1,9.9,12.95):
  p('Partition',x,3.95,0,.12,3.9,3.47,ivory)
  F('Skirt',x,3.98,.06,.18,3.79,.13,'544b43')
 for mirror in (False,True):
  X=lambda x:16-x if mirror else x
  for x,w in ((.846,1.692),(5.258,1.684)):
   p('Room wall',X(x),2,0,w,.126,3.45,ivory)
  for x in (2.34,3.765):frame(X(x),2,1.29)
  # The furnished Towers photograph shows an open ivory door toward the bedroom.
  if not mirror:
   bedroom123.bedroom(put,parts,F,rich)
   F('Bedroom door leaf',2.912,2.705,.092,.057,1.186,2.278,'efe8dc')
   F('Lever rose',2.853,3.164,1.06,.065,.119,.119,'a39988','Metal')
   F('Lever stem',2.795,3.164,1.095,.092,.038,.037,'b9b7b2','Metal')
   F('Nickel lever',2.746,3.099,1.093,.033,.164,.041,'bebdbb','Metal')
   F('Warm base',.845,2.085,.066,1.686,.047,.126,'756a5d')
   F('Outlet',1.61,2.092,.35,.102,.036,.147,ivory)
   for z in (.391,.451):F('Socket',1.61,2.113,z,.045,.017,.028,'bfb5a9')
  F('Vanity tile',X(3.054),1.008,.064,1.809,1.842,.023,'d0c2ae','Marble')
  for j in range(3):
   F('Tile joint',X(2.6+.452*j),1,.088,.016,1.821,.016,'b9a791')
   F('Tile joint',X(3.05),.546+.452*j,.088,1.79,.016,.016,'b9a791')
  # Two baths with separate double vanities, as drawn by UCF Housing.
  p('Bath wall',X(2.15),.455,0,.12,.91,3.44,ivory)
  p('Tile',X(1.075),1,.06,2.01,1.9,.032,'d9d7ce','Marble')
  # UCF lists 59 inches across the shower and a 77-inch shower height.
  span=59*.0254
  zhead=.092+77*.0254
  p('Bath tub',X(.5),1,.095,.8,span,.127,white)
  F('Enamel',X(.5),1,.222,.679,span-.12,.019,'ccd7d8')
  for edge in (-1,1):
   p('Bath apron',X(.5+.368*edge),1,.217,.064,span,.292,white)
   p('Bath end',X(.5),1+edge*(span/2-.032),.217,.677,.064,.292,white)
   F('Bath lip',X(.5+.368*edge),1,.508,.08,span,.027,'eaeae5')
  F('Tub drain',X(.5),.458,.241,.073,.073,.017,'697074','Metal')
  F('Tile backing',X(.091),1,.529,.052,span,1.789,'ece9df','Marble')
  for j in range(7):F('Horizontal grout',X(.123),1,.569+j*.282,.017,span,.017,'c3bfb5')
  for j in range(4):F('Vertical grout',X(.123),.55+.3*j,.529,.017,.017,1.789,'c3bfb5')
  F('Chrome rail',X(.92),1,2.121,.044,span,.045,'888e94','Metal')
  for j in range(9):
   yy=.304+j*.069
   F('Curtain fold',X(.913+.025*(j%2)),yy,.412,.046,.074,1.621,'97b2b3' if j%2 else '73969e','Fabric')
   F('Curtain tab',X(.92),yy,2.031,.036,.028,.116,'bdc3c2','Metal')
   for zz in (.574,.619):F('Curtain stripe',X(.942+.026*(j%2)),yy,zz,.018,.074,.024,ivory,'Fabric')
  F('Shower arm',X(.48),.196,zhead+.056,.036,.237,.037,'bcbcbc','Metal')
  F('Shower neck',X(.48),.301,zhead,.039,.039,.084,'969fa2','Metal')
  F('Shower rose',X(.48),.301,zhead-.044,.161,.157,.044,'9ba1a4','Metal')
  F('Water control',X(.48),.114,1.03,.139,.056,.138,'aaa9a5','Metal')
  F('Bath spout',X(.48),.169,.737,.068,.181,.074,'adb2b4','Metal')
  F('Towel rail',X(.67),1.857,1.56,.81,.055,.052,bronze,'Metal')
  for j in [0,1]:F('Bath towel',X(.47+j*.394),1.824,1.01,.36,.055,.59,[ivory,cloth][j],'Fabric')
  F('Bath mat',X(1.49),1.403,.095,.84,.61,.026,cloth,'Fabric')
  p('Tank',X(1.51),.26,.1,.52,.23,.73,white)
  p('Porcelain',X(1.51),.61,.1,.48,.67,.44,white,Shape='Ball')
  parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
  F('Lid',X(1.51),.61,.49,.49,.64,.072,white,Shape='Ball')
  parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
  F('Tank cover',X(1.51),.26,.834,.558,.254,.037,white)
  F('Flush handle',X(1.685),.394,.737,.096,.038,.035,'b1b3b5','Metal')
  p('Vanity',X(3.06),.37,.062,1.651,.5588,.83,'562922','Wood')
  # Two physical openings in the 65-inch slab, each with a recessed liner.
  for y,d in [(.168,.155),(.618,.063)]:
   p('Quartz',X(3.06),y,.89,1.651,d,.073,'e1d9c6','Marble')
  for x,w in [(2.345,.221),(3.06,.31),(3.775,.221)]:
   p('Quartz',X(x),.416,.89,w,.342,.073,'e1d9c6','Marble')
  for x in (2.68,3.44):
   F('Basin',X(x),.416,.895,.451,.342,.023,'aababd')
   for side in [-1,1]:
    F('Porcelain side',X(x+side*.213),.416,.914,.034,.348,.061,white)
    F('Porcelain rim',X(x),.416+side*.155,.914,.414,.038,.061,white)
   F('Drain',X(x),.388,.919,.062,.062,.018,'636e70','Metal')
   F('Aerator',X(x),.38,1.072,.044,.043,.038,'6a7679','Metal')
   F('Spout',X(x),.294,1.104,.046,.21,.042,'a2a9ad','Metal')
   for j in [-1,1]:F('Mixer',X(x+j*.105),.219,.974,.055,.079,.073,'b0b5b3','Metal')
   F('Tap',X(x),.213,.98,.06,.12,.15,'878e8d','Metal')
  F('Quartz upstand',X(3.06),.115,.958,1.651,.058,.079,'ebe6dd','Marble')
  for dx in (-.807,.807):
   F('Mirror clip',X(3.06+dx),.183,1.099,.034,.042,.067,'bbbcb9','Metal')
  F('Mirror frame',X(3.06),.107,1.017,1.63,.056,1.137,'aba8a4','Metal')
  F('Mirror',X(3.06),.148,1.045,1.59,.04,1.075,'d8d6c9','Glass',Reflectance=.14)
  F('Light housing',X(3.06),.143,2.141,1.61,.151,.19,'eee9e0')
  for j in range(6):
   F('Inset',X(2.385+j*.27),.659,.18,.247,.044,.53,'70322a','Wood')
   F('Handle',X(2.385+j*.27),.694,.553,.024,.035,.127,'b2abb0','Metal')
  for j in (-1,1):
   F('Vanity drawer',X(3.06+j*.404),.661,.735,.788,.042,.128,'6b312a','Wood')
   F('Vanity pull',X(3.06+j*.404),.694,.781,.153,.036,.028,bronze,'Metal')
  F('Vanity strip',X(3.06),.19,2.18,1.51,.215,.1,white,'Neon')
  light(X(2.4),1.12,3)
  # Provide visible, open clothes storage on the window wall between desks.
  for x in (.47,):
   F('Closet fascia',X(.47),4.99,2.7778,.76,1.58,.32,ivory)
   for edge in [4.2082,5.7718]:
    F('Closet jamb',X(.47),edge,.06,.749,.065,2.718,ivory)
   F('Closet shelf',X(x),4.99,1.7484,.68,1.4986,.039,white)
   F('Closet pole',X(x),4.99,1.641,.034,1.495,.04,'777775','Metal')
   for dy in (-.69,0,.69):
    F('Shelf cleat',X(.175),4.99+dy,1.521,.044,.038,.2274,white)
    F('Shelf support',X(.461),4.99+dy,1.714,.606,.038,.0344,white)
    F('Rod clip',X(x),4.99+dy,1.629,.061,.038,.085,white)
   for j in range(4):
    y=5.61-j*.142
    color=[blue,ivory,cloth,'393d40'][j]
    F('Hook',X(x),y,1.558,.023,.019,.115,'999d9c','Metal')
    F('Hanger',X(x),y,1.528,.352,.028,.031,oak,'Wood')
    F('Collar',X(x),y,1.501,.173,.091,.053,color,'Fabric')
    F('Shirt',X(x),y,.923+j*.022,.383,.073,.59-j*.022,color,'Fabric')
    for sign in (-1,1):
     F('Sleeve',X(x+sign*.208),y,1.267,.071,.09,.225,color,'Fabric')
 # Bed pivots trace the four orientations in the published 4/2 illustration.
 for idx,(x,y,r,dx,dy,turn) in enumerate([
  (.84,3.17,1,2.29,5.42,1),(4.16,3.94,-1j,5.04,5.42,1),
  (10.725,4.441,-1,10.82,2.48,-1),(14.85,3.58,1j,13.41,5.09,1j)]):
  b,det,_,_,_,_,_,_,_=joinery(put,parts,o+u*complex(x,y),u*r,h)
  accent=['adb2b4','87969f','c39d8e','88a89c'][idx]
  b('Bed rail',0,0,.405,1.372,1.956,.13,oak,'Wood')
  for end in (-1,1):
   for sideX in (-.634,.634):b('Post',sideX,end*.937,.06,.094,.09,.53 if end==1 else 1.02,oak,'Wood')
  b('Headboard cap',0,-.945,1.063,1.369,.085,.076,'bf9569','Wood')
  for slat in range(6):det('Headboard slat',-.51+.204*slat,-.945,.6,.065,.054,.47,'c79d71','Wood')
  b('Mattress',0,0,.54,1.34,1.88,.21,white,'SmoothPlastic')
  b('Duvet',0,.24,.74,1.37,1.48,.105,accent,'SmoothPlastic')
  if idx==0:
   bedroom123.bedding(det,rich)
   det('Quilt',0,.24,.837,1.37,1.48,.039,'b4afa8','SmoothPlastic')
   for j in range(6):
    yy=-.31+.214*j
    det('Woven band',0,yy,.877,1.377,.114,.021,'edeae4','SmoothPlastic')
    det('Pin stripe',0,yy+.084,.877,1.379,.026,.023,'55535a','SmoothPlastic')
    for sideX in (-1,1):
     det('Quilt return',sideX*.689,yy,.283,.03,.213,.594,'b8b4ad','SmoothPlastic')
     det('Band return',sideX*.708,yy,.283,.021,.114,.611,'edeae4','SmoothPlastic')
     det('Stripe return',sideX*.708,yy+.084,.283,.021,.026,.611,'55535a','SmoothPlastic')
   for j in (-1,1):
    det('Sham liner',j*.329,-.808,.762,.639,.178,.304,'f4efe5','Fabric')
   for j in range(5):
    det('Quilt hem',0,.83+j*.031,.906,1.394,.027,.025,'dedbd2' if j%2 else 'aaa59c','Fabric')
   det('Foot drape',0,.982,.281,1.41,.037,.589,'a9a69f','SmoothPlastic')
   for z in (.329,.48,.622,.78):det('Fold band',0,1.005,z,1.41,.022,.076,'e3dfd8','SmoothPlastic')
   for k in (-1,1):
    xx=k*.318
    det('Striped sham',xx,-.639,.754,.615,.206,.274,'e8e5df','SmoothPlastic')
    for stripe_offset,col in ((-.227,'55575a'),(-.144,'a8a7a2'),(.057,'c7c1b9'),(.172,'99948c')):
     det('Sham band',xx+stripe_offset,-.529,.768,.064,.025,.244,col,'SmoothPlastic')
    det('Sham piping',xx,-.638,1.028,.596,.165,.02,'f6f3ed','SmoothPlastic')
  if rich:
   for j in range(7 if idx else 0):
    det('Quilt channel',-.578+j*.193,.15,.834,.187,1.23,.036,accent,'SmoothPlastic')
   for j in range(2):
    det('Underbed storage',0,-.36+j*.742,.085,1.09,.703,.254,'83827c')
    det('Bin lid',0,-.36+j*.742,.34,1.117,.728,.046,'b2aaa0')
   for j in ([-1,1] if idx else []):
    det('Drape',j*.678,.36,.579,.047,1.139,.239,accent)
    color=([cloth,'d4b793'] if idx else ['efeae0','c9c7c1'])[int(j==1)]
    det('Accent cushion',j*.256,-.453,.805,.423,.178,.317,color)
    det('Cushion loft',j*.256,-.453,.828,.39,.204,.273,color)
    det('Piping',j*.256,-.453,1.117,.42,.035,.023,ivory)
  det('Fold',0,.62,(.896 if idx==0 else .87 if rich else .845),1.4,.19,.05,'d0c6ae' if idx else 'ebe6de','SmoothPlastic')
  for a in ((-.32,.32) if idx else ()):
   det('Pillow',a,-.7,.756,.599,.419,.154,white)
   det('Pillow top',a,-.7,.906,.548,.369,.039,white)
   det('Welt',a,-.7,.825,.609,.428,.021,ivory)
  # Frame dimensions, surface size and dresser width/height are from the housing table.
  d,df,*_=joinery(put,parts,o+u*complex(dx,dy),u*turn,h)
  d('Desk',0,0,.762,1.143,.5969,.06,'94663c','Wood')
  for end in (-.51,.51):d('Desk side',end,0,.06,.08,.55,.71,oak,'Wood')
  for z in (.213,.447):df('Desk shelf',.334,.016,z,.281,.496,.033,oak,'Wood')
  df('Pedestal side',.184,.016,.071,.035,.511,.502,oak,'Wood')
  if rich:
   for j in range(3):df('Shelf book',.334,-.035,.246+j*.049,.21,.334,.047,[cloth,ivory,sage][j])
  d('Drawer',0,-.06,.574,.94,.43,.15,oak,'Wood')
  for sideX in [-1,1]:
   df('Pull-out tray',sideX*.255,-.036,.733,.479,.524,.028,oak,'Wood')
   df('Tray lip',sideX*.255,-.31,.706,.48,.035,.05,'835737','Wood')
  df('Drawer pull',0,-.3,.64,.17,.04,.037,dark)
  d('Bedroom desk chair',0,-.57,.46,.47,.44,.077,oak,'Wood',cls='Seat',CanTouch=False)
  for a in (-.2,.2):
   for j in (-.75,-.4):d('Leg',a,j,.06,.05,.05,.399,oak,'Wood')
   d('Chair back',a,-.75,.538,.056,.05,.442,oak,'Wood')
  for j in (.7,.9):d('Slat',0,-.75,j,.45,.06,.095,oak,'Wood')
  if rich:
   # Lived-in study surface with a task light, stationery and a recessed keyboard.
   df('Lamp foot',-.399,.065,.823,.202,.176,.031,graphite,'Metal')
   df('Lamp stem',-.399,.065,.854,.033,.037,.391,bronze,'Metal')
   df('Lamp arm',-.346,.065,1.244,.145,.041,.033,bronze,'Metal')
   df('Lamp hood',-.282,.064,1.168,.14,.134,.091,graphite,'Metal')
   df('Lamp lens',-.282,.064,1.143,.113,.118,.027,'ffe6b0','Neon')
   df('Notebook',-.365,-.144,.826,.221,.169,.038,accent)
   df('Pencil',-.366,-.14,.868,.179,.018,.018,'d89c43')
   for row in range(4):df('Keys',0,.018-row*.036,.859,.367,.027,.016,'282f32')
   df('Laptop',0,-.045,.83,.46,.29,.03,'575958','Metal')
   df('Display',0,.1,.84,.455,.03,.28,dark)
   df('Wallpaper',0,.078,.858,.411,.018,.238,'5e96ac')
   for j in range(3):df('Textbook',.371,0,.825+j*.058,.24,.322,.053,[sage,ivory,'934937'][j])
  xx,yy,rot=[(.45,4.64,1j),(5.68,3.41,-1j),(12.59,4.22,-1j),(14.87,4.99,1)][idx]
  dr,face,*_=joinery(put,parts,o+u*complex(xx,yy),u*rot,h)
  dr('Dresser',0,0,.06,.762,.47,.99,oak,'Wood')
  for j in range(5):
   face('Drawer',0,-.245,.107+j*.18,.704,.04,.159,'aa7747','Wood')
   face('Pull',0,-.277,.17+j*.18,.145,.035,.025,dark)
  light([1.63,4.59,11.42,14.43][idx],3.82,3)
  F('Room plate',[1.68,4.4,11.6,14.32][idx],1.92,1.45,.23,.04,.26,bronze)
  parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Model letter',Properties={'Face':'Back','CanvasSize':[84,95]},Children=[dict(ClassName='TextLabel',Name='Letter',Properties=dict(Text='ABCD'[idx],TextScaled=True,TextColor3=[1,.92,.79],BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='GothamBold'))])]
  if rich:
   df('Cable outlet',-.273,.28,1.04,.1,.04,.146,white)
   face('Photo frame',.14,.02,1.052,.276,.05,.25,bronze)
   face('Sky',.14,-.012,1.084,.224,.023,.188,'94bcc6')
   face('Horizon',.14,-.028,1.084,.224,.018,.064,sage)
   det('Blanket edge',0,.821,.846,1.396,.034,.036,ivory)
  if rich and idx:
   art([.86,5.12,11.4,15.04][idx],2.098,1.34,1.12,1,['b87550','caac80',accent,'344c58'])
   F('Wall trim',[.86,5.12,11.4,15.04][idx],2.092,.067,1.45,.035,.16,white)
 _,_,_,_,picture,*_=joinery(put,parts,o+u*complex(6.175,4.14),u*-1j,h)
 picture(0,0,1.19,1.64,1,['d9b678','5d8d8e','334f57','cca169'])
 kitchen(p,F,u)
 finishing(put,parts,o,u,h,cloth,rich,side)
 # The tour and Housing's 4/2 furniture drawing show different settings.
 # Keep the furnished visit on 2/3. On 4–7 the long sofa backs the
 # kitchen, the single chair faces west and dining is at the window.
 if rich:
  dining=(7.916,2.85,1.274,.837,.784)
  coffee=(8.07,4.618,.681,1.126,.421)
  couch=9.395+4.556j
  easy_at=6.614+4.84j
  aim=1j
 else:
  dining=(7.537,5.043,1.145,1.063,.784)
  coffee=(7.388,3.698,1.161,.545,.421)
  couch=7.54+2.543j
  easy_at=9.343+3.956j
  aim=1
 _,_,_,_,_,long_seat,*_=joinery(put,parts,o+u*couch,u*aim,h)
 long_seat(0,0,3,'503939')
 _,_,_,_,_,easy,*_=joinery(put,parts,o+u*easy_at,(-1j if rich else 1j)*u,h)
 easy(0,0,1,'9f9282')
 _,decor,*_=joinery(put,parts,o+u*couch,u*aim,h)
 for j in range(7):
  decor('Striped pillow',.379+j*.059,.08,.555,.06,.21,.392,'ab4242' if j%2 else '853839','Fabric')
 # Keep a plant stand next to the sofa in each layout.
 cx,cy=(8.932,5.381) if rich else (6.482,3.519)
 F('Corner table',cx,cy,.527,.493,.471,.046,oak,'Wood')
 for a in (-1,1):
  for b in (-1,1):F('Corner leg',cx+a*.19,cy+b*.18,.079,.044,.044,.457,oak,'Wood')
 plant(cx+.051,cy+.02,.573,.124)
 F('Photo frame',cx-.149,cy-.146,.574,.147,.038,.198,ivory)
 F('Photo inset',cx-.149,cy-.175,.593,.119,.021,.141,'63818c')
 F('Window print',9.357,5.758,1.702,.295,.046,.246,ivory)
 F('Window inset',9.357,5.726,1.731,.241,.021,.187,'766656')
 F('Throw',easy_at.real,easy_at.imag,.563,.63,.42,.041,'e7e2d6','Fabric')
 # Upholstered seating sits on the wall-to-wall carpet rather than a loose rug.
 for x in (6.174,9.826):
  F('Dark cove base',x,3.95,.06,.063,3.87,.119,'51463f')
 F('Cove base',8,5.75,.06,3.71,.064,.116,'51463f')
 blind=u*complex(.669130606,.743144825)
 for j in range(18):
  F('Living blind',7.015+.115*j,5.675,.927,.122,.028,1.578,'e4e0d8',rot=[blind.real,0,blind.imag,0,1,0,-blind.imag,0,blind.real])
 for j in range(4):
  for k in range(4):
   F('Carpet square',6.628+j*.916,2.494+k*.921,.061,.915,.92,.019,['777677','818082','777878','8c8883'][(3*j+k)%4],'Fabric')
 for x,y,w,d,z in [dining,coffee]:
  p('Dining top' if z>.5 else 'Coffee table',x,y,z,w,d,.059,'c09462','Wood')
  F('Dark edge',x,y,z-.032,w+.012,d+.012,.033,'614331','Wood')
  for a in [-1,1]:
   for b in [-1,1]:
    p('Table leg',x+a*(w/2-.068),y+b*(d/2-.069),.061,.07,.07,z-.065,oak,'Wood')
   if z<.5:
    F('Lower rail',x,y+a*(d/2-.07),.134,w-.106,.056,.055,oak,'Wood')
    for j in range(4):F('Coffee slat',x-.164+.108*j,y+a*(d/2-.07),.184,.036,.044,.21,oak,'Wood')
 for a in [-1,1]:
  for b in [-1,1]:
   x=dining[0]+a*(dining[2]*.5+.267);y=dining[1]+b*.255
   # Aim across the tabletop and keep the seat clear of its edge.
   put('Dining seat',o+u*complex(x,y),h+.497,(.433,.064,.43),oak,'Wood',u*1j*a,cls='Seat',CanTouch=False)
   for dx in [-.174,.174]:
    for dy in [-.18,.18]:
     F('Chair stile',x+dx,y+dy,.07,.047,.042,.956 if a*dx>0 else .403,oak,'Wood')
   F('Chair crown',x+a*.177,y,.96,.071,.443,.088,oak,'Wood')
   for dy in [-.096,0,.096]:F('Dining slat',x+a*.177,y+dy,.523,.04,.044,.441,oak,'Wood')
 # Furnished Towers 4/2 tour, round placemat and fruit bowl.
 for z,d,t,col in [(.844,.413,.018,'d6b951'),(.862,.163,.025,'8b7551'),(.887,.208,.031,'796745'),(.918,.24,.027,'765737')]:
  F('Fruit dish',dining[0],dining[1],z+(t-d)/2,t,d,d,col,rot=[0,-u.real,u.imag,1,0,0,0,u.imag,u.real],Shape='Cylinder')
 for j,col in enumerate(['aabd51','e6a133','819448','e5a13e','8eab50']):
  F('Fruit',dining[0]+.067*math.cos(j*1.257),dining[1]+.067*math.sin(j*1.257),.927,.082,.082,.082,col,Shape='Ball')
 for j in range(9):F('Throw fringe',easy_at.real+(.302 if rich else -.302),easy_at.imag-.182+.046*j,.484,.022,.024,.082,'e8e2d5','Fabric')
 F('Blind valance',8,5.664,2.51,2.19,.124,.111,'dcd7c9')
 F('Window soffit',8,5.646,2.796,3.695,.354,.298,'eee9dc')
 F('Round frame',6.588,5.721,1.89,.044,.362,.362,'887150','Metal',rot=[u.imag,0,-u.real,0,1,0,u.real,0,u.imag],Shape='Cylinder')
 F('Round print',6.588,5.689,1.907,.022,.328,.328,'c4ad88','SmoothPlastic',rot=[u.imag,0,-u.real,0,1,0,u.real,0,u.imag],Shape='Cylinder')
 plant(coffee[0]-.179,coffee[1]+.102,.486,.078)
 for x,y in [(8.15,4.31),(8.23,4.325)]:
  F('Magazine',coffee[0]+x-8.07,coffee[1]+(y-4.618)*.363,.484+(x-8.15)*.28,.24,.276,.021,'b9d4d0' if x>8.2 else 'ebe2d0')
 for y,z in [(4.24,1.5),(5.12,1.94)]:
  F('Floating shelf',9.704,y,z,.248,.408,.042,white)
  plant(9.691,y,z+.043,.081)
 for y,z in [(4.31,1.86),(4.81,1.3)]:
  F('Maple frame',9.803,y,z,.045,.397,.506,oak,'Wood')
  for j,c in enumerate(['d1ac87','b7cac5','83adb9','cee0e1']):
   F('Landscape print',9.771,y,z+.024+j*.113,.021,.352,.115,c)
 for x in (7.34,8.69):F('Wall outlet',x,5.741,.32,.093,.028,.146,'eae7e1')
 for y in (3.28,4.98):
  for z,d,t,col,mat in [(3.041,.372,.056,'a9a7a3','Metal'),(3.016,.323,.03,'fff8df','Neon')]:
   F('Flush ceiling light',8,y,z+(t-d)/2,t,d,d,col,mat,Shape='Cylinder',rot=[0,-u.real,u.imag,1,0,0,0,u.imag,u.real])
 light(8,3.74,3);light(7,1,3)

def kitchen(p,F,u):
 def disc(name,x,y,z,d,t,col):
  F(name,x,y,z+(t-d)/2,t,d,d,col,"Metal",Shape="Cylinder",rot=[0,-u.real,u.imag,1,0,0,0,u.imag,u.real])
 for j in range(6):
  x=4.32+.539*j
  if j not in (2,5):
   p('Base cabinet',x,.406,.06,.529,.635,.692 if j in (3,4) else .85,oak,'Wood')
   if j in (3,4):F('Sink apron',x,.688,.75,.529,.051,.172,oak,'Wood')
   F('Shaker door',x,.73,.165,.49,.048,.526,'ab7644','Wood')
   F('Pull',x+.153,.768,.51,.027,.029,.14,'737578','Metal')
   F('Kitchen drawer',x,.73,.714,.49,.048,.162,oak,'Wood')
   F('Kitchen pull',x,.773,.781,.173,.038,.023,bronze,'Metal')
  p('Upper cupboard',x,.242,1.57,.531,.334,.843,wood,'Wood')
  F('Upper door',x,.427,1.596,.513,.04,.79,oak,'Wood')
  F('Panel',x,.453,1.67,.395,.023,.64,'b27c46','Wood')
  F('Pull',x+.19,.477,1.68,.026,.029,.15,'4b4b47','Metal')
 p('Backsplash',5.66,.104,.922,3.33,.04,.635,'d4d2c7','Marble')
 for x0,x1,y0,y1 in [(4.015,5.861,.079,.745),(6.601,7.305,.079,.745),(5.861,6.601,.079,.212),(5.861,6.601,.656,.745)]:
  p('Countertop',(x0+x1)/2,(y0+y1)/2,.922,x1-x0,y1-y0,.077,'575957','Granite')
 p('Oven',5.398,.427,.065,.55,.653,.925,white)
 F('Oven glass',5.398,.767,.25,.461,.044,.43,graphite,'Glass')
 F('Pull',5.398,.816,.779,.48,.055,.048,dark)
 for j in range(4):F('Oven knob',5.21+.128*j,.793,.877,.073,.076,.074,graphite,'Metal',Shape='Ball')
 F('Tea towel',5.39,.859,.501,.268,.037,.292,'dccba8','Fabric')
 for j in [0,1]:
  F('Woven stripe',5.39,.884,.544+j*.039,.27,.019,.023,sage)
 F('Cooktop',5.398,.427,1,.54,.598,.021,dark)
 for x in (-.12,.12):
  for y in (-.14,.14):
   diameter=.207 if x*y>0 else .161
   for j in range(5):
    disc('Burner ring',5.398+x,.42+y,1.021+j*.003,diameter-j*.031,.016,['a6aaa8','222326','626260','222326','393b3d'][j])
 for j in range(9):F('Hood vent',5.398+.042*(j-4),.652,1.516,.024,.016,.043,'444744','Metal')
 p('Hood',5.398,.363,1.482,.63,.571,.116,white,'Metal')
 p('Dishwasher',7.015,.43,.072,.53,.628,.825,'e6e4dd','Metal')
 F('Controls',7.015,.76,.738,.49,.045,.1,graphite)
 p('Bridge cabinet',7.812,.31,2.066,.843,.5,.347,oak,'Wood')
 F('Bridge door',7.812,.583,2.08,.805,.04,.31,'ab7644','Wood')
 F('Bridge handle',7.812,.624,2.125,.179,.038,.026,bronze,'Metal')
 p('Refrigerator',7.812,.51,.068,.863,.799,1.969,'e6e3dc','Metal')
 for z,h in ((.13,1.28),(1.44,.58)):
  F('Enamel door',7.812,.944,z,.864,.087,h,white,'Metal')
  F('Fridge handle',7.477,1.014,z+h-.498,.045,.064,.419,'d2d2cc','Metal')
 steel='b5bab9'
 for side in (-1,1):
  x=6.231+side*.18
  F('Sink bowl',x,.434,.773,.361,.444,.027,'808c90','Metal')
  disc('Drain flange',x,.434,.8,.098,.019,steel)
  disc('Drain',x,.434,.819,.061,.016,'384047')
  for dx in (-.166,.166):
   F('Basin wall',x+dx,.434,.79,.028,.444,.216,'919c9f','Metal')
   F('Sink rim',x+dx,.434,.999,.049,.46,.023,steel,'Metal')
  F('Basin wall',6.231,.434+side*.207,.79,.74,.03,.216,'959ea1','Metal')
  F('Sink rim',6.231,.434+side*.207,.999,.759,.053,.024,steel,'Metal')
  disc('Mixer base',6.231+side*.109,.164,1,.058,.067,steel)
  F('Mixer lever',6.231+side*.137,.164,1.067,.097,.036,.027,steel,'Metal')
 disc('Tap stem',6.231,.164,1,.047,.169,steel)
 for j in range(10):
  a=math.pi*(j+.5)/10
  c=math.cos(a);s=math.sin(a)
  F('Tap arch',6.231,.302-.138*c,1.146+.138*s,.055,.042,.042,steel,'Metal',Shape='Cylinder',rot=[-u.imag*s,u.imag*c,u.real,c,s,0,-u.real*s,u.real*c,-u.imag])
 disc('Aerator',6.231,.44,1.107,.052,.055,'69716e')

def frontage(put,parts,a,b):
 # Local depth is toward the courtyard in apartment coordinates.
 u=(a-b)/abs(a-b)
 center=(a+b)/2
 origin=center-u*8-u*5.9j
 side='N' if ((center-O)/U).real>0 else 'S'
 for f in range(1,7):suite(put,parts,origin,u,f,side)
 import tower_shell
 tower_shell.court_field(put,parts,a,b)

def interior(put,parts,fill,g,staircase):
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,O,U,0)
 from commons_geometry import Site
 lobby=Site(put,parts,O,U)
 cut=staircase(put,parts,location(23.25,15.65),U,7)
 for f in range(7):
  h=f*3.7
  if f:
   import tower_shell
   fill(tower_shell.floor(g,f).difference(cut),h,.23,'c2b9a8','Concrete',.19)
  a,s,l,_,_,lift=kit(put,parts,O,U,h)
  lift(0,15.76,f+1,7,'TOWER III')
  import arrival122
  arrival122.selector(put,parts,h,f)
  if f:
   a('Hall carpet',0,13,.011,53.8,4.76,.044,'626463','SmoothPlastic')
   for side in (-1,1):
    hall(put,parts,f,side)
    a('Landing return',side*26.99,13.0,0,.17,5.8,3.46,ivory)
    a('Wall',side*8,10.11,0,4.25,.17,3.46,ivory)
    a('Corridor end',side*9.68,10.59,0,.17,1.02,3.46,ivory)
    a('Wall',side*26.35,10.63,0,.96,.14,3.46,ivory)
    s('4 / 2   MODEL    '+('N' if side==1 else 'S'),side*7.2,10.24,1.56,3.21,True)
    for j in (4,10,16,22):l(side*j,13)
   a('Core',0,10.16,0,12,.23,3.45,'ac805d','Wood')
   s('FLOOR   '+str(f+1)+'     /     MODEL APARTMENTS',0,10.32,1.69,4.95,True)

   for x,y,w,d in ((23.15,18.5,.12,6),(27,18.5,.12,6),(25,21.37,4,.14)):
    a('Stair enclosure',x,y,0,w,d,3.46,ivory)
   s('STAIRS',24.88,15.45,2.64,2.48)
  l(0,13)
 # Reception and cross corridors leading to mapped side entrances.
 for x in [-19,-13,-6,0,6,13,19]:
  for y in [8,18,23]:
   if abs(x)>10 and y==8:continue
   light(x,y,3.27)
 for side in (-1,1):
  p('Lobby return',side*10.45,8.42,.13,.21,7.53,3.35,ivory)
  p('Hall partition',side*15.37,11.15,.131,10.14,.17,3.32,ivory)
  hall(put,parts,0,side)
  p('Cove',side*2.47,15.62,.15,1.92,.4,3.28,'675142','Wood')
  for j in range(6):F('Lift fins',side*(1.65+.29*j),15.357,.15,.09,.12,3.22,oak,'Wood')
  F('Wall sconce',side*2.69,15.24,1.42,.12,.11,.7,'ffefc9','Neon')
  if side>0:
   F('Lounge plaque',6.69,15.55,1.59,1.41,.093,.337,'43413d','Metal')
   lobby.label('Lounge name','LOUNGE',6.69,15.484,1.692,1.057,.143,'f3e4bd',face='Back')
  for y in [5.75,8.78]:
   p('Timber pier',side*4.7,y,.14,.59,.59,3.33,'966441','Wood')
   p('Base trim',side*4.7,y,.14,.72,.72,.26,graphite)
 p('Desk',-6.86,9.33,.15,4.42,.79,1.034,wood,'Wood')
 for j in range(16):F('Oak batten',-8.9+j*.273,8.9,.23,.133,.097,.883,'cd9a63','Wood')
 p('Desk top',-6.86,9.33,1.18,4.66,.96,.094,cream,'Marble')
 F('Monitor',-7.98,9.32,1.41,.78,.1,.46,dark)
 lobby.label('Lobby lettering','TOWER III',-6.86,10.486,2.178,2.413,.396,'f0dfb2',face='Back')
 lobby.label('Reception lettering','R E C E P T I O N',-6.86,10.486,1.929,1.839,.129,'eee6d3',face='Back')
 F('Brass inlay',-6.86,10.493,1.805,2.29,.027,.022,'bfa876','Metal')
 p('Feature wall',-6.86,10.61,.14,4.88,.19,3.28,'55554b')
 for x in [-2,2]:
  p('Runner border',x,7,.157,.105,13.2,.027,'c49a52','Marble')
 p('Runner',0,7,.15,3.89,13.2,.026,'ece2d3','Marble')
 p('Mat',0,1.26,.18,3.22,1.86,.03,'383d3b','SmoothPlastic')
 sofa(7.71,7.46,3,'374b50')
 # The Towers' actual mail pickup is at West Plaza, separate from this desk.
 for x in (-8.89,-4.9):
  p('Reception casework',x,10.38,.15,.79,.32,2.05,oak,'Wood')
  for k in range(3):
   F('Shelf recess',x,10.193,.29+.602*k,.666,.06,.516,graphite)
   for j in range(5):
    tone=('63736b','b7a483','cfb385','465c63','bd885b')[(j+k)%5]
    F('Binder',x-.25+j*.106,10.14,.31+.602*k,.089,.16,.39,tone)
    F('Spine label',x-.25+j*.106,10.054,.484+.602*k,.062,.017,.093,ivory)
 F('Mail plaque',-5.922,9.065,1.283,.832,.086,.24,'454543','Metal')
 lobby.label('Mail direction','MAIL PICKUP\nWEST PLAZA',-5.922,9.009,1.326,.713,.154,'f9eed2',face='Back')
 F('Monitor foot',-7.98,9.32,1.279,.406,.271,.026,graphite)
 F('Monitor neck',-7.98,9.32,1.298,.124,.061,.24,graphite)
 F('Keyboard',-7.98,9.665,1.278,.48,.158,.033,graphite)
 F('Desk mouse',-7.62,9.65,1.28,.091,.126,.04,dark)
 F('Display bezel',-7.98,9.257,1.449,.709,.034,.369,'2b3c40')
 F('Desk pad',-6.73,9.21,1.28,.97,.51,.024,'356463')
 for j in range(3):
  F('Visitor guide',-6.83,9.19,1.306+.032*j,.323,.337,.031,['c7ad77',ivory,teal][j])
 arrival122.lobby_finish(lobby)
 for side in [-1,1]:
  for z in [.25,.38,2.83]:
   F('Wall reveal',side*10.309,8.44,z,.033,7.41,.038,'957654','Wood')
 p('Atrium soffit',0,8.32,3.07,7.6,7.64,.22,'c7a984','Wood')
 for j in range(11):
  p('Coffer',-3.5+j*.7,8.32,3.025,.087,7.53,.24,'846248','Wood')
 for x in [-2.1,0,2.1]:
  F('Drop',x,7.21,2.63,.033,.032,.56,bronze)
  lobby.cylinder('Canopy rose',x,7.21,2.966,.186,.085,bronze)
  lobby.cylinder('Brass socket',x,7.21,2.731,.091,.081,'aa894e')
  F('Pendant',x,7.21,2.397,.353,.353,.353,'ffefce','Neon',Shape='Ball')
  parts[-1]['Children']=[dict(ClassName='PointLight',Name='Diffuser',Properties=dict(Brightness=.538,Range=14,Color=[1,.934,.859]))]
 p('Stair wall',25,21.15,.14,4,.18,3.31,ivory)
 sign('STAIRS',25,15.25,2.67,2.8)
 # The lift already has a floor panel. Keep its sightline clear.
 # Rear door spine. Lateral corridors terminate inside existing side wings.
 p('Rear corridor',3,21.6,.14,.15,9,3.32,cream)
 p('Rear corridor',-3,23.36,.14,.15,6.59,3.32,cream)
 import tower_halls
 tower_halls.passage(put,parts)
 for i in range(-4,5):
  light(i*6,13,3.26) if abs(i)>1 else None

def shed_awning(F,u,x,z,w):
 # Local +Z runs out from the facade. Pitch the fabric down toward the hem.
 c=1/math.hypot(1,.63)
 s=.63*c
 rot=[u.real,u.imag*s,u.imag*c,0,c,-s,-u.imag,u.real*s,u.real*c]
 F('Awning',x,-1.02,z+1.38,w,1.24/c,.082,'098d80','Metal',rot=rot)
 for j in range(-3,4):
  F('Awning seam',x+j*(w-.06)/6,-1.02,z+1.424,.022,1.24/c,.018,'38aa98','Metal',rot=rot)
 F('Hem',x,-1.64,z+.79,w,.076,.24,'08756d','Metal')
 for side in (-1,1):
  F('Awning arm',x+side*(w/2-.08),-1.015,z+.86,.042,1.25,.047,'154f49','Metal')

def courtyard(put,parts):
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,O,U,0)
 # One continuous courtyard skin. Avoid overlaying the generic tower windows.
 F('Recessed entry bay',0,-.23,3.65,9.72,.16,22.5,'806e60','Concrete')
 F('Tower coping',0,-.27,26.16,9.98,.75,.23,ivory,'Concrete')
 F('Tower green fascia',0,-.41,26.39,9.84,.89,.57,'138275','Metal')
 F('Tower roof lip',0,-.42,26.96,10.12,.97,.086,'69b3a6','Metal')
 F('Central reveal',0,-.341,3.71,4.54,.094,20.41,'f2eee4','Concrete')
 for side in (-1,1):
  F('Pilaster shadow',side*2.42,-.385,3.69,.21,.226,20.64,'655644','Concrete')
  F('Outer trim',side*4.76,-.306,3.69,.19,.26,22.4,ivory,'Concrete')
 for floor in range(1,7):
  z=3.7*floor+1.05
  F('Courtyard slot',0,-.413,z,4.41,.078,1.72 if floor<6 else 1.29,'223540','Glass')
  for dx in (-1.1,0,1.1):F('Courtyard mullion',dx,-.462,z,.038,.041,1.72 if floor<6 else 1.29,'596971','Metal')
  F('Courtyard sill',0,-.474,z-.103,4.58,.225,.106,ivory)
 for j in range(23):
  dx=(j-11)*.192
  F('Arched transom',dx,-.414,24.53,.195,.078,.047+.52*math.sqrt(1-(dx/2.216)**2),'223540','Glass')
 for radius,depth,col in ((.92,.37,'f4eed9'),(.73,.44,'dfd6c2')):
  put('Tower medallion',location(0,-depth),25.65,(.087,radius,radius),col,'Concrete',U*1j,Shape='Cylinder',CanCollide=False)
 # Braces above the projecting canopy, modelled between the two pin centres.
 for side in (-1,1):
  dx=side*3.3
  length=math.hypot(5.43,2.64)
  v=5.43/length
  t=2.64/length
  put('Canopy stay',location(dx,-1.78),10.24,(.054,length,.054),'acb7ab','Metal',U,rot=[U.real,-U.imag*t,U.imag*v,0,v,t,-U.imag,-U.real*t,U.real*v],CanCollide=False)
  F('Stay plate',dx,-.437,12.84,.26,.19,.28,'a4aaa3','Metal')
 p('Suspended roof',0,-1.82,7.28,9.56,3.27,.218,'488a7d','Metal')
 for k in range(-15,16):F('Roof rib',k*.303,-1.82,7.50,.03,3.26,.048,'77a697','Metal')
 F('Drip edge',0,-3.46,7.18,9.68,.116,.32,'29645a','Metal')
 for x in (-4,4):
  p('Lantern',x,-.43,2.32,.32,.29,.7,'ffdfa0','Neon')
  p('Frame',x,-.43,3.02,.36,.35,.104,bronze,'Metal')
  p('Frame',x,-.43,2.23,.36,.35,.104,bronze,'Metal')
 # Overhead lighting under the covered entry
 light(0,-1.72,3.14)

def amenities(put,parts,f,side):
 # Ground-floor rear corridor remains continuous. No door stands in the stair path.
 h=f*3.7
 y=15.47 if f else 15.67
 x=12 if side==1 else (-22 if f else -20.75)
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,location(x,y),U,h)
 lab=f==1 and side==1
 label='STUDY' if side==1 else 'LAUNDRY'
 p('Amenity floor',0,3.21,.151 if not f else .01,8,6.42,.038,'bba78e' if side==1 else 'c6c7bd','WoodPlanks' if side==1 else 'Marble')
 for end in [-1,1]:
  p('Return',end*4,3.2,0,.16,6.4,3.46,ivory)
  F('Base',end*3.904,3.2,.08,.04,6.4,.16,bronze)
 p('Rear wall',0,6.4,0,8,.16,3.46,'e2d9c7' if lab else '637572' if side==1 else 'b7c4c5')
 frame(0,0,2)
 sign('233   /   HONORS LAB' if lab else label+'   /   '+str(f+1),0,-.147,2.61,3.07)
 sign('HALL',0,.15,2.6,1.92,True)
 if not lab:
  for j in [-2,2]:
   for k in [1.5,4.7]: light(j,k,3.18)
 if side==1:
  if not lab:
   from commons_geometry import Site
   from union_dining import chair as study_chair
   study=Site(put,parts,location(x,y),U,h)
   # Same two desk locations and central route. Keep table heights relative
   # to the room's floor and use both sides for small study groups.
   for j in [-2.25,2.25]:
    study.box('Study table',j,3.12,.754,2.38,.871,.064,'c7a679','Wood',solid=True)
    study.box('Study edge',j,3.12,.722,2.374,.868,.037,'544130','Wood')
    for dx in (-1,1):
     study.box('Study leg',j+.998*dx,3.12,.101,.081,.398,.629,'595b59','Metal')
     study.box('Study glide',j+.998*dx,3.12,.051,.136,.807,.063,'414343','Metal')
     for d in (-1,1):
      study_chair(study,j+dx*.578,3.12+d*.867,-d,'495657','Study chair')
    F('Notebook',j,3.14,.82,.4,.29,.047,blue if j<0 else sage)
    F('Paper',j,3.14,.873,.36,.26,.021,white)
    F('Pen',j+.32,3.18,.826,.023,.186,.023,graphite)
    p('Desk socket',j+.86,3.13,.81,.24,.16,.028,dark)
   p('Board frame',0,6.29,.88,4.42,.098,1.83,bronze,'Metal')
   F('Dry erase',0,6.22,.94,4.31,.056,1.71,white)
   F('Marker tray',0,6.14,.91,4.28,.19,.04,bronze,'Metal')
   for j,c in enumerate([dark,blue,sage]):F('Marker',.23*j,6.13,.958,.152,.03,.033,c)
   for j in range(5):F('Calendar rule',-1.81+.52*j,6.18,1.39,.018,.02,1.01,'788689')
   for j in range(4):F('Calendar rule',-.77,6.18,1.39+j*.335,2.1,.021,.018,'788689')
   for j in [-3,3]:plant(j,5.5,.052,.35)
  else:
   # BHC IMG_2668. Keep a clear route along the room centreline.
   for row in range(8):
    for col in range(10):
     F('Lab carpet',-3.51+.78*col,.4+.78*row,.03,.779,.779,.026,('948576','9a8e80','928779','897e73')[(row*3+col+row*col)%4],'Fabric')
   honors_lab124.ceiling(F,parts)
   honors_lab124.lettering(put,parts,location(x,y),U,h)
   honors_lab124.furnishings(F,parts)
   for xx,yy,direction,n,col in [(-1.38,4.71,1,2,'d8cfc1'),(-3.38,3.97,-1,1,'29282b'),(-3.38,2.58,-1,1,'29282b')]:
    seat,trim,*_=joinery(put,parts,location(x+xx,y+yy),direction*1j*U,h)
    honors_lab124.upholstery(trim,parts,n,col)
    seat('Lab plinth',0,0,.06,n*.8+.19,.87,.16,graphite)
    for end in (-1,1):seat('Leather arm',end*(n*.4+.067),0,.19,.143,.91,.49,col,'SmoothPlastic')
    for k in range(n):
     a=(k-(n-1)/2)*.8
     seat('Leather cushion',a,.117,.222,.789,.66,.224,col,'SmoothPlastic',cls='Seat')
     seat('Leather back',a,-.316,.21,.79,.202,.69,col,'SmoothPlastic')
     trim('Piping',a,.446,.41,.76,.02,.022,'b4a999' if n==2 else '474447')
   plant(-3.54,5.84,.06,.19)
   for k in range(8):F('Snake plant',-3.54+.13*math.cos(k*2.4),5.84+.12*math.sin(k*2.4),.27,.064,.056,.59+.29*math.sin(k),'465839')
   p('Rolling table',-2.75,5.96,.75,.77,.46,.052,oak,'Wood')
   for k in (-1,1):
    F('White leg',-2.75+.29*k,5.96,.085,.045,.045,.67,white,'Metal')
    F('T foot',-2.75+.29*k,5.96,.059,.054,.412,.044,white,'Metal')
   # Original abstract star field in the palette of the photographed canvas.
   F('Lab canvas',-1.64,6.26,1.37,2.35,.064,1.18,'19243b')
   honors_lab124.stars(parts)
   # IMG_2668 shows the computer row under the lettering, perpendicular
   # to the canvas wall. Reuse the original fittings in the desk's frame.
   desk_axis=-1j*U
   desk_origin=location(x-2.383,y+6.564)
   p,F,*_=joinery(put,parts,desk_origin,desk_axis,h)
   shared125.lamp(F)
   p('Lab bench',2.04,5.8,.739,3.51,.926,.073,'575653')
   for j in (.39,3.7):p('Support',j,5.8,.059,.073,.85,.68,graphite,'Metal')
   for j in (1.2,2.86):
    p('Task chair',j,4.93,.422,.53,.515,.104,'26272b','Fabric',cls='Seat')
    F('Task back',j,4.694,.495,.506,.09,.562,'26272b','Fabric')
    F('Chair post',j,4.93,.107,.06,.06,.32,graphite,'Metal')
    shared125.chair(F,parts,j,desk_axis)
    _,F,*_=joinery(put,parts,desk_origin+desk_axis*2.68j,desk_axis,h)
    silver=j>2
    body='c6c9cb' if silver else graphite
    F('Lab foot',j,3.36,.815,.32,.18,.025,body,'Metal')
    F('Lab stem',j,3.40,.84,.096,.047,.235,body,'Metal')
    F('Lab desktop',j,3.36,.974,.663,.058,.418,body,'Metal')
    F('Display bezel',j,3.325,1.02,.652,.016,.365,'151820')
    F('Display glass',j,3.308,1.033,.624,.016,.337,'24445a' if silver else '24405e','Neon')
    F('App window',j-.055,3.291,1.09,.396,.016,.215,'c6d0d7')
    F('Sidebar',j-.213,3.274,1.09,.08,.016,.215,'819dac')
    for k in range(4):
     F('Document line',j-.03,3.274,1.129+.036*k,.21-.013*k,.016,.016,'647482')
    F('Keyboard',j,2.86,.814,.438,.149,.019,body)
    for k in range(5):F('Key row',j,2.805+.027*k,.834,.421,.018,.016,dark if silver else '565b61')
    F('Mouse',j+.34,2.871,.814,.069,.115,.035,body)
    if not silver:
     F('Workstation',j-.57,3.22,.813,.195,.399,.406,graphite)
     F('Vent',j-.57,3.015,.89,.159,.015,.23,dark)
    _,F,*_=joinery(put,parts,desk_origin,desk_axis,h)
   p,F,*_=joinery(put,parts,location(x,y),U,h)
   # Place the copier outside the clear central aisle.
   p('Lab copier',2.97,1.65,.036,.711,.737,1.062,'d8d8d2')
   for k in range(3):
    F('Paper drawer',2.97,1.27,.091+.193*k,.675,.042,.18,'ebeae5')
    F('Recess',2.97,1.243,.204+.193*k,.274,.015,.042,graphite)
   F('Output bay',2.97,1.263,.718,.58,.056,.17,graphite)
   F('Printout',2.97,1.21,.729,.294,.204,.016,white)
   F('Scanner glass',2.97,1.65,1.099,.66,.68,.027,dark)
   F('Scanner lid',2.97,1.65,1.126,.686,.718,.076,'e4e4df')
   F('Copier controls',3.14,1.234,.954,.276,.115,.108,graphite)
   F('Control display',3.14,1.17,.97,.181,.019,.067,'6298ab','Neon')


 else:
  shared125.laundry(p,F,f)
  # Front loading machines, drum rings facing the hall.
  for j in range(6):
   a=(j-2.5)*1.06
   p('Washer' if j<3 else 'Dryer',a,5.7,.219,.966,1,1.241,'d3d7d6','Metal')
   F('Panel',a,5.17,1.14,.92,.09,.27,graphite)
   F('Readout',a+.19,5.11,1.2,.27,.04,.104,'82c5bb','Neon')
   for depth,width,c in [(5.16,.761,'909b9c'),(5.105,.63,'263b45'),(5.064,.471,'50616a')]:
    v=U*1j
    put('Drum',location(x+a,y+depth),h+.714,(.13,width,width),c,'Metal',v,Shape='Cylinder',CanCollide=False)
   F('Grip',a+.35,5.04,.62,.052,.069,.21,cream)
  for j,word in [(-1.6,'WASH'),(1.6,'DRY')]:sign(word,j,6.28,1.96,2.15)
  for end in [-1,1]:
   p('Folding counter',end*3.38,2.44,.95,.96,3.77,.095,cream,'Marble')
   for k in [1,3.9]:p('Support',end*3.38,k,.12,.79,.087,.84,graphite,'Metal')
   for j,c in enumerate([white,blue,white,sage]):
    F('Folded linen',end*3.38,3.6,1.046+.091*j,.56,.8,.09,c,'Fabric')
   for j in range(2):
    F('Laundry soap',end*3.48,1.2+.3*j,1.046,.18,.25,.31,[teal,'c78749'][j])
    F('Cap',end*3.48,1.2+.3*j,1.356,.087,.093,.046,ivory)

def hall(put,parts,f,side):
 h=f*3.7
 p,F,_,_,art,*_=joinery(put,parts,O,U,h)
 start,end,y=(1.675,23.365,15.47) if f else (2.825,22.075,15.67)
 spans=[(start,end)]
 if side<0 or 1<=f<=5:
  amenities(put,parts,f,side)
  opening=12 if side>0 else (22 if f else 20.75)
  spans=[(start,opening-1),(opening+1,end)]
 if f==0 and side<0:spans=[(start,3.63),(6.24,19.75),(21.75,end)]
 for a,b in spans:
  x=side*(a+b)*.5
  p('Hall panel',x,y,0,b-a,.16,3.46,ivory)
  F('Hand rail',x,y-.126,.91,b-a,.098,.12,oak,'Wood')
  F('Stripe',x,y-.105,.07,b-a,.08,.19,bronze)
 if f:
  for x in [6,18.5]:art(side*x,y-.117,1.31,1.94,-1,['476964','b48453','dbbd83','485057'])

def finishing(put,parts,o,u,h,cloth,rich,side):
 # Wardrobes in the two inside bedrooms, at the window wall in the 4/2 drawing.
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,o,u,h)
 for cx in (3.878,12.122):
  for dx in (-.7813,.7813):
   F('Closet cheek',cx+dx,5.49,.061,.064,.66,2.718,ivory)
  F('Closet header',cx,5.49,2.7778,1.628,.69,.321,ivory)
  F('Wire shelf',cx,5.48,1.7484,1.4986,.54,.039,white)
  F('Rod',cx,5.475,1.641,1.495,.042,.042,'999d9c','Metal')
  for dx in (-.69,0,.69):
   F('Shelf cleat',cx+dx,5.728,1.521,.038,.044,.2274,white)
   F('Shelf support',cx+dx,5.48,1.714,.038,.54,.0344,white)
   F('Rod clip',cx+dx,5.475,1.629,.038,.061,.085,white)
  for j in range(4):
   x=cx+.255-j*.148
   F('Hanger',x,5.474,1.486,.034,.402,.17,wood,'Wood')
   F('Hanging clothes',x,5.474,.917,.12,.486,.623,[cloth,sage,ivory,blue][j])
  F('Storage box',cx+.176,5.456,.08,.61,.48,.37,'526064')
  F('Lid',cx+.176,5.456,.45,.632,.5,.064,'848983')
 for x in [1.79,5.18,8,10.82,14.21]:
  F('Stone stool',x,5.704,.817,2.39 if x==8 else 1.52,.267,.087,ivory)
  if rich and x!=8:
   for j in range(8):
    F('Blind',x,5.72,2.48-.038*j,1.98 if x==8 else 1.26,.064,.027,'efeae1')
   F('Shade pull',x+.38,5.634,1.61,.017,.017,.851,white)
 for x in [1.68,4.4,11.6,14.32]:
  # Raised wood door trims and floor transitions.
  F('Skirting',x,1.897,.061,.33,.052,.13,white)
 for x in [2.45,3.625,12.375,13.55]:
  F('Threshold',x,2,.072,1.11,.162,.021,'bd965f','Wood')
 if rich:
  for x in (2.36,13.64):
   F('Soap dispenser',x,.31,.965,.12,.124,.18,teal,'Glass')
   F('Pump',x,.31,1.146,.074,.055,.044,bronze,'Metal')
  # Shared kitchen, countertop appliances kept clear of the sink and range.
  F('Microwave',4.521,.373,1.001,.712,.49,.431,'e1ded4','Metal')
  F('Microwave glass',4.455,.626,1.065,.464,.046,.292,graphite,'Glass')
  F('Touchpad',4.769,.632,1.067,.114,.029,.293,'535756')
  F('Display',4.769,.655,1.302,.094,.023,.04,'7abaaf','Neon')
  for z in [1.11,1.17,1.23]:
   for x in [4.74,4.793]:F('Key',x,.659,z,.035,.025,.032,white)
  for i in range(3):
   F('Canister',6.83+i*.158,.224,1.009,.141,.146,.213+i*.05,ivory)
   F('Bamboo lid',6.83+i*.158,.224,1.222+i*.05,.145,.15,.038,oak,'Wood')
  for i in range(3):
   F('Note',7.704+i*.17,.993,1.72-i*.096,.149,.025,.168,['eed680','b4d3c7','e8b19a'][i])
   F('Magnet',7.704+i*.17,1.014,1.848-i*.096,.05,.027,.045,graphite)
