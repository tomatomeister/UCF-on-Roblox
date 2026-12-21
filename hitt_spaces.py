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
def lamp(s,x,y,h):
 s.cylinder('Reading lamp foot',x,y,h,.195,.019,'695747')
 s.cylinder('Lamp stem',x,y,h,.029,.392,'806d56')
 s.cylinder('Linen shade',x,y,h+.323,.29,.284,'f7ecd2','SmoothPlastic')
 s.cylinder('Light pool',x,y,h+.317,.266,.019,'fff1c7','Neon')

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
 t.box('Reading seat' if seat else name,0,.014,.327,.704,.638,.144,tone,'SmoothPlastic',solid=True,cls='Seat' if seat else 'Part')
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

def library405(site):
 """Fit 235 reading positions within the wedge visible on plan 4. Angles follow the facade."""
 s=site.child(17.1,130.4,polar(14*pi/180))
 s.box('Heather carpet',-.691,-.047,.003,23.801,25.782,.025,'796661','Fabric')
 s.box('Mulberry carpet',.16,-.34,.025,17.68,18.544,.022,'75375c','Fabric')
 s.box('Reading room aisle',-1.72,-11.424,.028,2.03,5.53,.022,'75375c','Fabric')
 for side in [-1,1]:
  x=-12.899 if side<0 else 11.211
  for i in range(6 if side<0 else 7):
   y=-13+i*4.898
   s.box('Millwork pier',x,y,0,.476,1.178,3.429,'ab744e','Wood')
   s.box('Maple trim',x-side*.24,y,.082,.033,.73,3.191,'bf8e68','Wood')
   if i==5 and side<0:continue
   s.box('Maple sill',x+side*.013,y+2.449,.595,.347,3.72,.071,'bf8b5a','Wood')
   for j in range(3):s.box('Window mullion',x-side*.116,y+1.451+j*.991,.698,.172,.054,2.568,'ded5bd','Metal')
 # The central field has five long tables with blonde wood ladder chairs and fabric shades.
 for i in range(5):
  x=-7.091+i*3.629
  s.box('Long reading table',x,-.337,.735,1.284,17.05,.077,'cda374','Wood',solid=True)
  s.box('Table apron',x,-.337,.598,1.062,16.923,.152,'ac7443','Wood')
  for k in range(6):
   y=-8.617+k*3.293
   for side in [-1,1]:s.box('Table leg',x+side*.477,y,.031,.101,.101,.724,'b58455','Wood')
  for k in range(9):
   y=-7.842+k*1.875
   s.box('Power plate',x,y+.395,.806,.221,.146,.021,'59554d','Metal')
   lamp(s,x,y,.813)
  for side in (-1,1):
   for k in range(18):chair(s,x+side*.996,-8.344+k*.942,1j*side,ash,True,True)
 for i in range(9):
  for x,direction in [(-11.722,-1),(10.133,1)]:
   club(s,x,-8.12+i*2.087,1j*direction,('85566b','616c70','6a5a64')[i%3],seat=True)
   if i%2==0:bistro(s,x,-7.337+i*2.087,.268,.474)
  x=-11.161+2.578*i;y=11.219+.329*(x+13)
  club(s,x,y,-polar(.314),'936062' if i%2 else blue,seat=True)
  if i%2==0:bistro(s,x+.442,y-.808,.328,.535)
 for x,y in [(-11,-11.52),(-7.65,-11.52),(-4.21,-11.52),(2.238,-11.52),(5.614,-11.52),(9.081,-11.52),(7.388,11.023)]:
  bistro(s,x,y,.583)
  for j in range(4):
   v=polar(j*pi/2+pi/4)
   club(s,x+v.real*1.06,y+v.imag*1.06,v*1j,'476574' if j%2 else '7b4a5c',seat=True)
 # Linear perimeter wash, a clerestory well and ring pendants. Upper glass is below the lantern roof.
 for x in [-9.37,8.997]:
  s.box('Slate soffit',x,-.776,3.187,4.462,25.87,.23,'506068','Concrete')
  for a in [-1,1]:
   s.box('Perimeter cove',x+a*1.629,-.776,3.152,.093,25.87,.052,'fff0cd','Neon')
  for y in (-9.103,8.519):s.box('Pier',x,y,.032,.323,.419,3.398,'829096','Metal')
 for y in (-6.22,-.104,6.015):
  for x in (-4.75,.105,4.95):
   s.ring('Reading pendant',x,y,2.989,.672,.064,.087,'fff1cf','Neon',n=18)
   for j in range(3):
    v=polar(j*2*pi/3)*.645
    s.cylinder('Pendant drop',x+v.real,y+v.imag,3.068,.018,1.272,'7c817d')
   light=s.cylinder('Indirect light',x,y,3.119,.134,.029,white,'SmoothPlastic',Transparency=1)
   light['Children']=[dict(ClassName='PointLight',Name='Soft light',Properties=dict(Brightness=.623,Range=26,Color=[1,.958,.899]))]
 for y in (-9.516,-3.005,3.023,9.497):
  s.box('Clerestory beam',0,y,3.221,14.84,.338,.434,'d4d1c6')
 for x in (-10.138,.394,9.291):
  for y in (-11.136,11.156):
   glow(s.cylinder('Ceiling wash',x,y,2.969,.263,.06,'fff5e2','Neon'),.93,29)
 sign(s,'405   /   READING ROOM',-1.62,-14.457,2.361,6.21)

