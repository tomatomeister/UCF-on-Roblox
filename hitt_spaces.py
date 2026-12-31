"""Common areas inside Hitt. UCF visitor maps and the Phase IA gallery inform these
studies. Seating types, partitions and furniture positions are illustrative.
"""
from commons_geometry import Site,polar,xy
from math import pi,sin,cos
import shapely as S
from details import kit
import library_rooms
from random import Random

wood='b48558'; ash='cda77a'; ink='293037'; matte='535452'; white='eee9dc'
red='763443'; amber='9b7439'; blue='2e617a'
def sign(s,text,x,y,z,w,front=False):
 s.box('Wayfinding blade',x,y,z,w,.074,.495,'29333b','Metal')
 s.label('Wayfinding',text,x,y+(.055 if front else -.055),z+.06,w-.17,.367,'ffe8ae',face='Front' if front else 'Back')

def glow(part,intensity=.84,radius=22):
 part['Children']=[dict(ClassName='PointLight',Name='Warm light',Properties=dict(Brightness=intensity*.62,Range=radius,Color=[1,.961,.898]))]
def lamp(t,x,y,z):
 t.cylinder('Reading lamp foot',x,y,z,.185,.022,'46382d')
 t.cylinder('Lamp stem',x,y,z,.023,.478,'6c5b49')
 t.cylinder('Grant linen',x,y,z+.391,.346,.236,'ecdccd','SmoothPlastic')
 t.cylinder('Linen diffuser',x,y,z+.385,.329,.019,'ffe6bf','Neon')

def chair(s,x,y,axis=1,tone=ash,ladder=True,seat=False):
 t=s.child(x,y,axis)
 t.box('Reading seat' if seat else 'Seat cushion',0,0,.398,.491,.48,.071,tone,'Wood' if ladder else 'SmoothPlastic',solid=True,cls='Seat' if seat else 'Part')
 if ladder:
  for side in [-1,1]:
   t.box('Chair stile',side*.214,-.202,.013,.049,.055,.955,tone,'Wood')
   t.box('Chair foot',side*.214,.191,.013,.049,.052,.39,tone,'Wood')
  for j in range(3):t.box('Ladder back',0,-.202,.609+j*.144,.445,.044,.058,tone,'Wood')
 else:
  t.box('Upholstered back',0,-.221,.443,.515,.092,.47,tone,'SmoothPlastic')
  for side in [-1,1]:t.box('Cantilever support',side*.19,0,.013,.038,.418,.391,matte,'Metal')

def table(s,x,y,width=2.25,depth=1.07,tone=ash,screen=False):
 s.box('Work surface',x,y,.723,width,depth,.081,tone,'Wood',solid=True)
 for side in [-1,1]:
  s.box('Trestle',x+side*(width*.5-.164),y,0,.074,depth-.134,.731,matte,'Metal')
  for j in (-1,1):chair(s,x+j*width*.252,y+side*(depth*.5+.301),-side,blue,False)
 if screen:
  for signum in [-1,1]:
   px=x+signum*width*.252
   s.box('Workstation foot',px,y,.81,.338,.254,.027,ink,'Metal')
   s.box('Stand',px,y,.815,.064,.128,.295,matte,'Metal')
   s.box('Display',px,y,1.007,.691,.074,.422,'1b2124')
   s.box('Monitor glass',px,y-.042,1.031,.642,.019,.381,'273b4b','Glass')
   s.box('Keyboard',px,y-.279,.807,.439,.145,.039,'414448')

def club(s,x,y,axis,tone,name='Lounge seat',seat=False):
 t=s.child(x,y,axis)
 t.cylinder('Chair pedestal',0,0,.015,.238,.355,'55463c')
 t.cylinder('Chair foot',0,0,.014,.542,.038,'615242')
 t.box('Reading seat' if seat and name=='Lounge seat' else name,0,.014,.327,.704,.638,.144,tone,'SmoothPlastic',solid=True,cls='Seat' if seat else 'Part')
 t.ball('Soft front',0,.275,.396,.723,.315,.149,tone,'SmoothPlastic')
 t.box('Back cushion',0,-.283,.425,.737,.179,.552,tone,'SmoothPlastic')
 t.ball('Back welt',0,-.274,.947,.736,.183,.184,tone,'SmoothPlastic')
 for a in (-1,1):
  t.box('Upholstered arm',a*.325,-.038,.442,.123,.551,.232,tone,'SmoothPlastic')
  t.ball('Rounded arm',a*.325,-.039,.671,.127,.553,.116,tone,'SmoothPlastic')

def bistro(s,x,y,r=.51,h=.704):
 s.cylinder('Tulip base',x,y,.015,.476,.051,'484743')
 s.cylinder('Tulip stem',x,y,.032,.081,h-.032,'615e58')
 s.cylinder('Circular table',x,y,h,2*r,.058,ash,'Wood',solid=True)

