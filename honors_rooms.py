"""Burnett interior registered to the 2009 symposium program p.18.
Use the 2025-30 strategic plan for current uses. See references/honors-rooms.json.
Metres east/north above the finished floor. Office fronts mark private space.
"""
from commons_geometry import Site,polar,xy
from math import pi
from union_space import broadleaf
from union_dining import chair as seminar_chair

cream='ede9e2'; wood='96643e'; dark='353638';trim='68513e'
metal='767977';gold='ceaa64';maple='d1aa7e'
left=-214.22
bay=7.765
end=left+6*bay
front=31.917
return_y=33.64

def wall(s,a,b,tone=cream):
 v=b-a
 t=s.child(*xy((a+b)/2),v)
 t.box('Honors partition',0,0,0,abs(v)+.021,.146,3.821,tone,solid=True)
 t.box('Rubber base',0,0,.023,abs(v)+.024,.172,.134,'372d28')
 t.box('Wall head',0,0,3.456,abs(v)+.026,.174,.069,'c1b8aa')

def portal(s,x,y,w,axis=1):
 t=s.child(x,y,axis)
 t.box('Door head',0,0,2.452,w+.09,.156,1.374,cream,solid=True)
 for k in (-1,1):
  t.box('Oak jamb',k*w/2,0,0,.089,.212,2.479,trim,'Wood')
 t.box('Oak lintel',0,0,2.392,w+.094,.218,.094,trim,'Wood')
 t.box('Saddle',0,0,.003,w,.182,.019,'a89e88','Metal')

def plaque(t,x,y,title,w=.78,z=1.388,h=.326):
 t.box('Room plaque',x,y,z,w,.058,h,'353434','Metal')
 t.box('Brass key',x-w*.44,y-.038,z+.022,.034,.019,h-.044,gold,'Metal')
 t.label('Room name',title,x+.027,y-.054,z+.061,w-.137,h-.122,'f8efd7',face='Back')

def closed(t,x,y,name=None):
 t.box('Office frame',x,y,.014,1.282,.089,2.39,trim,'Wood')
 t.box('Office door',x,y-.053,.033,1.116,.045,2.296,wood,'Wood')
 t.box('Vision frame',x+.291,y-.086,1.084,.276,.043,.984,trim,'Wood')
 t.box('Vision panel',x+.291,y-.11,1.121,.22,.026,.903,'495553','Glass')
 t.box('Kick plate',x,y-.086,.052,1.081,.02,.202,'918b78','Metal')
 t.box('Lockset',x+.442,y-.082,.898,.104,.059,.293,metal,'Metal')
 t.box('Handle',x+.376,y-.141,1.016,.203,.087,.036,'b4b4ad','Metal')
 if name:plaque(t,x-.998,y-.022,name,.657)

def light(s,x,y,axis=1,lit=True):
 t=s.child(x,y,axis)
 t.box('Troffer',0,0,3.502,1.432,.646,.098,'bdbbb2','Metal')
 o=t.box('Diffuser',0,0,3.489,1.349,.561,.021,'fff6e6','Neon')
 for k in (-.471,-.235,0,.235,.471):
  t.box('Eggcrate',k,0,3.478,.022,.561,.021,'c7c9c7','Metal')
 if lit:o['Children']=[dict(ClassName='PointLight',Name='Interior fill',Properties=dict(Range=19,Brightness=.86,Color=[1,.962,.898]))]

def board(t,x,y,w=3.16):
 t.box('Whiteboard surround',x,y,.849,w,.063,1.396,metal,'Metal')
 t.box('Dry erase',x,y-.042,.89,w-.076,.028,1.318,'f7f7f7','SmoothPlastic')
 t.box('Marker tray',x,y-.089,.833,w,.151,.041,metal,'Metal')
 for j,c in enumerate(('3f6379','9f463e','2f3638')):
  t.box('Marker',x-.199+j*.153,y-.116,.877,.127,.022,.022,c)

def desk(t,x,y,w,d=.641,col=maple):
 t.box('Seminar top',x,y,.728,w,d,.048,col,'Wood',solid=True)
 t.box('Table edge',x,y,.698,w-.012,d-.012,.031,dark)
 for f in [-1,1]:
  a=x+f*(w/2-.135)
  t.box('T leg',a,y,.064,.073,.103,.64,'595956','Metal')
  t.box('Glide',a,y,.025,.081,d-.049,.061,'484948','Metal')

def multimedia(t,n):
 # UCF 25095001 p.1. The front wall is beside the recessed entrance.
 # Mirror the equipment for paired entries. Five six-place clusters retain
 # the faculty guide capacity while leaving the entrance and middle clear.
 d=-1 if n%2 else 1
 for x,y in [(-1.888,3.337),(1.888,3.337),(-1.888,5.846),(1.888,5.846),(-d*1.888,8.21)]:
  for k in (-1,1):
   u=t.child(x,y+k*.308)
   u.box('Seminar top',0,0,.729,1.714,.608,.031,'898888','SmoothPlastic',solid=True)
   u.box('Laminate edge',0,0,.701,1.731,.614,.032,'2a2929')
   for a in (-1,1):
    u.box('Folding leg',a*.726,0,.071,.054,.067,.638,dark,'Metal')
    u.box('T foot',a*.726,0,.034,.058,.531,.057,dark,'Metal')
    task_seat(t,x+a*.414,y+k*.908,-k,'Honors classroom seat')
   task_seat(t,x+1.168*k,y,1j*k,'Honors classroom seat')
 # Narrow wood chair rail, framed art, rear writing surface and low base.
 for k in (-1,1):
  u=t.child(3.773*k,5.594,-1j*k)
  u.box('Chair rail',0,0,.847,7.528,.063,.139,'b46627','Wood')
  if k==d:
   board(u,-k*1.711,-.077,3.051)
  else:
   for j in range(3):
    x=-2.491+j*2.276
    u.box('Art frame',x,-.041,1.494,.781,.061,.639,'82512e','Wood')
    u.box('Mat',x,-.082,1.527,.709,.024,.568,'f4efe4')
    u.box('Campus print',x,-.104,1.646,.453,.019,.329,['9badb1','c7aa80','b0a897','89999c'][j])
    for a in (-1,0,1):
     u.box('Print detail',x+a*.118,-.118,1.672,.102,.015,.082+.052*((a+j)%3),['797758','985f46','595859'][a+1])
 v=t.child(-d*1.286,.132,-1)
 for k in (-1,1):board(v,k*1.214,0,1.894)
 # The wheeled display parks against the short return by the entry.
 cart=t.child(d*2.674,2.046,polar(d*.167))
 cart.box('Mobile display',0,0,1.031,1.52,.094,.94,'242528',solid=True)
 cart.box('AV glass',0,.061,1.074,1.433,.031,.854,'242327','Glass',Reflectance=.081)
 cart.box('Camera',0,.048,1.967,.176,.062,.077,dark)
 cart.box('Cart shelf',0,0,.796,1.186,.413,.046,dark,'Metal')
 for k in (-1,1):
  cart.box('Screen support',k*.421,0,.098,.066,.061,1.076,dark,'Metal')
  cart.box('Cart base',k*.421,0,.091,.074,.63,.064,dark,'Metal')
  for j in (-1,1):cart.ball('Wheel',k*.421,j*.265,.069,.081,.099,.098,dark,'SmoothPlastic')
 lectern=t.child(-d*2.741,1.274)
 lectern.box('Lectern',0,0,.024,1.454,.612,.857,'50362a','Wood',solid=True)
 lectern.box('Lectern top',0,0,.868,1.568,.743,.063,'372922','Wood')
 lectern.box('Monitor foot',0,0,.935,.36,.262,.036,dark)
 lectern.box('Display post',0,0,.965,.071,.081,.172,dark)
 lectern.box('Console',0,.031,1.074,.537,.072,.32,'222322')
 # The classroom photo shows a draped flag beside the lectern.
 f=t.child(-d*3.489,.509,polar(-d*.32))
 f.cylinder('Pole',0,0,.052,.031,2.581,'ac8c51')
 f.ball('Finial',0,0,2.641,.074,.076,.088,gold,'Metal')
 for i in range(13):
  a=i*.026
  f.rod('Flag fold',(d*a,.022*(i%2),2.461-a*.28),(d*(a+.032),.031*(i%2),1.162+a*.241),
        .034,'a52f39' if i%2==0 else 'eee5d7','SmoothPlastic',False,.032)
 f.box('Canton',d*.072,.046,1.982,.173,.048,.481,'353955','SmoothPlastic')
 for i in range(4):
  f.box('Embroidery',d*.082,.076,2.047+i*.097,.103,.016,.015,'e1ded3')
 t.box('Projector bracket',0,5.751,3.336,.087,.082,.441,metal,'Metal')
 t.box('Projector',0,5.751,3.187,.454,.332,.171,'dfdfdc','SmoothPlastic')
 t.rod('Lens',(.095,5.589,3.263),(.095,5.537,3.263),.086,dark)