def arc_sofa(s,x,y,angle,n=10):
 tones=['a8465d','873d58','ca884c','783d51','a53b61','be5965','943d64']
 for j in range(n):
  a=polar(angle+(j-(n-1)/2)*.279)
  seat=s.child(x+a.real*1.941,y+a.imag*1.941,a*1j)
  seat.box('Curved banquette',0,0,.139,.564,.789,.334,red,'SmoothPlastic',solid=True)
  seat.box('Seat plinth',0,0,.083,.529,.714,.121,'53343b','Metal')
  seat.box('Banquette back',0,-.336,.447,.654,.159,.544,'88394a','SmoothPlastic')
  for t in range(5):
   seat.box('Striped textile',-.252+t*.126,-.247,.485,.123,.024,.477,tones[(t+j*3)%len(tones)],'SmoothPlastic')
 bistro(s,x,y,.52,.524)

def circulation(s):
 # Central clear aisle runs along x=0. Curved banquettes behind the entry.
 for x in (-2.55,2.55):
  s.box('Portal pedestal',x,107.445,.063,.104,.63,1.46,'b4bdc0','Metal',solid=True)
  s.box('Reader',x,107.424,1.204,.153,.559,.187,ink,'Metal')
  s.box('Lamp',x,107.443,1.531,.099,.398,.025,'f7f4db','Neon')
 s.box('Entry brick',-.107,108.857,.015,8.75,2.597,.028,'a47b5c','Brick')
 for x,y,a in [(5.56,104.366,0),(5.5,93.44,-1.57),(-2.411,101.819,pi)]:
  s.cylinder('Lounge rug',x,y,.011,6.007,.027,'35424c','Fabric')
  arc_sofa(s,x,y,a,9)
 for x,y in [(2.911,98.817),(3.121,101.312),(10.74,89.21),(-2.89,97.42)]:
  club(s,x,y,polar(.7),amber)
  club(s,x+2.02,y,-polar(.667),amber)
  bistro(s,x+1.01,y+.15,.39,.548)
 # Scope of the desk and back shelving follows the curved service zone on floor 2.
 s.box('Circulation back wall',17.274,99.936,0,.281,18.517,3.375,'b79c74','Wood',solid=True)
 for i in range(11):
  y=91.825+i*1.548
  s.box('Case divider',16.93,y,0,.612,.055,2.455,ash,'Wood')
  for k in range(5):
   s.box('Hold shelf',16.925,y+.748,.123+.474*k,.652,1.52,.049,'caa77c','Wood')
   if (k+i)%3!=1:
    for j in range(7):
     s.box('Hold volume',16.811,y+.147+.153*j,.172+.474*k,.314,.139,.258+.039*((i+k+j)%3),['665955','44606a','c6a170','bfb597','715746','586242'][(i+2*k+j)%6],'SmoothPlastic')
 s.box('Service soffit',16.586,99.958,2.529,.623,18.367,.793,'a7a49c')
 s.label('Service name','Circulation',16.239,99.672,2.638,5.556,.594,white,axis=1j)
 for j in range(19):
  a=polar(pi+(.99*(j/18-.5)*pi))
  q=complex(16.761,99.838)+6.285*a.real+7.927j*a.imag
  v=complex(-6.285*a.imag,7.927*a.real);v/=abs(v)
  t=s.child(*xy(q),v)
  width=.165*abs(complex(-6.285*a.imag,7.927*a.real))
  t.box('Circulation counter',0,0,.027,width+.02,.823,.965,'ae7644','Wood',solid=True)
  t.box('Maple top',0,0,.978,width+.155,.987,.078,ash,'Wood')
  t.box('Recessed toe',0,-.414,.024,width,.054,.098,ink,'Metal')
  if j%4==1:
   t.box('Desk stand',0,0,1.062,.208,.188,.239,'606460','Metal')
   t.box('Desk monitor',0,.011,1.232,.727,.088,.421,ink)
   t.box('Scanner',.433,-.142,1.062,.227,.307,.147,'3b4043')
 # Vary the profiles of the blue-green acoustic blades without closing the clear center aisle.
 for i in range(32):
  x=-4.76+i*.665
  y=99.237+.52*sin(i*.472)
  d=18.144-1.72*cos(i*.5)
  if i<4:d-=1.384
  if x>12:d-=1.51
  s.box('Felt baffle',x,y,3.087+.087*sin(i*.486),.058,d,.414,'3f6469' if i%4 else '547676','SmoothPlastic')
 for x,y in [(1.318,104.411),(6.141,95.07),(1.168,91.591),(11.1,101.447)]:
  s.box('Acoustic raft',x,y,2.993,3.756,5.34,.137,'ece7d9')
  glow(s.cylinder('Downlight',x,y,2.95,.178,.048,'fffbee','Neon'),1.26,32)
  for dx in [-1.166,1.166]:
   s.box('Recessed strip',x+dx,y,2.976,.085,3.912,.029,'fffce7','Neon')
 for x,y in [(3.76,98.574),(14.627,95.587),(16.133,104.724),(-2.44,101.568)]:
  glow(s.cylinder('Lobby light',x,y,2.968,.18,.068,'fff3d8','Neon'),1.33,28)
 for x,y in [(8.73,105.562),(-3.55,95.056),(8.689,90.96),(21.39,102.435)]:
  s.box('Blue pier',x,y,0,.656,.583,3.527,'195787','Concrete',solid=True)
  s.box('Pier base',x,y,0,.676,.603,.158,'b8b5a8','Metal')