# Grant Reading Room. See lib4.png and hitt-405.json. The three table
# lengths and seating types are significant wayfinding cues in this room.
def grant_table(t,n,pitch=.974,short=False):
 length=n*pitch+.148
 top='b07a48';frame='81502d'
 d=.964 if short else 1.28
 t.box('Group table' if short else 'Long reading table',0,0,.728,d,length,.056,top,'Wood',solid=True)
 t.box('Edge band',0,0,.706,d-.004,length-.003,.026,'89562f','Wood')
 for k in (-1,1):
  t.box('Apron',k*(d/2-.12),0,.596,.059,length-.18,.113,frame,'Wood')
  t.box('End apron',0,k*(length/2-.086),.611,d-.164,.062,.104,frame,'Wood')
 for j in range(n//3+1):
  y=(j/(n//3)-.5)*(length-.22)
  for k in (-1,1):t.box('Table leg',k*(d/2-.11),y,.048,.088,.088,.671,frame,'Wood')
 for j in range(n//2):
  y=(2*j+1-n/2)*pitch
  t.box('Power plate',0,y+.259,.781,.179,.102,.017,'5c4a3a','Metal')
  if not short:
   lamp(t,0,y,.784)
   if j in (0,n//2-1):glow(t.parts[-1],.82,6)
 for side in (-1,1):
  for j in range(n):
   q=t.child(side*(d/2+.331),(j-(n-1)*.5)*pitch,1j*side)
   q.box('Reading seat',0,0,.403,.482,.466,.062,'945637','Wood',solid=True,cls='Seat')
   for k in (-1,1):
    q.rod('Raked stile',(k*.215,-.239,.048),(k*.215,-.19,.434),.041,frame,'Wood',False,.04)
    q.rod('Ladder stile',(k*.215,-.19,.434),(k*.233,-.326,1.034),.049,'955f35','Wood',False,.04)
    q.rod('Front leg',(k*.209,.209,.048),(k*.209,.175,.423),.039,frame,'Wood',False,.04)
   for k in range(6):
    h=.29+k*.139
    y=-.209 if k==0 else -.191-.226*(h-.434)
    q.rod('Ladder back',(-.217,y,h),(.217,y,h),.044,'985c2e','Wood',False,.048+.005*k)

def low_seat(t,col,name='Reading seat'):
 t.box(name,0,0,.368,.536,.506,.086,col,'SmoothPlastic',solid=True,cls='Seat',Transparency=1,CastShadow=False)
 t.ball('Soft edge',0,.038,.398,.643,.616,.146,col,'SmoothPlastic')
 t.box('Grant shell',0,-.229,.418,.604,.099,.378,col,'SmoothPlastic')
 for k in (-1,1):
  t.rod('Chair runner',(.239*k,.208,.057),(.057*k,0,.389),.042,'4d362c','Wood',False,.063)
  t.rod('Chair runner',(.239*k,-.208,.057),(.057*k,0,.389),.042,'4d362c','Wood',False,.063)

def grant_group(t,n):
 # Three-sided tables with crossed timber legs and pale lounge quartets.
 t.cylinder('Group disk',0,0,.65,.929 if n==3 else .662,.039,'774930','Wood',solid=True)
 for j in range(n):
  q=t.child(0,0,polar(j*2*pi/n))
  q.rod('Star leg',(0,-.33,.043),(0,.294,.652),.069,'4b2c1a','Wood',False,.092)
  low_seat(q.child(0,-.964 if n==3 else -.849),'25384e' if n==3 else '8e776d')

def grant_booth(t):
 # The patterned backs stand well above the heads of seated readers.
 t.box('Study booth table',0,0,.703,1.415,.807,.061,'c59f79','Wood',solid=True)
 for k in (-1,1):
  t.cylinder('Booth support',k*.468,0,.046,.076,.661,'584636')
  q=t.child(0,-k*.869,k)
  for j in (-1,1):
   q.box('Reading seat',j*.346,.002,.329,.672,.516,.124,'4c626d','SmoothPlastic',solid=True,cls='Seat')
   q.cylinder('Pin leg',j*.612,-.146,.038,.029,.302,'3e3a38')
   q.cylinder('Pin leg',j*.612,.194,.038,.029,.302,'3e3a38')
   r=q.child(j*.637,-.033,1j*j)
   r.rod('Circle fabric',(0,-.049,.322),(0,-.049,1.323),.089,'66687b','SmoothPlastic',False,.547)
  q.rod('Circle fabric',(0,-.271,.334),(0,-.339,1.326),.111,'555969','SmoothPlastic',False,1.392)
  q.box('Bolster',0,-.173,.433,1.237,.137,.287,'53677a','SmoothPlastic')
  q.rod('Booth cord',(-.661,-.338,1.319),(.661,-.338,1.319),.063,'515264','SmoothPlastic')
  q.rod('Seat rail',(-.68,-.242,.315),(.68,-.242,.315),.035,'4a4441')

def grant_lounge(s):
 # Visitor map crop (756,116), oriented with the long glazing. Anchors
 # are fitted to the clear distance between the two window walls.
 def loc(x,y):
  return (((x-105)*.9703+(745-y)*.24192)/18.97-13.2,((745-y)*.9703-(x-105)*.24192)/20.4-14.65)
 for x,y in [(260,115),(92,414),(418,328),(457,491),(258,626),(384,598)]:
  grant_booth(s.child(*loc(x,y),polar(-.328)))
 for x,y in [(365,103),(321,150),(163,224),(108,280),(179,302),(440,412),(101,496),(334,655)]:
  a,b=loc(x,y)
  if y==655:a=.202  # leave the gallery approach clear
  grant_group(s.child(a,b,polar(.007)),3)
 for x,y in [(273,188),(377,179),(233,256),(408,252),(77,338),(131,566),
             (320,570),(474,564),(499,640),(387,684),(219,692),(146,691)]:
  grant_group(s.child(*loc(x,y),polar(pi/4)),4)
 # Window seats, with the small side tables between paired seats.
 for points,axis in [
  ([(112,133),(175,94),(197,79),(252,44)],-polar(.31)),
  ([(401,77),(408,98),(418,141),(431,198),(441,235),(456,299),(478,378),
    (494,450),(506,494),(519,534),(533,600),(540,639),(550,667),(556,707)],1j),
  ([(553,763),(512,762),(439,755),(400,755),(194,733),(152,733)],polar(-.314)),
  ([(102,636),(88,591)],-1j)]:
  for j,(x,y) in enumerate(points):
   a,b=loc(x,y)
   low_seat(s.child(a,b,axis*polar(.195 if j%2 else -.195)),'98684c' if j%3 else '435d69')
 for x,y in [(130,120),(217,63),(416,116),(441,200),(459,281),(488,399),(506,467),
             (520,512),(540,619),(548,686),(530,767),(422,761),(172,741),(87,617)]:
  a,b=loc(x,y)
  s.cylinder('Window table',a,b,.446,.362,.042,'916340','Wood')
  s.cylinder('Pedestal',a,b,.048,.062,.398,'474140')
 # Four curved runs at the two corners, away from the window study bar.
 for x,y,a,n in [(-10.25,9.844,1.465,4),(-8.072,11.25,.889,4),(6.304,15.744,-1.952,4),(9.152,16.054,1.793,5)]:
  for j in range(n):
   v=polar(a+(j-(n-1)*.5)*.492)
   q=s.child(x+1.284*v.real,y+1.284*v.imag,v*1j)
   q.box('Reading seat',0,0,.268,.488,.511,.169,'8a4543','SmoothPlastic',solid=True,cls='Seat')
   q.box('Curved lounge',0,0,.129,.641,.604,.298,'8a4543','SmoothPlastic')
   q.box('Lounge back',0,-.281,.398,.789,.164,.479,'783839','SmoothPlastic')
   q.cylinder('Foot',0,0,.03,.299,.107,'4f4239')

def reading_lights(s):
 # UCF photographs show the light well uninterrupted by low cross beams.
 # Keep the existing roof, clerestory and exterior glass. Fit the floating
 # panel field between the clerestory walls and hang the rings below it.
 s.box('Lantern reveal',0,0,4.574,12.914,17.263,.063,'27252a','SmoothPlastic')
 for j in range(10):
  x=(j-4.5)*1.283
  s.box('Cloud panel',x,0,4.518,1.218,17.142,.069,'d9d5d4','SmoothPlastic')
  for k in range(6):
   s.box('Ceiling joint',x,(k-2.5)*2.45,4.507,1.224,.035,.017,'423c3c','Metal')
 for side in (-1,1):
  s.box('Sky beam',side*6.881,0,3.131,.317,19.16,.514,'5b7688','Metal')
  s.box('Sky beam',0,side*9.284,3.131,13.592,.291,.514,'5b7688','Metal')
  for j in (-1,1):
   s.rod('Skylight brace',(6.611*side,9.258*j,3.557),(3.956*side,9.258*j,5.109),.102,'759399','Metal',False,.107)
 for x,y in [(-6.92,3.09),(-6.85,-5.16),(5.14,7.17),(5.08,-9.09)]:
  s.box('Reading pier',x,y,.025,.742,.756,3.516,'658093','SmoothPlastic',solid=True)
  s.box('Pier shoe',x,y,.032,.752,.766,.113,'48494c','Metal')
 for y in (-6.22,-.104,6.015):
  for x in (-4.75,.105,4.95):
   s.ring('Reading pendant',x,y,3.112,.917,.079,.094,'fff1d7','Neon',n=26)
   s.cylinder('Ring canopy',x,y,4.464,.261,.061,'c1bcbc','SmoothPlastic')
   for j in range(3):
    v=polar(j*2*pi/3)*.878
    s.rod('Pendant drop',(x+v.real,y+v.imag,3.192),(x+.087*v.real,y+.087*v.imag,4.48),.015,'999c98')
   glow(s.cylinder('Indirect light',x,y,3.193,.134,.029,white,'SmoothPlastic',Transparency=1),.925,25)
 # Acoustical tile and recessed oval coves beyond the lantern.
 for x,y,w,d in [(-10.01,-.476,5.974,24.601),(9.073,-.216,4.129,24.081),(-.92,-11.893,14.132,5.001),(.19,10.959,14.343,3.142)]:
  s.box('Slate soffit',x,y,3.164,w,d,.225,'495568','SmoothPlastic')
  for i in range(int(d/1.6)):
   s.box('Acoustic seam',x,y-d/2+.65+1.6*i,3.154,w,.025,.016,'34404c','Metal')
   if i%2==0:s.box('Perimeter wash',x,y-d/2+.924+1.6*i,3.139,min(2.636,w-.421),.068,.029,'fff3de','Neon')
 for x,y,d in [(-10.094,-6.164,4.22),(-9.634,3.82,4.878),(8.624,4.92,4.159),(2.541,-11.886,4.436)]:
  s.cylinder('Light rim',x,y,3.102,d,.081,'ffe9c3','Neon')
  s.cylinder('Cove',x,y,3.067,d-.182,.088,'dbd1bf','SmoothPlastic')
  for i in (-1,0,1):s.box('Cove seam',x+.93*i,y,3.059,.033,d-.211-.546*abs(i),.019,'393638','Metal')
  glow(s.cylinder('Ceiling wash',x,y,3.043,.162,.033,'fff6d7','Neon'),.723,19)

def library405(site):
 s=site.child(17.1,130.4,polar(14*pi/180))
 # Cover the diagonal floor all the way from the gallery to the north glass.
 for i in range(12):
  x=-12.144+2.025*i
  bottom=-18.586-.319*x
  top=16.626+.329*x
  s.box('Grant carpet',x,(bottom+top)/2,.003,2.025,top-bottom,.022,'655a58','SmoothPlastic')
 for x,y,w,d in [(-3.669,-.842,4.466,11.553),(.375,-.958,3.622,13.176),(4.034,-1.065,3.696,14.674)]:
  s.box('Grant plum',x,y,.024,w,d,.023,'702453','SmoothPlastic')
 # Freestanding lamps inside the group seating, clear of the main route.
 for x,y in [(1.727,-10.867),(-5.826,5.196),(6.284,2.684)]:
  s.cylinder('Reading floor lamp',x,y,.038,.422,.033,'a38b6b')
  s.cylinder('Brass standard',x,y,.069,.026,1.769,'b39c73')
  s.cylinder('Grant linen',x,y,1.458,.592,.408,'eee1c5','SmoothPlastic')
  glow(s.cylinder('Linen diffuser',x,y,1.453,.541,.021,'ffe8bd','Neon'),.37,9)
 # Table lengths step out from the center of the field.
 for x,y,n in [(-4.061,-1.007,8),(.126,-1.037,10),(3.739,-1.011,12)]:
  grant_table(s.child(x,y),n)
 for x,y,a in [(-.341,10.612,0),(-7.953,-9.456,-.947),(5.316,-15.516,.313)]:
  grant_table(s.child(x,y,polar(a)),6,.692,True)
 grant_lounge(s)
 reading_lights(s)
 grant_walls(s)

def grant_walls(s):
 # Red reveals between the lit wood display piers. No changes to the
 # floor-to-ceiling exterior glass or the perimeter window positions.
 for side,x,ys in [(-1,-12.763,[-12.385,-4.895,1.627,7.963]),(1,11.016,[-18.76,-11.634,-4.108,3.902,9.64,15.413])]:
  for i,y in enumerate(ys):
   q=s.child(x,y,1j*side)
   q.box('Merlot return',0,-.136,.052,2.357,.093,3.449,'682937','SmoothPlastic')
   q.box('Author case',0,0,.036,1.231,.258,3.428,'965d36','Wood')
   q.box('Case reveal',0,.142,.472,1.018,.034,1.007,'3e2d26','Wood')
   for k in range(3):
    q.box('Display shelf',0,.184,.475+.331*k,1.047,.232,.026,'a97549','Wood')
    for j in range(6):
     q.box('Publication',-.413+.132*j,.197,.503+.331*k,.116,.132,.231+.023*((i+k+j)%4),('624638','877053','314555','ba9c6c','494b4c')[(i+j+2*k)%5],'SmoothPlastic')
   q.box('Return vent',0,.141,2.245,.599,.033,.237,'382d29')
   light=q.box('Case light',0,.202,3.053,.88,.076,.041,'ffe1ac','Neon')
   glow(light,.724,7.5)
 for a,b in [((-12.88,-14.493),(-4.45,-17.351)),((-.639,-18.593),(11.066,-22.433))]:
  v=complex(*b)-complex(*a)
  t=s.child(*xy(complex(*a)+v*.5),v)
  t.box('Reading room wall',0,0,.011,abs(v),.171,3.458,'733345','SmoothPlastic',solid=True)
  t.box('Reading baseboard',0,.092,.037,abs(v),.043,.116,'51333a','Metal')
  t.box('Picture rail',0,.09,2.992,abs(v),.068,.068,'bd9768','Wood')
 q=s.child(-2.544,-17.972,polar(-.315))
 q.box('Reading header',0,0,2.613,4.033,.282,.853,'6f303e','SmoothPlastic')
 q.label('Reading room','405    READING ROOM',0,-.164,2.78,3.125,.314,'f1e2cf',face='Back')
 q.box('Quiet sign',1.41,.927,.094,.633,.068,1.341,'231e26','SmoothPlastic')
 q.label('Quiet message','Peace &\nQuiet &\nSilence &\nStudy.',1.41,.887,.528,.49,.668,'efeadb',face='Back')
 for k in (-1,1):
  q.box('Sign post',1.41+k*.309,.927,.025,.038,.049,1.423,'241f22','Metal')
  q.box('Sign foot',1.41+k*.309,.927,.025,.063,.61,.044,'241f22','Metal')


def arc_sofa(s,x,y,angle,count,*,outward=False):
 # The Union entrance has both wrap-around and concave upholstered bays.
 # The backs share one curved line, even on the outside of the S.
 for j in range(count):
  v=polar(angle+(j-(count-1)*.5)*pi/7)
  direction=1 if outward else -1
  r=1.295+direction*.248
  q=s.child(x+r*v.real,y+r*v.imag,-1j*direction*v)
  width=.457*(r+.286)
  q.box('Curved banquette',0,0,.155,.45*(r-.286),.536,.285,'71213b','SmoothPlastic',
        solid=True,cls='Seat',CanTouch=False,Transparency=1,CastShadow=False)
  q.box('Cushion',0,0,.176,width,.597,.264,'71213b','SmoothPlastic')
  q.box('Upholstered deck',0,.004,.131,width-.016,.597,.162,'691934','SmoothPlastic')
  q.cylinder('Sofa glide',0,.212,.042,.049,.116,'807769')
  q.cylinder('Sofa glide',0,-.226,.042,.049,.116,'807769')
  # Split the curved front and back into shorter chords. The rolled
  # leading edge and narrow patterned faces continue between seats.
  for k in (-1,1):
   a=v*polar(k*pi/28)
   u=s.child(x+1.295*a.real,y+1.295*a.imag,-1j*direction*a)
   lip=.587
   span=.226*(1.295+direction*lip)
   u.box('Seat fascia',0,lip-.093,.161,span,.182,.26,'731b35','SmoothPlastic')
   u.rod('Waterfall seam',(-span/2,lip-.022,.387),(span/2,lip-.022,.387),.096,'83243f','SmoothPlastic')
   u.rod('Candy stripe',(0,.022,.413),(0,-.045,.929),.165,'782344','SmoothPlastic',False,.306)
   u.rod('Burgundy piping',(-.148,-.045,.928),(.148,-.045,.928),.037,'6b1b38','SmoothPlastic')
  if j in (0,count-1):
   a=(-1 if j==0 else 1)*(-direction)
   q.box('Low bolster',a*(width*.5-.064),.023,.428,.131,.561,.159,'812342','SmoothPlastic')
   q.rod('Bolster welt',(a*(width*.5-.064),-.235,.584),(a*(width*.5-.064),.305,.584),.122,'922941','SmoothPlastic')

def scoop(s,x,y,u,tone='9a984e'):
 # Splayed legs and a low, continuous tub back, as in the UCF desk photo.
 q=s.child(x,y,u)
 q.box('Lounge seat',0,0,.369,.589,.499,.091,tone,'SmoothPlastic',solid=True,cls='Seat',CanTouch=False)
 q.ball('Oval cushion',0,.018,.416,.781,.684,.147,tone,'SmoothPlastic')
 q.ball('Upholstered shell',0,-.007,.362,.808,.695,.171,tone,'SmoothPlastic')
 for a in (-1,1):
  for b in (-1,1):
   q.rod('Splayed leg',(.29*a,.259*b,.036),(.224*a,.19*b,.331),.042,'a47745','Wood')
 for i in range(-3,4):
  w=q.child(0,0,polar(i*.458))
  top=.816-.013*i*i
  w.rod('Tub shell',(0,-.305,.369),(0,-.389,top-.035),.098,tone,'SmoothPlastic',False,.195)
  w.ball('Rolled upholstery',0,-.389,top-.039,.236,.115,.116,tone,'SmoothPlastic')

def lobby_group(s,x,y,angle,n):
 t=s.child(x,y,polar(angle))
 t.cylinder('Lounge table',0,0,.53,.947,.045,'805431','Wood',solid=True)
 t.cylinder('Table foot',0,0,.04,.518,.026,'41382e','Metal')
 t.cylinder('Pedestal',0,0,.045,.074,.504,'493a31')
 for i in range(n):
  a=polar(2*pi*i/n)
  scoop(t,a.real*1.05,a.imag*1.05,a*1j,'807637' if i%2 else '737238')

def circulation(s):
 # UCF visitor map at the Union entrance. Preserve the approach to
 # the gates at x=0, with the S lounge and Access Services to the east.
 for x in (-2.55,2.55):
  s.box('Portal pedestal',x,107.445,.063,.104,.63,1.46,'b4bdc0','Metal',solid=True)
  s.box('Reader',x,107.424,1.204,.153,.559,.187,ink,'Metal')
  s.box('Lamp',x,107.443,1.531,.099,.398,.025,'f7f4db','Neon')
 s.box('Entry brick',-.107,108.857,.015,8.75,2.597,.028,'a47b5c','Brick')
 s.box('Lobby linoleum',5.683,97.782,.001,21.806,19.551,.017,'d5ba91','SmoothPlastic',CastShadow=False)
 # Tapered rug ends under the ceiling clouds. The fine heathered
 # pattern is applied in Finishes with a dark solid fallback.
 for x,y,w,d in [(5.39,94.727,7.114,7.51),(5.56,102.935,6.919,7.048),(-2.671,100.421,5.31,9.709)]:
  s.box('Lounge field',x,y,.019,w,d,.021,'342938','SmoothPlastic',Transparency=1,CastShadow=False)
  # Underlay keeps the grouping legible on devices without image support.
  s.ball('Lounge radius',x,y,.018,w*.776,d*.85,.037,'342938','SmoothPlastic',CastShadow=False)
 # Two facing half circles turn into one another at the S. The
 # upholstered exterior of the lower bend wraps the cobalt pier.
 arc_sofa(s,4.613,94.771,pi*1.235,8,outward=True)
 arc_sofa(s,6.786,96.122,pi*.219,7)
 arc_sofa(s,5.941,103.947,.125,9)
 arc_sofa(s,-2.418,102.703,pi*.941,7)
 lobby_group(s,4.537,99.156,-.27,3)
 lobby_group(s,7.22,101.327,.336,3)
 lobby_group(s,-2.823,97.75,.54,2)
 lobby_group(s,11.675,90.015,0,2)
 for x,y in [(8.73,105.562),(-3.55,95.056),(4.613,94.771),(8.689,90.96),(21.39,102.435)]:
  s.box('Blue pier',x,y,0,.698,.724,3.435,'103c93','SmoothPlastic',solid=True)
  s.box('Pier base',x,y,0,.714,.746,.111,'2b2d39','Metal')
 service_counter(s)
 lobby_ceiling(s)

def service_counter(s):
 # Pale millwork, open holds shelving and a lower accessible section at
 # the north end. The staff access leaf is closed and has no room behind it.
 s.box('Circulation back wall',17.274,99.936,0,.281,18.517,3.405,'897d71','Concrete',solid=True)
 s.box('Case backing',17.092,98.062,.099,.122,12.205,2.248,'573d26','Wood')
 for i in range(12):
  y=92.003+i*1.009
  s.box('Case divider',16.805,y,.075,.547,.035,2.294,'926940','Wood')
  for k in range(6):
   s.box('Hold shelf',16.808,y+.505,.114+.443*k,.563,1.02,.033,'b78a54','Wood')
   if k<5 and (i*7+k*3)%11<3:
    for j in range(3+(i+k)%3):
     s.box('Hold volume',16.774,y+.15+.084*j,.148+.443*k,.299,.079,.291+.036*((i+k+j)%3),('7b4f3e','314552','a99375','bdb19c','4d6262')[(i+2*k+j)%5])
  s.box('Cubby marker',16.528,y+.035,1.807,.02,.115,.065,'e6dfc6')
 s.box('Case divider',16.805,104.111,.075,.547,.035,2.294,'926940','Wood')
 s.box('Staff frame',17.042,105.389,.012,.16,1.312,2.327,'232328','Metal')
 s.box('Staff door',16.96,105.389,.036,.052,1.168,2.222,'686458','Wood')
 s.box('Staff vision panel',16.923,105.389,.714,.027,.973,1.431,'849596','Glass',Reflectance=.085)
 s.box('Lever',16.882,105.872,1.004,.114,.142,.042,'d2ccb8','Metal')
 s.box('Service soffit',16.684,99.958,2.393,.867,18.367,.986,'908b82')
 s.label('Service shadow','Circulation',16.231,99.396,2.409,6.72,.556,'493e36',axis=1j)
 s.label('Service name','Circulation',16.214,99.42,2.428,6.72,.556,'f6f7fa',axis=1j)
 # Chord widths follow the *outside* of the ellipse, closing the old gaps.
 # Keep the worktop continuous across the grain changes in the boards.
 def edge(j,offset):
  a=pi+.99*pi*(j/24-.5)
  return complex(16.761+(6.285+offset)*cos(a),99.838+(7.927+offset)*sin(a))
 timber=('8e552d','965e38','915c35','a46d43','935d35','9c653a','8d562e')
 for j in range(24):
  a,b=edge(j,0),edge(j+1,0)
  t=s.child(*xy((a+b)*.5),b-a)
  w=abs(b-a)
  h=.769 if j<4 else 1.069
  t.box('Circulation counter',0,0,.045,w+.069,.814,h-.079,'73482c','Wood',solid=True)
  t.box('Maple top',0,0,h-.048,w+.081,.957,.061,'a06e46','Wood')
  t.box('Recessed toe',0,-.404,.024,w+.072,.032,.085,'604329','Wood')
  for k in range(5):
   t.box('Maple stave',(k-2)*(w+.073)/5,-.409,.106,(w+.073)/5,.035,h-.153,timber[(j*2+k*3)%7],'Wood')
  if j in (6,11,16,20):
   t.box('Desk stand',0,.207,h,.209,.184,.201,'404147','Metal')
   t.box('Desk monitor',0,.211,h+.184,.521,.063,.307,'1c2024')
   t.box('Scanner',.374,.036,h+.015,.124,.181,.105,'303233')
  if j==14:
   t.box('Return surround',0,-.433,.794,.557,.028,.171,'4e3e28','Metal')
   t.box('Book return slot',0,-.449,.814,.478,.019,.109,'181715')

def lobby_ceiling(s):
 # The dark plenum above the teal blades and the luminous, D-ended
 # islands are prominent even from the entry turnstiles.
 s.box('Open plenum',5.549,98.158,3.403,21.563,19.766,.04,'191b23','SmoothPlastic')
 for i in range(36):
  y=88.752+i*.537
  x=5.384+.311*cos(i*.438)
  w=20.45-.985*cos(i*.46)
  if y>105:w-=1.8
  z=3.057+.104*sin(i*.505)
  s.box('Felt baffle',x,y,z,w,.043,3.406-z,'12313d' if i%5 else '132c37','SmoothPlastic')
  if i%3==0:
   for j in range(4):
    xx=-2.232+j*4.871+(i%2)*1.044
    s.cylinder('Track head',xx,y+.241,2.999,.123,.398,'282831')
    s.cylinder('Track lens',xx,y+.241,2.991,.109,.018,'fff4dd','Neon')
 for x in (-2.86,2.164,6.831,10.852,14.924):
  s.box('Cross channel',x,98.241,3.306,.054,18.798,.048,'353941','Metal')
 for x,y,w,d,side in [(5.51,94.205,4.831,3.051,-1),(3.953,103.779,7.651,3.455,1),
                      (12.91,98.82,5.531,4.053,0),(12.678,105.677,4.953,2.689,0)]:
  z=2.817
  q=s.child(x,y)
  q.box('Acoustic raft',0,0,z,w,d,.106,'e6e2db','SmoothPlastic')
  if side:q.cylinder('Curved raft end',side*w/2,0,z+.002,d,.101,'e6e2db','SmoothPlastic')
  glow(q.cylinder('Downlight',0,0,z-.021,.143,.026,'fffbee','Neon'),.53,20)
  for k in (-1,1):
   q.box('Recessed strip',0,k*d*.316,z-.012,w-.439,.073,.019,'fffdf6','Neon')
   q.box('Raft joint',0,k*d*.146,z-.006,w,.016,.015,'918d83','Metal')
   q.box('Vent frame',k*w*.312,.095,z-.018,.477,.391,.026,'adaaa1','Metal')
   for j in (-1,0,1):
    q.box('Air slot',k*w*.312,.095+j*.089,z-.025,.369,.027,.016,'706e67','Metal')
 for x,y in [(3.76,98.574),(14.627,95.587),(15.177,102.724),(-2.44,101.568)]:
  glow(s.cylinder('Lobby light',x,y,3.113,.157,.068,'fff3d8','Neon'),.701,23)


def shelving(s,x,y,n=1,angle=0):
 for i in range(n):
  t=s.child(x,y,polar(angle)).child((i-(n-1)/2)*1.979,0)
  t.box('Stacks',0,0,.024,.599,4.96,2.102,'a06d49','Wood',solid=True)
  def p(*a,CanCollide=False,**kw):t.box(*a,solid=CanCollide,**kw)
  for j in range(5):
   library_rooms.spines(p,0,0,j)
   t.box('Volumes',0,0,.191+j*.379,.701,4.88,.312,[blue,'89906d','9f5541','d3b384','5d4957'][j],'SmoothPlastic')
  for a in (-1,1):t.box('Shelf end',0,a*2.479,.021,.756,.072,2.104,'b9a276','Wood')

def unfiltered(s):
 # Barnie's design rendering, not an as-built survey. Keep the service bar
 # within the existing visitor-plan zone and the central walk unobstructed.
 from union_space import broadleaf
 from union_dining import register
 b=s.box
 maple='d9b68b'; brass='bc924e';porcelain='f9f3e7';steel='b8bbba'
 b('Bar wall',12.57,7.213,0,11.53,.245,3.433,'ede6d6','Concrete',solid=True)
 b('Cafe tile',12.57,10.116,.007,11.396,5.613,.023,'c4b9a4','Pavement')
 b('Coffee wall',12.57,7.345,1.299,11.49,.033,2.131,'a4886c','Fabric')
 rng=Random(225)
 # Broad dark roast motifs, including a narrow curved split in each bean.
 for j in range(3):
  for k in range(13):
   x=7.477+k*.851+.201*(j%2)
   z=1.692+.645*j+rng.uniform(-.092,.082)
   if j==0 and abs(x-12.575)<1.7:continue
   v=polar(rng.uniform(-1.19,1.19))
   def point(a,h,d):
    p=complex(x,z)+v*complex(a,h)
    return p.real,d,p.imag
   o=s.rod('Coffee bean',point(-.359,0,7.375),point(.359,0,7.375),.421,'644d3d','SmoothPlastic',False,.041)
   o['Children']=[dict(ClassName='SpecialMesh',Name='Bean',Properties=dict(MeshType='Sphere'))]
   for a,h,c,H in ((-.316,0,-.052,.028),(-.052,.028,.149,-.031),(.149,-.031,.315,0)):
    s.rod('Split',point(a,h,7.399),point(c,H,7.399),.035,'a4886c','SmoothPlastic')
 for side,words in [(-1,('COLD BREW','ICED COFFEE','ICED LATTE','TEA')),(1,('COFFEE','ESPRESSO','LATTE','CAPPUCCINO'))]:
  x=12.57+side*2.137
  b('Menu frame',x,7.451,2.151,3.317,.076,1.021,brass,'Metal')
  b('Menu',x,7.502,2.19,3.229,.036,.936,porcelain)
  for j,word in enumerate(words):
   z=2.88-.197*j
   s.label('Drink',word,x+.754,7.543,z,1.332,.136,'574434')
   b('Menu rule',x,7.531,z-.029,3.033,.017,.015,'baac93')
   for k in range(2):b('Description',x-.7,7.541,z+.031+.055*k,1.331-.093*((j+k)%4),.018,.021,'817366')
  for z in (1.419,1.972):
   b('Cup shelf',12.57+side*4.828,7.609,z,1.627,.516,.042,maple,'Wood')
   for j in range(7):
    s.cylinder('Stoneware',12.57+side*(4.202+j*.209),7.723,z+.043,.131,.141,porcelain if j%3 else '57514d')
 b('Lettering ground',12.57,7.401,1.396,3.583,.054,.727,'705344','Wood')
 s.label('Coffee name','un-FILTERED',12.57,7.45,1.728,3.487,.371,'a6dbda')
 s.label('Coffee roaster','FUELED BY   B A R N I E ’ S',12.57,7.45,1.481,2.69,.164,porcelain)
 b('Prep cabinet',12.57,7.862,.031,11.205,.864,.879,maple,'Wood',solid=True)
 b('Prep counter',12.57,7.864,.913,11.273,.913,.071,porcelain,'Marble')
 b('Coffee bar',12.478,12.045,.037,10.753,.924,1.041,'997248','Wood',solid=True)
 b('Stone top',12.478,12.045,1.072,10.979,1.022,.098,'eee9e1','Marble')
 for i in range(15):b('Oak front',7.49+.712*i,12.533,.176,.702,.058,.887,maple,'Wood')
 b('Counter glow',12.478,12.571,1.047,10.692,.038,.028,'ffe9b5','Neon')
 # Two flat oval rafts, thin cables and spun brass dome lights.
 for x in (9.777,15.178):
  s.ball('Acoustic oval',x,10.811,3.426,6.343,4.731,.267,'ede9e2','SmoothPlastic')
 for i,x in enumerate((7.858,10.146,12.478,14.81,17.098)):
  s.cylinder('Pendant stem',x,11.738,2.533,.023,.889,brass)
  s.ball('Spun brass',x,11.738,2.439,.491,.491,.324,'bc914c','Metal')
  s.cylinder('Pendant lip',x,11.738,2.338,.501,.103,brass)
  o=s.cylinder('Diffuser',x,11.738,2.329,.468,.027,'fff1c8','Neon')
  if i%2==0:glow(o,1.965,20)
 # Espresso hardware and paper cup stacks set against the back bar.
 def espresso(x,y,z):
  t=s.child(x,y,z=z)
  t.box('Drip tray',0,0,0,1.282,.606,.064,steel,'Metal')
  t.box('Backplate',0,-.213,.059,1.273,.197,.581,ink,'Metal')
  for side in (-1,1):
   t.box('Machine end',side*.614,0,.052,.072,.577,.557,steel,'Metal')
   t.rod('Wand',(side*.51,.186,.377),(side*.54,.291,.14),.026,steel)
  t.box('Machine fascia',0,0,.393,1.291,.611,.252,steel,'Metal')
  for j in [-1,0,1]:
   a=j*.329
   t.cylinder('Group',a,.129,.315,.164,.088,ink)
   t.rod('Filter handle',(a,.162,.341),(a+.081,.434,.314),.046,ink)
   t.box('Controls',a,.311,.499,.19,.021,.083,'353d42')
   for k in (-1,0,1):t.rod('Button',(a+k*.058,.321,.539),(a+k*.058,.34,.539),.027,'eeefdd','Neon')
   t.cylinder('Cup',a,.133,.066,.122,.124,porcelain)
  for j in range(6):t.cylinder('Demitasse',-.479+.193*j,.109,.648,.124,.105,porcelain)
 espresso(13.591,8.01,.985)
 espresso(16.714,11.929,1.171)
 for i in range(5):
  x=15.138+i*.189
  h=.257+.042*(i%3)
  s.cylinder('Stack',x,11.992,1.17,.131,h,porcelain)
  for j in range(4):s.cylinder('Rolled rim',x,11.992,1.17+h-j*.041,.149,.019,'c3bcae')
 register(s.child(0,0,-1),-13.93,-12.14,1.172)
 for i,x in enumerate((7.371,17.627)):broadleaf(s,x,12.029,1.172,.174,.768,'e2ded7',22+i)
 # Freestanding retail island facing the room. Narrow steel supports, coffee
 # bags and ceramic mugs match the scale of the customer's counter.
 t=s.child(10.861,13.031)
 t.box('Recessed kick',0,0,.018,5.159,.47,.102,'8e6948','Wood')
 t.box('Merchandise cabinet',0,0,.119,5.231,.549,.431,maple,'Wood',solid=True)
 for j in range(7):
  x=(j-3)*.743
  for k in (0,1):
   t.box('Birch drawer',x,.283,.128+.209*k,.734,.037,.199,'e2c19a','Wood')
   t.box('Drawer pull',x,.312,.231+.209*k,.526,.033,.022,'80796d','Metal')
 for x in (-2.131,0,2.131):t.box('Shelf upright',x,-.019,.54,.035,.032,.904,matte,'Metal')
 for z in (.923,1.409):t.box('Display ledge',0,0,z,4.536,.401,.036,'c1a47c','Wood')
 for j in range(23):
  x=(j-11)*.218
  c='272624' if abs(j-11)>6 else ('f3eee0' if 9<=j<=13 else 'dbbc83')
  t.box('Coffee bag',x,.109,.551,.191,.157,.302,c,'Fabric')
  t.box('Fold',x,.109,.852,.184,.049,.035,c,'Fabric')
  t.rod('Bag seal',(x,.186,.676),(x,.205,.676),.098,'4a4238' if c!='272624' else 'd9b97c')
 for j in range(5):
  x=(j-2)*.209
  t.box('Dark roast',x,0,1.447,.19,.156,.301,'262324','Fabric')
  t.label('Blend','UCF',x,.099,1.543,.153,.084,'e5bd7b')
 for j in range(4):
  for k in range(4):
   x=-2.089+j*1.181+.199*k
   t.cylinder('Ceramic cup',x,.067,.96,.138,.156,porcelain)
   t.cylinder('Cup interior',x,.067,1.111,.112,.016,'beb6a5')
   t.rod('Handle',(x+.056,.067,1.063),(x+.109,.067,1.047),.032,porcelain)
   t.rod('Handle',(x+.109,.067,1.047),(x+.054,.067,.991),.027,porcelain)
 for j in (-1,1):broadleaf(t,1.834*j,0,1.447,.134,.494,'ebdfc8',31+j)
 # Hexagonal-look inset band at the till and pale wood on the seating side.
 for j in range(22):
  x=13.694+j*.184
  for off in [-1,1]:
   s.rod('Tile edge',(x,12.617,.047),(x+.094,12.617+off*.156,.047),.019,'6e6761')
   s.rod('Tile edge',(x+.094,12.617+off*.156,.047),(x+.184,12.617,.047),.019,'6e6761')
 for i in range(12):
  b('Maple boards',12.526,13.312+.624*i,.006,11.042,.622,.026,['cdaf87','cfb492','ccb394'][i%3],'Wood')

def libtech(s):
 # The UCF visitor plan fixes the service zone. WFU's 2023 visit shows three
 # overhead LCDs, warm wall panels and four graphite device carts below.
 t=s.child(-15.733,13.989,-1j)
 b=t.box
 s.box('Lending room',-20.757,13.28,.004,14.085,22.592,.025,'626873','Fabric')
 b('Technology desk',0,0,.024,9.939,1.183,1.068,'a7825f','Wood',solid=True)
 b('Service ledge',0,0,1.079,10.11,1.386,.112,white,'Marble')
 b('Loan wall',0,-9.002,0,19.88,.29,3.481,'c5b499','Concrete',solid=True)
 b('Kickplate',0,.605,.037,9.94,.051,.142,'4c413a','Metal')
 b('Reveal',0,.623,1.023,9.951,.044,.058,'594e43','Metal')
 for i in range(11):
  x=(i-5)*.901
  b('Oak face',x,.602,.181,.89,.048,.839,'bc9569','Wood')
  for z in (.236,.944):
   t.rod('Stand off',(x,.634,z),(x,.664,z),.033,'d6cbb7')
 b('Service plate',0,.681,.273,3.399,.073,.654,'353435','Metal')
 t.label('Desk name','TECHNOLOGY LENDING',0,.738,.47,3.099,.225,'f4dc9a')
 b('Gold line',0,.727,.367,3.045,.019,.032,'f1b841','Metal')
 for j in range(6):
  x=5.938-j*2.294
  b('Locker',x,-8.21,.056,2.192,.941,1.925,'545e69','Metal')
  for k in range(6):
   h=.143+.279*k
   b('Equipment drawer',x,-7.736,h,2.025,.045,.237,'909392','Metal')
   b('Inset pull',x,-7.695,h+.099,.366,.043,.047,ink,'Metal')
 for j in (-1,0,1):
  x=j*1.861
  for k in (-1,1):t.cylinder('Mount',x+k*.683,-3.21,3.152,.041,.31,ink)
  b('Lending display',x,-3.19,2.128,1.858,.088,1.069,'151a1e','Metal')
  b('LCD panel',x,-3.133,2.164,1.786,.032,.992,'263845' if j==-1 else 'aad6de','SmoothPlastic')
  if j==-1:
   b('Name strip',x,-3.111,2.843,1.772,.023,.306,'bbe3ea')
   t.label('Technology lending','LibTECH',x+.294,-3.08,2.865,1.067,.246,'203847')
   t.label('Desk subtitle','Technology\nLending Desk',x-.571,-3.08,2.853,.493,.271,'23343a')
   t.label('Welcome','Welcome!',x,-3.077,2.484,1.542,.293)
   t.label('Assistance','How may we assist you?',x,-3.077,2.219,1.592,.167)
   continue
  for i in range(8):
   a=x+(1.5-i%4)*.437
   z=2.19+i//4*.476
   b('Display card',a,-3.103,z,.423,.022,.457,'cfecf0')
   col=('386792','467958')[j]
   b('Equipment key',a,-3.079,z+.018,.384,.026,.087,col)
   word=('Laptops','Tablets','Cameras','Audio','Chargers','Drives','Adapters','Cables')[i]
   t.label('Catalog item',word,a,-3.052,z+.019,.365,.08)
   if i<4:
    b('Device',a,-3.078,z+.159,.287,.026,.208,ink)
    b('Screen graphic',a,-3.059,z+.182,.239,.02,.162,('668baa','859ac6','525253','678992')[i])
    b('Stand graphic',a,-3.078,z+.124,.342,.02,.029,matte)
   else:
    t.rod('Cord',(a-.049,-3.077,z+.161),(a+.079,-3.077,z+.364),.024,ink)
    for end,h in [(-.049,.133),(.079,.327)]:b('Plug',a+end,-3.079,z+h,.081,.024,.071,matte)
 # Four roll-away charge carts and the open bays between their doors.
 for i in range(4):
  x=(i-1.5)*1.314
  for end in (-1,1):t.rod('Caster',(x+end*.491,-3.487,.12),(x+end*.491,-3.374,.12),.153,'303032')
  b('Charging cart',x,-3.864,.178,1.243,.797,1.026,'333334','Metal')
  b('Cart top',x,-3.857,1.189,1.285,.872,.061,'626162','Metal')
  b('Charge slot',x+.218,-3.445,.298,.641,.055,.829,'191e1f')
  b('Slide',x+.218,-3.374,.691,.644,.103,.029,'b7b5aa','Metal')
  for j in range(6):
   for z in (.341,.739):
    b('Laptop edge',x-.036+j*.101,-3.394,z,.043,.077,.309,'65686a','Metal')
  b('Cart handle',x-.297,-3.403,.566,.054,.175,.379,'a59f95','Metal')
  b('Cart label',x,-3.396,1.195,.191,.03,.041,'6da28f')
 for j in range(4):
  x=3.414-j*2.256
  b('Terminal base',x,0,1.192,.369,.304,.047,matte,'Metal')
  b('Terminal arm',x,0,1.234,.091,.083,.257,matte,'Metal')
  b('Loan terminal',x,0,1.375,.602,.11,.374,ink)
  b('Rear cover',x,.055,1.433,.419,.058,.257,'44464a')
  b('Monitor',x,-.059,1.407,.551,.017,.304,'477c89')
  b('Keyboard',x,-.361,1.192,.46,.193,.038,ink)
  b('Reader',x+.486,.084,1.192,.195,.23,.066,'383538')
  t.rod('Scanner grip',(x+.488,.092,1.241),(x+.458,.19,1.394),.053,ink)
  b('Scanner',x+.458,.179,1.372,.123,.137,.088,ink)
  b('Lens',x+.458,.25,1.391,.087,.019,.049,'8a4642','Glass')
  # Small staff chairs set behind the counter.
  u=t.child(x,-1.357)
  u.cylinder('Pedestal',0,0,.071,.073,.567,matte)
  u.ball('Task chair',0,0,.634,.617,.559,.148,'394558','Fabric')
  u.ball('Chair back',0,-.234,.954,.581,.155,.666,'455570','Fabric')
  for k in range(5):
   v=polar(k*2*pi/5)*.304
   u.rod('Foot',(0,0,.146),(*xy(v),.081),.036,ink)
   u.ball('Wheel',*xy(v),.069,.089,.072,.087,ink,'SmoothPlastic')
 for x in (-3.619,0,3.619):
  b('Task rail',x,-.127,3.296,3.254,.363,.117,'827e76','Metal')
  glow(b('Desk light',x,-.127,3.283,3.198,.271,.024,'fff8df','Neon'),1.441,19)
 for x in (-3.021,3.021):
  glow(b('Storage light',x,-5.641,3.336,3.642,.527,.064,'fff6e6','Neon'),1.49,21)

def study_table(s,x,y):
 from union_dining import chair as shell_chair
 t=s.child(x,y)
 t.box('Oak top',0,0,.735,3.225,1.154,.066,'c5a57c','Wood',solid=True)
 for a in [-1,1]:
  for d in [-1,1]:
   t.rod('Trestle foot',(a*1.387,d*.471,.033),(a*1.387,d*.293,.751),.057,ink,'Metal',False)
   shell_chair(t,a*.829,d*.856,-d,'436270' if a==d else '725244','Café chair')
  t.box('Power socket',a*.78,0,.797,.348,.11,.037,matte,'Metal')
  for j in [-1,1]:t.box('Outlet',a*.78+j*.083,0,.828,.069,.066,.016,ink)
 u=t.child(.725,-.28,polar(.183))
 u.box('Laptop base',0,0,.804,.393,.237,.022,'bfc1bd','Metal')
 u.box('Laptop keys',0,.021,.822,.346,.131,.017,'424442')
 u.rod('Laptop lid',(0,.117,.818),(0,.173,1.061),.024,'9d9f9d','Metal',False,.396)
 u.rod('Laptop glass',(0,.097,.832),(0,.154,1.045),.017,'345168','Glass',False,.374)
 for i,col in enumerate(('314355','e2d3b8','a66a47')):
  t.box('Notebook',-1.032,.236,.803+i*.041,.301,.227,.04,col,axis=polar(i*.231))
 t.cylinder('Paper cup',-.616,.238,.805,.102,.161,'e0cdaf')
 t.cylinder('Sip lid',-.616,.238,.963,.115,.022,ink)

def arrivals(s):
 from union_dining import chair as shell_chair
 unfiltered(s)
 for y in (4.138,11.51,17.924):
  for x in (4.178,21.512,26.457):
   bistro(s,x,y,.447)
   for a in range(3):
    v=polar(2*pi*a/3)
    shell_chair(s,x+v.real*.892,y+v.imag*.892,1j*v,('805544','425b63','bb8957')[a],'Café chair')
 for x in (9.278,15.021):
  study_table(s,x,17.85)
 libtech(s)
 from hitt_knowledge import south_study
 start=len(s.parts)
 south_study(s)
 for seat in s.parts[start:]:
  if seat['ClassName']=='Seat':seat['Properties']['CanTouch']=False

def collective(s,f):
 import hitt_program as program
 # Open work zones interspersed with reading bays. Keep the center spine clear.
 if f==1:
  for x,y,n in [(-11,53,4),(-13,61,6),(-13,69,6),(-11,77,5),(13,54,7),(13,62,7),(13,70,7),(14,78,6)]:
   shelving(s,x,y,n,pi/4)
  sign(s,'GENERAL COLLECTION',-.13,60.014,2.631,7.133)
  for x in (-10,17):
   s.box('Exhibit case',x,46,.041,4.854,1.104,.915,wood,'Wood',solid=True)
   s.box('Exhibit glazing',x,46,.964,4.85,1.085,.457,'b7d7e1','Glass',Transparency=.579)
   for k in range(-2,3):s.box('Document',x+.847*k,46,.964,.671,.774,.031,white)
  program.instruction(s)
  sign(s,'GROUP STUDY',6.454,103.581,2.566,6.03)
  return
 if f==2:
  arrivals(s)
  circulation(s)
  import hitt_knowledge
  hitt_knowledge.commons(s)
 elif f==3:
  first_new=len(s.parts)
  program.commons360(s)
  import hitt_third
  hitt_third.north(s)
  hitt_third.west(s)
  # Use explicit Sit prompts along the many narrow study aisles.
  for seat in s.parts[first_new:]:
   if seat['ClassName']=='Seat':seat['Properties']['CanTouch']=False
 elif f==4:
  first_new=len(s.parts)
  program.study_bays(s)
  program.silent(s)
  program.quiet_north(s)
  for seat in s.parts[first_new:]:
   if seat['ClassName']=='Seat':seat['Properties']['CanTouch']=False
  program.solarium(s)
  program.gallery(s)
  library405(s)
 elif f==5:
  first_new=len(s.parts)
  program.fifth(s)
  for seat in s.parts[first_new:]:
   if seat['ClassName']=='Seat':seat['Properties']['CanTouch']=False