def classroom_entry(t,a,d,n):
 # At 1:06 the tiled return extends into the reveal, with the leaf
 # swung back inside the room. The dispenser sits clear of the opening.
 v=t.child(a,0,1j*d)
 v.box('Classroom return',d*.155,0,.021,.381,.174,2.471,'dcd6ca',solid=True)
 v.box('Frame stop',d*.359,0,.023,.055,.216,2.305,'5c4939','Wood')
 v.box('Frame stop',d*.967,0,2.282,1.242,.212,.116,'5c4939','Wood')
 v.box('Door infill',d*.968,0,2.383,1.244,.162,.091,'dcd6ca')
 plaque(v,d*.161,-.109,str(n),.281,1.413,.19)
 leaf=t.child(a-.088*d,1.564,polar(.204*d))
 leaf.box('Open leaf',-d*.559,0,.029,1.113,.057,2.201,'af7137','Wood')
 leaf.box('Vision frame',-d*.811,-.038,1.002,.233,.03,.999,'724224','Wood')
 leaf.box('Vision panel',-d*.811,-.059,1.031,.18,.021,.938,'48433e','Glass')
 leaf.box('Lever',-d*.972,-.087,.968,.151,.095,.039,'85807b','Metal')
 if n==126:plaque(v,1.032,-.131,'SILENT STUDY',.942,2.043,.215)
 if n==127:
  q=t.child(a+.072,-.237,1j*d)
  q.box('Dispenser foot',0,0,.032,.281,.279,.031,'908d88','Metal')
  q.cylinder('Dispenser post',0,0,.053,.038,1.165,'a3a399')
  q.box('Dispenser',0,-.037,1.011,.159,.135,.302,'c3c1b9','SmoothPlastic')
  q.box('Dispenser window',0,-.111,1.122,.064,.018,.087,'5c7279','Glass')
  q.box('Drip tray',0,-.092,.922,.176,.202,.028,'9d9996','Metal')

def silent(t):
 # Strategic plan p.21. Two adjoining wooden desks share a full-height
 # fabric divider. Keep the old number of places pending a wider photo.
 def carrels(u,n,back=True):
  span=n*1.113
  desk(u,0,0,span,.749,'ad724a')
  if back:u.box('Acoustic back',0,-.361,.049,span,.071,1.447,'d6ccba','Carpet',solid=True)
  for j in range(n+1):
   x=(j-n/2)*1.113
   u.box('Carrel panel',x,0,.074,.071,.791,1.412,'d6ccba','Carpet',solid=True)
   u.box('Panel welt',x,.393,.089,.066,.026,1.388,'d5cbb9')
   for k in (-1,1):u.box('Glide',x,k*.312,.023,.047,.07,.063,metal)
   if j<n:
    task_seat(u,x+.557,.676,-1,'Honors quiet seat')
    u.box('Outlet strip',x+.69,-.295,.778,.393,.061,.083,'312e2a')
    for k in (-1,1):u.box('Duplex',x+.69+k*.106,-.257,.796,.046,.019,.041,'7d7874')
 for side in (-1,1):
  carrels(t.child(side*3.345,5.82,1j*side),5)
  for y in (3.688,6.987):carrels(t.child(0,y+side*.378,side),2,side==1)
  u=t.child(side*3.767,5.589,-1j*side)
  u.box('Chair rail',0,0,.842,7.518,.065,.142,'b26c31','Wood')
 t.box('Chair rail',0,9.347,.842,7.533,.078,.142,'b26c31','Wood')
 t.box('Cove base',0,9.348,.021,7.548,.085,.127,'352e2c')
 plaque(t,-1.138,.119,'SILENT STUDY',1.68,1.41,.437)

def lounge(t,x,y,axis,count=2,blue='70829b',name='Honors hall seat'):
 # Tuft-free linked cushions and rolled fronts, shared by the long hall
 # and the lounge. Local +y is the direction of the seated occupant.
 u=t.child(x,y,axis)
 w=.657*count
 u.box('Sofa plinth',0,0,.084,w+.18,.719,.201,'363337','Wood')
 u.box('Upholstered rail',0,.015,.148,w+.21,.776,.183,blue,'Carpet')
 for k in (-1,1):
  u.box('Upholstered end',k*(w/2+.064),0,.213,.131,.81,.438,blue,'Carpet')
  u.rod('Arm roll',(k*(w/2+.064),-.393,.65),(k*(w/2+.064),.383,.65),.131,blue,'Carpet')
 for j in range(count):
  a=(j+.5-count/2)*.657
  u.box(name,a,.086,.332,.645,.532,.138,blue,'Carpet',cls='Seat',solid=True,CanTouch=False)
  u.rod('Seat roll',(a-.318,.345,.399),(a+.318,.345,.399),.138,blue,'Carpet')
  u.rod('Pitched cushion',(a,-.222,.322),(a,-.341,.884),.186,blue,'Carpet',False,.646)
  u.rod('Lumbar roll',(a-.32,-.338,.873),(a+.32,-.338,.873),.182,blue,'Carpet')

def side_table(t,x,y,lamp=False):
 u=t.child(x,y)
 u.cylinder('Table foot',0,0,.028,.444,.044,'312726')
 u.cylinder('Walnut drum',0,0,.07,.441,.458,'624336','Wood')
 u.cylinder('End table',0,0,.52,.538,.038,'472c24','Wood')
 if lamp:
  u.cylinder('Lamp foot',0,0,.559,.237,.035,'4d4339')
  u.cylinder('Brass stem',0,0,.587,.041,.497,'a48a58')
  u.cylinder('Linen shade',0,0,.969,.361,.287,'ffe3ac','Neon')['Children']=[
   dict(ClassName='PointLight',Name='Reading lamp',Properties=dict(Range=7,Brightness=.52,Color=[1,.811,.567]))]
  u.cylinder('Finial',0,0,1.251,.043,.053,'a48a58')