def shelving(s,x,y,n=1,angle=0):
 for i in range(n):
  t=s.child(x,y,polar(angle)).child((i-(n-1)/2)*1.979,0)
  t.box('Stacks',0,0,.024,.599,4.96,2.102,'a06d49','Wood',solid=True)
  def p(*a,CanCollide=False,**kw):t.box(*a,solid=CanCollide,**kw)
  for j in range(5):
   library_rooms.spines(p,0,0,j)
   t.box('Volumes',0,0,.191+j*.379,.701,4.88,.312,[blue,'89906d','9f5541','d3b384','5d4957'][j],'SmoothPlastic')
  for a in (-1,1):t.box('Shelf end',0,a*2.479,.021,.756,.072,2.104,'b9a276','Wood')

def arrivals(s):
 # Cafe east of the pond entrance, technology lending west of the entry aisle.
 s.box('Bar wall',12.57,7.213,0,11.53,.245,3.433,'744932','Wood',solid=True)
 s.box('Cafe tile',12.57,10.116,.007,11.396,5.613,.023,'a6947e','Pavement')
 for j in range(4):
  x=8.567+2.674*j
  s.box('Menu board',x,7.394,1.567,2.417,.102,1.016,'273133')
  for t in range(4):s.box('Menu rules',x-.16,7.453,1.725+t*.172,1.673+.128*sin(j*t),.022,.028,'e9ddce')
 s.box('Coffee bar',12.478,12.045,.037,10.753,.924,1.041,'815a47','Wood',solid=True)
 s.box('Stone top',12.478,12.045,1.072,10.979,1.022,.098,'ded4be','Marble')
 for x in (8.712,15.228):
  s.box('Espresso machine',x,11.971,1.18,1.154,.538,.602,'404041','Metal')
  s.box('Espresso fascia',x,12.25,1.247,1.098,.036,.305,'b6ad96','Metal')
 for j in range(8):
  x=9.591+j*.217
  s.cylinder('Cup stack',x,12.021,1.181,.112,.22+.024*(j%3),'e8dfce','SmoothPlastic')
 sign(s,'BARNIE’S     /     COFFEE',12.63,12.579,2.639,7.973,True)
 for y in (4.138,11.51,17.924):
  for x in (4.178,21.512,26.457):
   bistro(s,x,y,.447)
   for a in range(3):
    v=polar(2*pi*a/3)
    chair(s,x+v.real*.892,y+v.imag*.892,1j*v,'946249',False)
 for x in (9.278,15.021):
  table(s,x,17.85,3.225,1.154,ash)
 s.box('Lending room',-20.757,13.28,.004,14.085,22.592,.025,'626873','SmoothPlastic')
 s.box('Technology desk',-15.733,13.989,.024,1.183,9.939,1.068,'9a7149','Wood',solid=True)
 s.box('Service ledge',-15.733,13.989,1.079,1.386,10.11,.112,white,'Marble')
 s.box('Loan wall',-24.735,14.018,0,.29,19.88,3.481,'414754','Concrete',solid=True)
 s.label('Technology lending','Technology Lending',-24.562,14.016,2.279,8.582,.674,'f2cb72',axis=-1j)
 for j in range(6):
  y=8.051+j*2.294
  s.box('Locker',-23.943,y,.056,.941,2.192,1.925,'545e69','Metal')
  for k in range(6):s.box('Equipment drawer',-23.469,y,.143+.279*k,.045,2.025,.237,'909392','Metal')
 for j in range(4):
  s.box('Loan terminal',-15.666,10.575+j*2.256,1.185,.139,.602,.374,ink)
 for x in (-21.486,-15.046,-8.144,4.968,16.812):
  table(s,x,28.329,3.39,1.226,wood,True)
 s.box('Print station',-10.817,48.675,.013,6.34,5.281,.036,'717880','SmoothPlastic')
 for i in range(3):
  x=-12.543+i*1.69
  s.box('Printer',x,49.533,.043,1.239,.893,1.069,'f1f0e7',solid=True)
  s.box('Output tray',x,49.008,.773,1.031,.172,.155,ink)
  s.box('Scanner lid',x,49.514,1.084,1.184,.88,.109,'43474b')
 sign(s,'PRINT ZONE',-10.82,49.579,2.402,4.22)
 for x in (9.83,15.927,22.353):
  for y in (48.345,54.812):table(s,x,y)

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
  shelving(s,-15.15,65.852,6,pi*.25)
  for y in [61.62,68.054,74.142,79.408]:
   for x in [4.45,10.814,17.498,23.563]:table(s,x,y,2.906,1.226,ash,y<70)
  for y in [57.046,74.162,80.064]:table(s,-10.97,y)
 elif f==3:
  program.study_bays(s,3)
  program.commons360(s)
  for y in [53,61.34,69.47,77.44]:
   shelving(s,14.29,y,5,pi/4)
   for x in (-10.811,-4.756):table(s,x,y,3.13,1.391)
  for x in (4.81,11.893,18.976):
   for y in (91.616,99.74,106.312):table(s,x,y,3.31,1.103,ash,True)
  sign(s,'STUDY   /   FLOOR 3',6.91,103.143,2.58,6.711,True)
 elif f==4:
  program.study_bays(s,4)
  program.silent(s)
  for x in (-12.9,-6.4,8.36,14.76,21.18):
   for y in (51.446,58.175,66.17,72.721,79.721):table(s,x,y)
  program.solarium(s)
  program.gallery(s)
  library405(s)
 elif f==5:
  program.fifth(s)