def display_case(t,x,i):
 # Freestanding slate-blue pedestals with clear hoods and small bronzes.
 # Silhouettes are approximate. No specific artwork has been identified.
 u=t.child(x,-.331)
 u.box('Plinth shadow',0,0,.022,.677,.504,.072,'505359')
 u.box('Blue display base',0,0,.082,.741,.582,1.055,'75859a','SmoothPlastic',solid=True)
 u.box('Display hood',0,0,1.14,.733,.567,.758,'b3c5c8','Glass',
       Transparency=.873,Reflectance=.053,CastShadow=False,solid=True)
 for a in (-1,1):
  u.box('Acrylic edge',a*.36,-.272,1.141,.015,.016,.751,'e5edeb','Glass',Transparency=.52)
 u.box('Acrylic cap',0,0,1.891,.731,.565,.016,'d3e8e8','Glass',Transparency=.68)
 u.box('Bronze foot',0,0,1.135,.309,.181,.023,'504538','Metal')
 for k in (-1,1):
  x=.077*k
  col='495451' if k==1 else '675440'
  z=1.488 if i==1 else 1.546
  u.ball('Cast head',x,0,z,.069,.071,.083,col,'Metal')
  u.rod('Figure',(x,0,z),(x*1.27,.02,1.319),.068,col)
  for j in (-1,1):
   u.rod('Stance',(x,.012,1.349),(x*1.18+j*.055,.018*j,1.161),.029,col)
   u.rod('Gesture',(x,0,z-.042),(x+j*.108,.013,z-.133 if i==1 else z+.041*j),.024,col)

def waiting_group(t,i,d):
 # 1:08–14. A blue linked bank sits between darker barrel seats with
 # low square wood inserts. Feet, toe recess and cushion seams are visible.
 blue=['708092','798b9f','718298'][i%3]
 coal=['584e49','555058','4e4b4c'][i%3]
 def module(x,c,arms):
  u=t.child(x,-.427,-1)
  for k in (-1,1):
   for a in (-1,1):
    u.cylinder('Chrome glide',k*.253,a*.254,.026,.036,.083,'aeaead','Metal')
  u.box('Seat undercut',0,0,.088,.584,.589,.066,'38373b')
  u.box('Seat body',0,-.053,.109,.635,.555,.252,c,'SmoothPlastic')
  u.box('Seat shadow',0,.013,.024,.626,.676,.016,'352e29','SmoothPlastic',Transparency=.75,CastShadow=False)
  u.box('Cushion welt',0,.022,.354,.623,.516,.027,'565355','SmoothPlastic')
  u.box('Honors hall seat',0,.015,.373,.623,.421,.103,c,'SmoothPlastic',
        cls='Seat',solid=True,CanTouch=False)
  # The continuous bow is shallow. Adjacent tangents meet inside the
  # upholstery and the darker inset between body and pad stays narrow.
  for j in (-1,0,1):
   q=u.child(.208*j,.347-.018*abs(j),polar(-j*.172))
   q.box('Curved apron',0,-.091,.109,.22,.181,.25,c,'SmoothPlastic')
   q.box('Piped seam',0,-.071,.353,.215,.135,.025,'544f50','SmoothPlastic')
   q.box('Seat bow',0,-.079,.37,.222,.152,.062,c,'SmoothPlastic')
   q.rod('Front radius',(-.108,-.052,.429),(.108,-.052,.429),.098,c,'SmoothPlastic')
   q.box('Seat pad',0,-.139,.405,.217,.172,.072,c,'SmoothPlastic')
  u.rod('Padded back',(0,-.183,.371),(0,-.284,.81),.157,c,'SmoothPlastic',False,.621)
  u.rod('Rounded crest',(-.307,-.284,.808),(.307,-.284,.808),.156,c,'SmoothPlastic')
  for k in (-1,1):
   u.rod('Back piping',(k*.305,-.193,.441),(k*.305,-.278,.806),.041,c,'SmoothPlastic')
  for side in arms:
   q=u.child(.305*side,-.01)
   q.box('Box arm',0,0,.157,.119,.606,.462,c,'SmoothPlastic')
   q.rod('Arm top',(0,-.297,.617),(0,.281,.617),.115,c,'SmoothPlastic')
   q.cylinder('Arm front',0,.291,.157,.118,.462,c,'SmoothPlastic')
 def insert(x):
  u=t.child(x,-.438)
  u.box('Table kick',0,0,.077,.382,.481,.083,'493930')
  for k in (-1,1):u.cylinder('Glide',k*.165,-.211,.024,.034,.088,'aba9a3','Metal')
  u.box('Walnut insert',0,0,.098,.453,.598,.331,'815940','Wood',solid=True)
  u.box('Insert shadow',0,0,.421,.463,.592,.019,'413026')
  u.box('Inset top',0,0,.441,.471,.606,.031,'9a795d','Wood')
 # Vary the end units rather than repeating detached loveseat islands.
 shift=-.342*d if i in (1,2,4) else 0
 for k in (-1,0,1):module(shift+k*.661,blue,[-k] if k else [])
 for k in (-1,1):
  insert(shift+k*1.329)
  if i!=5 or k==-1:module(shift+k*1.945,blue if i==0 and k==1 else coal,[-1,1])

def hall_finish(t,d,i):
 # The blue panels in the preview are the sculpture plinths. Cream
 # coursing continues to the floor behind the chairs at 1:09–1:12.
 width=bay-1.623
 u=t.child(-d*.8115,-.099)
 u.box('Ivory coursing',0,0,.021,width,.046,3.571,'dfd0b3','SmoothPlastic')
 u.box('Stone skirting',0,-.022,.021,width,.059,.113,'b9a88d','SmoothPlastic')
 for j in range(1,17):
  u.box('Bed joint',0,-.017,.032+j*.208,width,.016,.015,'c6b99f','SmoothPlastic')
 for j in range(1,16):
  u.box('Head joint',(j-8)*width/16,-.017,.139,.015,.016,3.45,'cec0a7','SmoothPlastic')
 # A shallow tiled pilaster breaks the wall between classroom pairs.
 edge=-d*(width/2-.088)
 u.box('Tile pier',edge,-.08,.031,.176,.159,3.589,'d8c7ac','SmoothPlastic')
 for j in range(1,17):
  u.box('Pier joint',edge,-.157,.032+j*.208,.169,.015,.015,'bcae95','SmoothPlastic')
 v=u.child(d*1.679,-.037)
 v.box('Grille margin',0,0,2.774,.464,.046,.387,'f0e7d8','Metal')
 v.box('Air return',0,-.028,2.8,.415,.017,.342,'8c8982','Metal')
 for j in range(8):
  v.box('Louvre',0,-.045,2.813+j*.041,.4,.02,.019,'c3c0ba','Metal')
 # Plinths sit at the shoulders of selected openings, not at every door.
 if i in (1,2,4):display_case(u,2.537*d,i)
 waiting_group(u,i,d)

def corridor(s):
 # UCF tour 1:06–1:10. Long pale floor fields alternate with turned
 # square insets. Cut the joints at their intersection with the border.
 c=s.child(-190,30.602)
 c.box('Hall tile',0,0,.001,49.32,2.452,.021,'c3b59b','SmoothPlastic',Reflectance=.008)
 for k in (-1,1):
  c.box('Edge course',0,k*1.07,.012,49.32,.283,.016,'c2b397','SmoothPlastic')
  c.box('Edge joint',0,k*.932,.016,49.32,.015,.015,'a99a82','SmoothPlastic')
 for i in range(12):
  x=-23.488+i*3.993
  u=c.child(x,0)
  u.box('Diagonal field',0,0,.012,1.812,1.853,.016,'d6c8b0','SmoothPlastic',Reflectance=.009)
  for k in (-1,1):
   for j in range(-3,4):
    v=j*.244
    span=.906-abs(v)
    u.rod('Bias joint',(v-span,k*(v+span),.023),(v+span,k*(v-span),.023),
          .015,'c9bda9','SmoothPlastic',False,.015,0)
  for dx in (-.906,.906):u.box('Tile break',dx,0,.016,.015,1.844,.015,'af9f87','SmoothPlastic')
  for j in range(1,6):
   u.box('Long joint',1.996, (j-3)*.309,.012,2.181,.015,.015,'b3a58f','SmoothPlastic')
  for j in range(1,4):
   u.box('Short joint',.906+j*.54525,0,.012,.015,1.858,.015,'b6a992','SmoothPlastic')
 # Bright patches close to the glass fade towards the aisle. Fixed
 # mid-morning lighting, with the upper transoms shading the far wall.
 for x in (-211.112,-203.432,-198.6,-192.522,-186.113,-179.365,-173.09,-167.4):
  for j in (-1,0,1):
   if x==-203.432 and j!=0:continue
   u=s.child(x+.849*j-.136,29.786,polar(.103))
   for z,w,d,a in [(.019,.744,.456,.864),(.026,.661,.363,.65)]:
    u.box('Filtered daylight',0,0,z,w,d,.016,'fff4da','Neon',Transparency=a,CastShadow=False)
 # High continuous clerestory with a narrow suspended linear fitting.
 # The glow and bounce are local. The roof and campus lighting stay put.
 c.box('Daylight diffuser',0,0,4.064,49.23,1.946,.074,'fff8e8','Neon')
 for k in (-1,1):
  c.box('Plaster return',0,k*.97,3.458,49.24,.095,.685,'f0e8db','SmoothPlastic')
  c.box('High ledge',0,k*1.054,3.523,49.23,.344,.115,'f5ead9','SmoothPlastic')
  c.box('Strip flange',0,k*.061,3.586,49.23,.016,.084,'857f75','Metal')
 c.box('Strip lens',0,0,3.592,49.18,.106,.025,'fff8df','Neon')
 for j in range(13):
  x=(j-6)*3.995
  o=c.box('Well bridge',x,0,3.942,.062,1.893,.132,'e5e2da','SmoothPlastic')
  c.cylinder('Pendant stem',x,0,3.649,.022,.311,'6c655f')
  c.box('Strip joint',x,0,3.574,.061,.154,.103,'77746e','Metal')
  o['Children']=[dict(ClassName='PointLight',Name='Clerestory bounce',Properties=dict(
   Range=13.8,Brightness=.39,Color=[1,.956,.832]))]
 # Side light is concentrated at openings rather than all along the walk.
 for x in (-211.112,-203.432,-198.6,-192.522,-186.113,-179.365,-173.09,-167.4):
  o=s.box('Window bounce',x,29.699,.963,.053,.053,.051,'ffffff',Transparency=1,CastShadow=False)
  o['Children']=[dict(ClassName='PointLight',Name='Garden bounce',Properties=dict(
   Range=9.72,Brightness=1.48,Color=[.922,.963,1]))]

def classrooms(s):
 # 6 equal bays grouped in pairs. Each pair opens off a common recessed
 # vestibule, avoiding door swings across the continuous garden-side aisle.
 for j in range(7):
  x=left+j*bay
  wall(s,complex(x,return_y if j%2 else front),complex(x,41.405))
 for i in range(6):
  x=left+(i+.5)*bay
  n=126+i
  t=s.child(x,front)
  direction=1 if i%2==0 else -1
  a=direction*(bay/2-1.623)
  wall(t,complex(-direction*bay/2,0),complex(a,0))
  portal(t,a,.862,1.673,1j)
  classroom_entry(t,a,direction,n)
  t.box('Classroom carpet',0,4.758,.001,bay-.136,9.446,.018,'736756' if i else '746753','Carpet')
  # Keep the teaching wall clear of the exterior glass and mullions.
  t.box('Teaching wall',0,9.441,.022,bay-.14,.093,3.788,'e6e3d8')
  if i:multimedia(t,n)
  else:silent(t)
  for dx in (-1.889,1.889):
   for y in (2.082,5.097,8.028):light(t,dx,y,1j,y!=5.097)
  # Suspended acoustical ceiling and gridded classroom diffusers.
  t.box('Acoustic tile',0,4.76,3.586,bay-.139,9.395,.059,'e1ddd4','SmoothPlastic')
  for j in range(-5,6):
   t.box('T bar',j*.61,4.76,3.568,.017,9.395,.023,'aba99e','Metal')
  for j in range(1,8):
   t.box('T bar',0,j*1.213,3.568,7.614,.017,.023,'aba99e','Metal')
  # Shallow tiled head over each pair of teaching room doors.
  if i%2==0:
   wall(t,complex(a,1.723),complex(a+3.246,1.723))
   h=t.child(bay/2,.805)
   h.box('Entry recess',0,0,.019,3.17,1.712,.018,'caba9f','SmoothPlastic')
   h.box('Vestibule head',0,-.819,2.543,3.244,.219,1.09,'dfd0b3','SmoothPlastic')
   h.box('Vestibule ceiling',0,.043,2.552,3.207,1.553,.061,'e4e1dd','SmoothPlastic')
   h.box('Recess light',0,.071,2.528,.612,.247,.027,'fff9ee','Neon')
  hall_finish(t,direction,i)
 wall(s,complex(end,front),complex(-165.422,front))
 wall(s,complex(end,36.21),complex(-165.422,36.21))
 corridor(s)

def task_seat(s,x,y,axis=1,name='Learning Lab seat'):
 # IMG_1918 and the 2025 classroom photo. Tapered slotted shell,
 # cantilevered arms, five-star base. BHC 126 has a white mesh shell.
 u=s.child(x,y,axis)
 quiet=name=='Honors quiet seat'
 black='242429'
 rim='e5e2db' if quiet else '343337'
 u.box(name,0,0,.421,.459,.423,.071,'347398' if quiet else '303031','Carpet',
       solid=True,cls='Seat',CanTouch=False)
 u.rod('Waterfall edge',(-.207,.207,.451),(.207,.207,.451),.072,'347398' if quiet else '303031','Carpet')
 u.cylinder('Swivel post',0,0,.112,.066,.324,black)
 for k in range(5):
  v=.283*polar(k*2*pi/5)
  u.rod('Caster arm',(0,0,.149),(*xy(v),.103),.037,black)
  u.ball('Caster',*xy(v),.055,.076,.069,.079,black,'SmoothPlastic')
 for side in (-1,1):
  u.rod('Shell side',(side*.237,-.197,.581),(side*.199,-.26,.961),.033,rim)
  u.rod('Back return',(side*.237,-.197,.581),(side*.199,-.13,.413),.041,rim)
  if not quiet:
   u.rod('Arm sweep',(side*.218,-.144,.461),(side*.269,-.068,.652),.034,black)
   u.rod('Arm pad',(side*.268,-.134,.662),(side*.266,.155,.659),.041,'302f30','SmoothPlastic',False,.061)
 u.rod('Back crown',(-.195,-.26,.962),(.195,-.26,.962),.037,rim)
 u.rod('Lumbar edge',(-.226,-.196,.579),(.226,-.196,.579),.041,rim)
 if quiet:
  u.rod('Mesh insert',(0,-.204,.595),(0,-.26,.956),.03,'d2cabc','Carpet',False,.405)
  u.rod('Shell bridge',(-.191,-.159,.487),(.191,-.159,.487),.045,rim)
 else:
  for i in range(8):
   u.box('Mesh rib',0,-.207-.0075*i,.594+i*.045,.468-.009*i,.031,.025,rim,'SmoothPlastic')

def station(t,x,i):
 # Desktops alternate between black PC cases and silver all-in-ones.
 pc=i%4!=2
 shade='28282a' if pc else 'c6c6c3'
 t.box('Monitor base',x,0,.779,.304,.217,.024,shade,'Metal')
 t.box('Display neck',x,0,.801,.067,.061,.182,shade,'Metal')
 t.box('Monitor',x,.044,.913,.641,.047,.389,shade)
 t.box('LCD',x,.078,.937,.603,.021,.341,'1f2935' if i%3 else '2a589e','SmoothPlastic')
 t.box('Keyboard',x,.272,.777,.432,.161,.028,dark)
 for k in (-1,0,1):t.box('Key bank',x,.269+k*.041,.801,.401,.028,.016,'4b494a')
 if not i%3:
  t.box('Login',x,.098,1.043,.147,.016,.023,'abbdd1')
  t.box('Login avatar',x,.098,1.094,.076,.016,.074,'6b92c1')
 t.ball('Mouse',x-.299,.264,.804,.068,.116,.044,dark,'SmoothPlastic')
 if pc:
  t.box('PC',x+.389,0,.046,.189,.437,.499,dark,'Metal')
  t.box('Vent',x+.39,.22,.089,.149,.028,.262,'454849','Metal')
 # Loose black cable drops behind the counter rather than a bare wall.
 if i%2:
  wire=[(x+.151,-.178,.752),(x+.17,-.178,.419),(x+.056,-.178,.27),
        (x-.122,-.178,.321),(x-.169,-.178,.697)]
  for a,b in zip(wire,wire[1:]):t.rod('Cable',a,b,.016,'242225')
 task_seat(t,x,.838,-1*polar((i%3-1)*.092))

def lab(s):
 # West bay between the existing glazing and the Reading Room passage.
 t=s.child(-243.13,32.739)
 b=t.box
 wall(t,12.994+0j,12.994+2.512j)
 wall(t,12.994+4.24j,12.994+8.61j)
 portal(t,12.994,3.376,1.728,1j)
 plaque(t.child(13.083,2.089,1j),0,0,'121',.653)
 b('Lab carpet',6.444,4.209,.002,12.846,8.36,.021,'8c8074','Carpet')
 # Alternating low-contrast carpet squares visible between the rows.
 for i in range(12):
  for j in range(i%2,8,2):
   b('Carpet module',.965+i*.994,.728+j*.994,.012,.994,.994,.016,
     '847b71' if (i+j)%4==0 else '93867a','Carpet',axis=1j)
 # Painted lining on the blind lab walls, below the brick parapet. The
 # south glazed bays remain open to the court.
 b('Lab lining',6.473,8.445,.022,12.988,.104,3.777,'e6e1d7')
 b('Lab lining',.026,4.246,.023,.086,8.463,3.769,'e6e1d7')
 b('Cove base',.078,4.246,.023,.044,8.463,.124,'393839')
 b('Cove base',6.473,8.382,.023,12.988,.048,.124,'393839')
 for y in (2.836,6.209):light(t,8.09,y,1j)
 # Desk-height windows are left unobstructed. The taller media panels
 # belong on the solid return opposite them.
 for side in (0,1):
  row=t.child(6.363,.603 if side==0 else 7.977,1 if side==0 else -1)
  for i in range(3):
   row.box('Continuous counter',(i-1)*3.042,0,.726,3.04,.831,.052,'786e68','SmoothPlastic',solid=True)
   if i==0:row.box('Wire chase',0,-.345,.578,9.096,.109,.144,'403837','Metal')
  for i in range(4):
   row.box('Counter gable',-4.537+i*3.024,0,.028,.05,.808,.714,'52483e','Wood',solid=True)
  for j in range(9):station(row,(j-4)*1.012,j+side)
  if side:
   for x in (.571,2.856):
    row.box('Media casing',x,-.387,1.85,1.26,.122,.736,'282827')
    row.box('Media glass',x,-.319,1.88,1.184,.018,.679,'222d33','Glass')
   row.box('Lab chart',-1.69,-.379,1.885,1.182,.033,.651,'a65334')
   for j in range(9):
    row.box('Chart detail',-2.203+j*.128,-.357,1.934,.099,.021,.389+.06*(j%3),'e8b660','Metal')
   for x in (-3.66,-1.76,.621,1.61,3.871):
    row.box('Lab notice',x,-.376,1.507,.226,.021,.306,'f8f5ea')
    for k in range(3):row.box('Notice line',x,-.356,1.563+.062*k,.17,.015,.022,'59636a')
 for i in (0,1):
  u=t.child(3.339+4.156*i,4.19)
  desk(u,0,0,2.745,1.36,'e2ded8')
  for a in (-.709,.709):
   for k in (-1,1):task_seat(u,a,k*.988,-k)
 board(t.child(12.858,6.201,-1j),0,0,2.74)
 # Monitor desk faces the door. Egress aisle remains clear at the right.
 v=t.child(10.393,4.403,-1j)
 desk(v,0,0,1.92,.844,'a59382')
 v.box('Help desk panel',0,.341,.061,1.878,.083,.661,'63605a','Wood')
 v.label('Lab desk','LEARNING LAB',0,.418,.341,1.49,.189)
 v.box('Terminal',0,0,.947,.569,.059,.329,dark)
 v.box('Display neck',0,0,.777,.136,.091,.209,dark)
 task_seat(v,0,-.812)
 # Three printer housings in the far corner, wide format roll, 3D printer.
 for i in range(3):
  q=t.child(.574,6.143+.743*i,-1j)
  q.box('Printer cabinet',0,0,.045,.671,.764,.734,'d8d8d5',solid=True)
  for k in range(3):
   q.box('Paper drawer',0,.389,.087+.184*k,.632,.021,.166,'e7e6e1')
   q.box('Pull',0,.405,.194+.184*k,.313,.026,.034,metal)
  q.box('Output',0,.164,.776,.61,.387,.131,dark)
  q.box('Printer lid',0,0,.911,.679,.738,.107,'ededeb')
  q.box('Controls',-.177,.352,.986,.196,.086,.11,dark)
  q.box('Copier display',-.177,.404,1.008,.154,.017,.072,'22232b')
  q.box('Copier side',.264,.077,.785,.133,.613,.148,'dadad9')
  q.box('Output sheet',.011,.326,.824,.273,.229,.019,'f7f8f0')
  q.label('Printer mode','Lab 2  Color' if i==1 else f'Lab {i+1}  B&W',.123,.381,.948,.33,.058,'156d9b')
 u=t.child(.594,4.278,-1j)
 for x in (-.627,.627):u.box('Plotter leg',x,0,.042,.076,.487,.945,metal,'Metal')
 u.box('Wide format printer',0,0,.891,1.592,.622,.412,'434243','Metal',solid=True)
 u.box('Output slot',0,.289,1.034,1.172,.069,.154,'1e1e1c')
 u.rod('Poster',(0,.347,1.067),(0,.552,.422),.029,'f3f0e5','SmoothPlastic',False,1.013)
 for x in (-.477,-.131,.482):
  u.rod('Poster band',(x,.367,1.065),(x,.573,.424),.016,'daa737','SmoothPlastic',False,.032)
 for i in range(9):
  u.box('Poster rule',.153,.411+i*.014,.979-i*.044,.439,.018,.018,'9caeb5')
 u.box('Plotter tray',0,.102,.121,1.354,.659,.077,'363436','Metal')
 u.rod('Roll',(-.522,.52,.412),(.522,.52,.412),.092,'dedcce')
 # The enclosed printer is on a steel rack against a charcoal wall.
 # Strategic plan p.21 and IMG_1900. Local +y faces into the room.
 u=t.child(.543,2.414,-1j)
 u.box('Equipment partition',0,-.389,.026,2.088,.088,2.448,'242327','SmoothPlastic',solid=True)
 u.box('Partition return',1.011,.018,.026,.083,.859,2.448,'282729','SmoothPlastic',solid=True)
 v=u.child(.478,0)
 for k in (-1,1):
  for d in (-1,1):v.box('Rack upright',k*.402,d*.299,.03,.04,.04,1.537,'232326','Metal')
 for z in (.082,.448,.767,1.518):
  v.box('Equipment shelf',0,0,z,.844,.672,.059,'252429','Metal',solid=True)
 v.box('Equipment bin',0,0,.143,.663,.499,.261,'83878a','SmoothPlastic')
 v.box('Storage lid',0,0,.395,.695,.537,.035,'b2b6b6')
 for j in range(5):
  v.box('Filament drawer',-.304+j*.152,.139,.516,.137,.331,.174,'c73919','SmoothPlastic')
  v.box('Drawer lip',-.304+j*.152,.298,.621,.14,.045,.04,'832010')
 v.box('Blue enclosure',0,.311,.823,.771,.022,.704,'4969ae','Glass',Transparency=.65,Reflectance=.09)
 v.box('Printer back',0,-.29,.823,.767,.024,.704,'273252','Metal')
 v.box('Print bed',0,0,.907,.548,.466,.055,'494053','Metal')
 for k in (-1,1):v.cylinder('Guide',k*.311,0,.832,.032,.642,metal)
 for z in (1.201,1.277):v.rod('Gantry',(-.324,0,z),(.324,0,z),.022,'b8b5bc')
 v.box('Extruder',.123,.039,1.121,.127,.134,.209,'22222a')
 v.box('Status LCD',-.221,.296,.857,.187,.043,.061,'568be5','Neon')
 for j in range(7):
  v.ball('PLA sample',-.172+j*.052,.074-.015*(j-3)**2,.964,.071,.104-.01*abs(j-3),.048,'74d8cb','SmoothPlastic')
 v.box('Task strip',0,.124,1.478,.622,.061,.044,'aac9ff','Neon')['Children']=[
  dict(ClassName='PointLight',Name='Printer glow',Properties=dict(Range=3,Brightness=.58,Color=[.452,.629,1]))]
 v=u.child(-.48,-.319)
 v.box('Equipment poster',0,0,.681,.907,.024,1.437,'f6eddb')
 v.label('Checkout','BHC LAB EQUIPMENT',0,.033,1.923,.79,.113,'1b1714')
 for i,text in enumerate(['Laptop','Camera','Tablet','Calculator']):
  x=.211*(-1)**i
  z=1.454-i//2*.384
  v.box('Equipment image',x,.026,z+.088,.226 if i!=3 else .086,.021,.152,'2d3238')
  if i in (0,2):v.box('Screen',x,.041,z+.112,.186,.02,.107,'538398')
  if i==1:v.rod('Lens',(x,.033,z+.162),(x,.089,z+.162),.102,'635d5a')
  v.box('Gold strip',x,.026,z,.367,.022,.076,'e5b02b')
  v.label('Item',text,x,.049,z+.003,.296,.065,'262320')
 v.label('Additional','ADDITIONAL ITEMS',0,.03,.847,.59,.066,'30251e')
 for x in (1.96,5.986,10.45):
  for y in (2.19,6.06):light(t,x,y)

def reading(s):
 # The tour shows open glazed double leaves, lounge groups, low tables
 # and lamps against the north windows. Seating changed again in 2025.
 # Keep face-to-face groups for group study and the central path clear.
 t=s.child(-225.147,41.378)
 wall(t,-4.97+0j,-1.263+0j)
 wall(t,1.263+0j,7.101+0j)
 portal(t,0,0,2.526)
 plaque(t,0,-.14,'122    READING ROOM',2.581,2.683,.383)
 for side in (-1,1):
  u=t.child(1.196*side,.575,1j*side)
  for k in (-1,1):
   u.box('Reading stile',k*.516,0,.041,.113,.096,2.319,'482b21','Wood',solid=True)
   u.box('Reading rail',0,0,.041 if k<0 else 2.203,1.052,.096,.157,'482b21','Wood')
  u.box('Push rail',0,0,.965,1.049,.121,.116,'43261e','Wood')
  u.box('Vision glass',0,0,.177,.931,.052,2.046,'849492','Glass',Transparency=.806,solid=True)
  u.rod('Pull',(.371,.105,.871),(.371,.105,1.351),.036,'b9b2a6')
  u.box('Door closer',-.256,.063,2.233,.349,.088,.083,metal,'Metal')
  # Taper the window group away from the sides of the polygon.
  lounge(t,side*1.471,6.241,-1,3,'55596b','Reading room seat')
  lounge(t,side*4.806,3.667,1j*side,3,'636d7b','Reading room seat')
  # Short return ottoman makes the L-shaped end visible at 1:00.
  t.box('Chaise return',side*4.012,4.324,.115,.794,.666,.255,'596479','Carpet',solid=True)
  t.box('Chaise pad',side*4.012,4.324,.362,.795,.662,.112,'636d7b','Carpet')
  lounge(t,side*3.41,1.058,1,2,'778189','Reading room seat')
  side_table(t,side*4.794,1.949,True)
  side_table(t,side*3.013,5.662)
  for x,y in [(1.862,4.931),(3.559,3.141)]:
   u=t.child(x*side,y,1 if y>4 else 1j)
   u.box('Walnut coffee table',0,0,.405,1.215,.642,.052,'9f7b55','Wood',solid=True)
   for k in [-1,1]:u.box('End panel',.515*k,0,.028,.067,.554,.381,'644738','Wood')
   u.box('Shelf',0,0,.135,1.069,.526,.042,'77553c','Wood')
  u=t.child(side*2.14,3.415)
  u.box('Footstool base',0,0,.061,.633,.562,.311,'535b6b','Carpet',solid=True)
  u.box('Footstool cushion',0,0,.372,.655,.578,.099,'667186','Carpet')
  for x,y in [(2,5.807),(3.578,2.15)]:light(t,side*x,y)
 side_table(t,0,6.281,True)
 light(t,0,2.561)
 # Drop blocks at the lights are visible just above the Reading Room leaves.
 for x,y in [(0,2.561),(-2,5.807),(2,5.807),(-3.578,2.15),(3.578,2.15)]:
  t.box('Ceiling raft',x,y,3.552,2.18,1.417,.113,'e4e1d9','SmoothPlastic')
 # Two small support enclosures along the passage to the lab.
 for y,h in [(32.695,2.45),(36.99,4.39)]:
  x=-230.144;X=-226.885
  for a,b in [(complex(x,y),complex(X,y)),(complex(X,y),complex(X,y+h)),(complex(X,y+h),complex(x,y+h))]:wall(s,a,b)
  closed(s.child(X+.104,y+h/2,1j),0,0)
 # Restrooms directly east of passage. Only their fronts are public.
 for x in (-223.374,-218.841):
  wall(s,complex(x,front),complex(x,41.39))
 for y in (front,36.589):
  wall(s,complex(-223.374,y),complex(-218.841,y))
 wall(s,complex(-218.841,front),complex(left,front))
 for y in (34.24,38.822):
  closed(s.child(-223.467,y,-1j),0,0,'WC')
 closed(s,-216.571,front-.099)
 for y in (33.949,38.895):light(s,-225.161,y,1j)
 plaque(s,-220.967,front-.107,'‹    121    /    122',2.582,1.548,.411)
 plaque(s,-218.324,front-.109,'126 – 131   ›',2.218,2.588,.378)

def advising(t):
 # BHC strategic plan p.16: a long dark wood table with lime shell
 # chairs, a laptop, and the freestanding drop-in advising placard.
 # This movable setup is in the public meeting area. Its location is
 # illustrative because the photograph gives no office number.
 u=t.child(0,-8.287,1j)
 desk(u,0,0,4.412,1.378,'55463d')
 for side in (-1,1):
  for i in range(4):
   x=(i-1.5)*.923
   seminar_chair(u,x,side*1.084,-side,'8eb445','Honors advising chair')
   c=u.child(x,side*1.084,-side)
   for d in (-1,1):
    c.rod('Chair arm',(d*.23,-.229,.533),(d*.293,-.197,.683),.049,'678a31')
    c.rod('Armrest',(d*.293,-.201,.683),(d*.277,.127,.682),.054,'87aa39')
  seminar_chair(u,side*2.641,0,1j*side,'79a53d','Honors advising chair')
  c=u.child(side*2.641,0,1j*side)
  for d in (-1,1):
   c.rod('Chair arm',(d*.215,-.221,.527),(d*.283,-.112,.674),.048,'678a31')
   c.rod('Armrest',(d*.283,-.112,.674),(d*.258,.153,.673),.05,'79a53d')
  light(t,side*1.774,-7.835,1j)
 for i in range(6):
  u.box('Wood grain',0,-.566+i*.224,.773,4.383,.198,.016,
        ['69594c','67594e','635548','6a5848','5b4e42','645247'][i],'Wood')
 h=u.child(.18,.252,-1)
 h.box('Laptop base',0,0,.791,.339,.241,.024,'575a5e','Metal')
 h.box('Keyboard',0,-.015,.811,.291,.114,.016,'303337')
 h.rod('Laptop lid',(0,.112,.811),(0,.182,1.036),.023,'666862','Metal',False,.339)
 h.rod('Laptop screen',(0,.091,.816),(0,.162,1.023),.017,'293849','Glass',False,.311)
 u=u.child(1.394,0,-1j)
 u.box('Acrylic stand',0,.061,.796,.476,.177,.034,'b9c8c8','Glass',Transparency=.48)
 u.box('Placard',0,.072,.83,.429,.029,.331,'20252a')
 for side in (-1,1):
  u.box('Acrylic edge',side*.223,.071,.817,.018,.053,.352,'b3bdc2','Glass')
 for j,(text,color) in enumerate([('HONORS','efcd63'),('DROP-IN ADVISING','f9f6ef'),('BURNETT HONORS COLLEGE','b2cad0')]):
  u.label('Advising placard',text,0,.098,1.072-j*.093,.392,.066,color,face='Front')
 # Keep the middle of the approach clear and fit the two office
 # partitions from the old symposium plan to the present building shell.
 for side in (-1,1):
  wall(t,complex(side*5.711,-3.496),complex(side*5.711,0))
  wall(t,complex(side*2.107,0),complex(side*5.711,0))
  # A visitor alcove is visible through each open portal. Furnishings
  # are drawn from the campus advising photo, without staff assignments.
  q=t.child(side*3.914,-1.743,-1j*side)
  desk(q,0,.664,1.795,.709,'66594f')
  seminar_chair(q,0,1.328,-1,'50616a','Advising desk chair')
  seminar_chair(q,.612,-.132,1,'8eb445','Advising visitor chair')
  q.box('Monitor base',0,.719,.774,.326,.242,.027,'363a41','Metal')
  q.box('Monitor neck',0,.719,.797,.063,.069,.261,'363a41','Metal')
  q.box('Display',0,.719,1.006,.683,.08,.434,'282f39')
  q.box('Screen',0,.771,1.037,.634,.022,.374,'3c5866','Glass')
  q.box('Keyboard',0,.986,.78,.426,.153,.028,'353840')
  q.box('Carpet',0,0,.021,3.292,3.453,.019,'747269','Fabric')
  light(q,0,.1)
  plaque(t.child(side*2.01,-.573,1j*side),0,0,'OFFICE',.754)

def reception(s):
 # 0:14–0:26, looking down the administrative wing. Keep the through
 # passage and west door accessible. Counter length and niche estimated.
 u=s.child(-226.827,24.959)
 walnut='52362c'
 u.box('Welcome plinth',0,0,.027,1.802,.768,.135,'30221e',solid=True)
 u.box('Reception desk',0,0,.132,1.869,.821,.941,walnut,'Wood',solid=True)
 u.box('Counter nosing',0,0,1.066,1.934,.898,.054,'372625','Wood')
 u.box('Counter cap',0,0,1.118,1.974,.905,.032,'644339','Wood')
 for x in (-.904,-.305,.305,.904):
  u.box('Panel bead',x,.419,.159,.019,.026,.897,'38241d','Wood')
 for x in (-.57,.57):
  u.box('Monitor foot',x,-.13,1.15,.283,.196,.026,dark)
  u.box('Monitor stand',x,-.201,1.165,.073,.061,.226,dark)
  u.box('Display back',x,-.133,1.277,.562,.086,.35,'272626')
  u.box('Vent',x,-.079,1.55,.405,.023,.029,'161819')
 u.box('Counter stand',.538,.309,1.15,.291,.112,.025,'413639')
 u.box('Counter card',.538,.307,1.172,.264,.022,.238,'efbd47')
 u.label('Reception card','HONORS',.538,.333,1.258,.219,.064,'29201b')
 u.box('Paper stack',.23,.194,1.159,.312,.224,.038,'f1eddb',axis=polar(.164))
 u.cylinder('Pen cup',-.547,.268,1.15,.102,.123,'1f2224')
 for i in (-1,0,1):
  u.rod('Pen',(-.547+.023*i,.268,1.192),(-.547+.043*i,.268,1.367),.016,'404863')
 task_seat(u,0,-.879,1,'Reception chair')
 # The paired cases and partly folded mustard panels frame the
 # reception opening in the tour. Shelves face the entry hall.
 for side in (-1,1):
  v=s.child(-225.114+side*3.721,25.137)
  v.box('Display backing',0,0,.027,2.372,.451,2.446,'493327','Wood',solid=True)
  for i in range(5):
   z=.142+i*.452
   v.box('Bookcase shelf',0,.346,z,2.355,.292,.049,'86654d','Wood')
   for j in range(7):
    v.box('Bound volume',side*(.054+j*.124+(i%2)*.116),.336,z+.052,.108,.193,.22+.038*((i+j)%4),
          ['832e29','d3bc89','423b31','304859','a76b4d'][(j+i*2)%5],'Wood')
  for j in range(7):
   v.box('Golden folding panel',-side*(.209+j*.137),.506,.052,.18,.046,2.352,'dea52d','Wood',axis=polar(.615*(-1)**j))
  v.box('Pocket track',0,.454,2.426,2.39,.127,.073,metal,'Metal')
  for k in (-1,1):
   v.box('Niche return',1.192*k,.133,.029,.166,1.038,2.684,cream,solid=True)
  v.box('Case head',0,.444,2.45,2.441,.395,.281,cream)
  v.box('Case glass',side*.49,.478,.089,1.162,.018,2.301,'758086','Glass',Transparency=.795)
 s.box('Lobby soffit',-225.128,24.499,2.633,10.02,3.232,1.023,'ebe7de','SmoothPlastic')
 for x in (-228.48,-225.126,-221.772):
  s.box('Desk light',x,24.794,2.606,1.146,.709,.041,'fff2dc','Neon')
 # Framed multicolour works in the tour. Abstract colour studies only.
 for x,y,axis in [(-230.024,21.884,1j),(-221.393,24.854,-1)]:
  v=s.child(x,y,axis)
  v.box('Gallery frame',0,0,1.284,1.416,.093,.967,'33272a','Wood')
  v.box('Gallery mat',0,-.057,1.313,1.339,.033,.892,'f2e8ce')
  for j,c in enumerate(['698b9b','c6745a','deb669','a35044','655776','277678','ba8a58']):
   a=-.513+.171*j
   v.box('Gallery colour',a,-.086,1.407,.172,.024,.697,c)
   v.ball('Pigment',a,-.1,1.473+j%3*.118,.189,.019,.264,'e2c28f','SmoothPlastic')
 for k in (-1,1):
  lounge(s,-225.12+k*3.466,27.654,1j*k,2,'808590','Lobby seat')
  side_table(s,-225.12+k*3.474,28.846)
 for j in (0,1,3):light(s,-227.47,19.62+j*2.828,1j)

def administration(s):
 # Short transverse hall and paired office rows per p.18. Keep office
 # assignments unnumbered where a present-day occupant cannot be confirmed.
 t=s.child(-225.176,14.378)
 for x in (-5.697,5.724):
  wall(t,complex(x,-.028),complex(x,3.892))
 for a,b in [(-5.697,-2.107),(2.107,5.724)]:
  wall(t,complex(a,3.892),complex(b,3.892))
  wall(t,complex(a,0),complex(b,0))
 for x in (-2.107,2.107):
  wall(t,complex(x,0),complex(x,3.892))
 for x in (-6.746,-3.901,3.788,7.398,10.887,14.602):
  a=-8.672 if x<0 else 5.721
  if x in (-6.746,7.398):wall(t,complex(a,3.892),complex(-5.697 if x<0 else 16.738,3.892))
  closed(t.child(x,3.998,-1),0,0)
 # West return and east offices around the garden corner.
 wall(t,-4.984+3.892j,-4.984+11.302j)
 wall(t,-8.652+11.302j,-4.984+11.302j)
 for y in (5.673,9.294):closed(t.child(-4.876,y,1j),0,0)
 wall(t,5.85+6.765j,5.85+9.104j)
 wall(t,5.85+6.765j,12.221+6.765j)
 wall(t,12.221+3.892j,12.221+8.095j)
 wall(t,5.85+9.104j,10.44+8.423j)
 closed(t.child(8.715,6.665),0,0)
 # The two chambers beside the passage already have doors at -3.901 and 3.788.
 # Paired offices open off the passage to the southern meeting area.
 for d in (-1,1):
  wall(t,complex(d*2.107,0),complex(d*2.107,-.915))
  wall(t,complex(d*2.107,-2.53),complex(d*2.107,-3.496))
  portal(t,d*2.107,-1.723,1.615,1j*d)
  wall(t,complex(d*5.731,-3.496),complex(d*.766,-3.496))
  plaque(t.child(d*1.633,-3.393,-1),0,0,'OFFICE',.921)
 portal(t,0,-3.496,1.532)
 for x,y in ((-1.971,7.667),(2.941,5.317),(2.124,10.404),(0,-1.341),(0,4.912),(0,9.452),(-1.963,14.513),(4.59,14.231),(9.12,5.415)):
  light(t,x,y)
 advising(t)
 reception(s)
 h=t.child(5.597,4.006,-1)
 h.box('Directory',0,0,1.013,1.724,.101,1.336,'453834','Wood')
 for j,line in enumerate(['BURNETT HONORS COLLEGE','Honors Research    107','Learning Lab    121','Reading Room    122','Silent Study    126','Classrooms    127 – 131']):
  h.label('Directory',line,0,-.077,2.112-j*.196,1.474,.12,gold if not j else 'f9f4e2',face='Back')
 for x,y in [(-4.43,12.201),(5.143,8.046)]:broadleaf(t,x,y,.023,.303,1.478,'ae9276',int(x*11))

def lining(s,g):
 # Copy the wall polyline, keeping all trim on the inside of the shell.
 # Only the advising table is located by use. Its room and colour match
 # are estimates. The photo does not justify cutting a new outside door.
 from shapely.geometry import Point
 ring=list(g.simplify(.18).exterior.coords)
 for a,b in zip(ring,ring[1:]):
  a,b=complex(*a),complex(*b)
  m=(a+b)/2
  lounge=-232.5<m.real<-217.9 and m.imag>41.7
  if not lounge and not (m.imag<10 and -232<m.real<-219):continue
  axis=(b-a)/abs(b-a)
  if not g.contains(Point(*xy(m+.32j*axis))):axis=-axis
  u=s.child(*xy(m),axis)
  w=abs(b-a)
  if lounge:
   u.box('Lounge apron',0,.166,.021,w+.038,.061,.398,'d9d1c4')
   u.box('Window stool',0,.179,.406,w+.046,.115,.048,'76523c','Wood')
   u.box('Lounge bulkhead',0,.175,3.274,w+.057,.097,.39,'dedbd5')
  else:
   rust=-227<m.real<-223 and m.imag<3
   u.box('Advising lining',0,.17,.023,w+.039,.069,3.597,'994e39' if rust else cream,'SmoothPlastic')
   u.box('Cove base',0,.195,.02,w+.043,.065,.117,'3b3532')
   if not rust:u.box('Chair rail',0,.212,.842,w+.049,.062,.112,'a96b40','Wood')
 for x in (-228.61,-221.782):light(s,x,7.893,1j)

def build(put,parts,fill,g):
 from shapely.geometry import box
 fill(g.difference(box(-214.51,29.644,-165.49,31.56)),4,.21,'f6f1eb','SmoothPlastic',.32)
 for region,tone in [(box(-232.44,41.39,-217.923,50.4),'726d6a'),(box(-230.1,18.36,-219.42,27.063),'786d62')]:
  fill(g.buffer(-.101).intersection(region),.176,.026,tone,'Carpet',.021)
 s=Site(put,parts,0j,1,.15)
 lining(s,g)
 classrooms(s)
 reading(s)
 lab(s)
 administration(s)
