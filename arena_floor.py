"""Local basketball setup. Court dimensions use the NCAA 2026–27 diagram.
Graphics, basket frames and surrounding furniture are original approximations.
"""
from math import sin,cos,pi,acos
import shapely as S
from commons_geometry import xy,polar,rgb
from metric_surfaces import Overlay
from arena_bowl import ft,floor_z,seat,dark,gold
inch=ft/12
deck=floor_z+.084
stripe=2*inch
end=47*ft
side=25*ft
width=60*ft
length=112*ft
rim=end-63*inch
black='222022'
cream='f5ede1'
maple='ddb47a'
def transfer(q,name,words,x,y,z,w,d,color,axis=1,border=None,font='GothamBlack'):
 # A horizontal Back face has the correct aspect ratio and direction. Roblox
 # maps the built-in Top face across the short axis on these narrow strips.
 u=q.u*axis
 rot=[u.real,-u.imag,0,0,0,1,-u.imag,-u.real,0]
 p=q.add(name,x,y,z-.009,(w,d,.018),'ffffff','SmoothPlastic',rot=rot,Transparency=1,CastShadow=False)
 props=dict(Face='Back',CanvasSize=[max(48,round(79*w/d)),79],LightInfluence=.338,MaxDistance=385)
 text=dict(Text=words,Font=font,TextColor3=rgb(color),TextScaled=True,RichText=True,BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]})
 if border:text.update(TextStrokeTransparency=0,TextStrokeColor3=rgb(border))
 p['Children']=[dict(ClassName='SurfaceGui',Name=name,Properties=props,Children=[dict(ClassName='TextLabel',Name='Type',Properties=text)])]
def court(s):
 x=width/2;y=length/2
 s.box('Portable maple floor',0,0,floor_z,width,length,deck-floor_z,maple,'WoodPlanks',solid=True,Reflectance=.091)
 overlay=Overlay(s)
 overlay.add('Tournament maple',S.box(-side,-end,side,end),deck+.004,'Maple',2.064,'f8edeb')
 overlay.save('src/ArenaGround.luau')
 def mark(q,x,y,w,d,c=black,h=.016):
  q.box('Court paint',x,y,deck+h-.018,w,d,.018,c,'SmoothPlastic',CastShadow=False)
 def arc(q,y,r,half,c=black,k=.015):
  q.ring('Court arc',0,y,deck+k-.016,r,stripe,.016,c,'SmoothPlastic',n=56 if r>3 else 33,start=-pi/2-half,end=-pi/2+half,CastShadow=False)
 mark(s,0,0,2*side,stripe)
 s.ring('Centre line',0,0,deck,6*ft-stripe/2,stripe,.017,'493626','SmoothPlastic',n=48,CastShadow=False)
 for sign in [-1,1]:
  q=s.child(0,0,sign)
  # Black varnished margins outside the 94 by 50 foot playing surface.
  mark(q,(x+side)/2,0,x-side,end*2,black,.013)
  mark(q,0,(y+end)/2,width,y-end,black,.014)
  mark(q,0,end-9.5*ft,12*ft,19*ft,black,.018)
  arc(q,28*ft,6*ft-stripe/2,pi/2)
  arc(q,rim,4*ft+stripe/2,pi/2,cream,.025)
  r=(22*ft+1.75*inch)-stripe/2
  corner=(21*ft+7.875*inch)-stripe/2
  a=acos(corner/r)
  arc(q,rim,r,pi/2-a)
  split=rim-sin(a)*r
  for j in [-1,1]:
   mark(q,j*corner,.5*(split+end),stripe,end-split+.032)
   mark(q,j*(4*ft+stripe/2),rim+.221,stripe,.476,cream,.026)
   for shift,wide in [(3,1),(7,0),(10,0),(13,0),(16,0)]:
    mark(q,j*6.332*ft,end-(shift+.5*wide)*ft,8*inch,ft if wide else stripe)
   mark(q,j*(side-.5*ft),end-3*ft,ft,stripe)
  mark(q,side+ft*.74,19*ft,ft*1.45,stripe,cream,.022)
  transfer(q,'Baseline lettering','Addition Arena',0,end+.884,deck+.04,8.237,1.102,'eae9e1',axis=-1,font='GothamBold')
  mark(q,0,end+1.425,10.23,.052,'2e9698',.027)
  transfer(q,'Sideline lettering','<i>KNIGHTS</i>',side+.662,0,deck+.037,6.31,1.068,cream,axis=1j)
  transfer(q,'Conference','<b>XII</b>',-3.79,10.934,deck+.034,1.361,.978,'292626',axis=1j,border='d4ad68')
  for j in [-1,1]:mark(q,side+.12,j*(47-28)*ft,.204,.041,cream,.023)
  hoop(q)
 # The monogram is constructed with local type. No image decals or ad artwork.
 for i,ch in enumerate('UCF'):
  x=1.42-i*1.4
  y=(i-1)*1.631
  transfer(s,'Centre letters','<i>'+ch+'</i>',x,y,deck+.032+.004*i,3.591,3.183,'292528',axis=1j,border='f1d899')
  lettering=s.parts[-1]['Children'][0]['Children'][0]
  lettering['Children']=[dict(ClassName='UIStroke',Name='Gold edge',Properties=dict(Thickness=2.483,Color=rgb('bf913b')))]
 transfer(s,'Hometown','O R L A N D O',-3.614,0,deck+.021,4.391,.496,'786351',axis=1j,font='GothamBold')

def hoop(q):
 # Facing the end line, the rim is 63 inches in from the boundary.
 board=end-4*ft
 z=deck+10*ft
 q.box('Goal base',0,16.227,deck,1.071,1.452,.513,'212226','Metal',solid=True)
 q.box('Stanchion padding',0,15.912,deck+.033,1.135,.764,1.981,'1c1d23','Fabric',solid=True)
 q.label('Goal wrap','UCF',0,15.51,deck+1.033,.934,.59,'e2bf71',face='Back')
 for j in [-1,1]:
  q.rod('Hydraulic strut',(j*.342,16.627,deck+.342),(j*.352,15.96,z+.243),.127,'484a4d','Metal')
  q.rod('Scissor stay',(j*.331,15.915,z+.311),(j*.31,15.411,z-.344),.108,'717373')
  q.rod('Lift beam',(j*.322,16.058,z+.244),(j*.329,board+.093,z+.242),.145,dark,'Metal',False,width=.126)
  q.rod('Glass stay',(j*.296,14.541,z+.276),(j*.745,board+.065,z+.627),.073,rail_color)
 q.box('Backboard',0,board+.02,z-6*inch,6*ft,.043,3.5*ft,'dde6e3','Glass',Transparency=.665,Reflectance=.142)
 for j in [-1,1]:
  q.box('Backboard edge',j*.891,board,z-.149,.05,.059,1.054,cream,'Metal')
  q.box('Target',j*11*inch,board-.03,z,.041,.024,18*inch,cream,'Metal')
 for h in [0,16*inch]:q.box('Target',0,board-.03,z+h,24*inch,.024,.044,cream,'Metal')
 q.box('Backboard top',0,board,z+.869,1.833,.072,.051,cream,'Metal')
 q.box('Goal bumper',0,board,z-.207,1.915,.143,.103,dark,'Fabric')
 q.box('Ring support',0,board-.107,z-.092,.216,.221,.08,'e25222','Metal')
 q.ring('Goal ring',0,rim,z-.022,9*inch+.011,.022,.022,'ff5521','Metal',n=24)
 # Two courses of crossing cord taper into a soft lower cylinder.
 for j in range(12):
  a=j*pi/6
  for k in range(2):
   r=9*inch if not k else .151
   u=polar(a+pi*k/12)
   for sign in [-1,1]:
    v=polar(a+pi*k/12+sign*pi/12)
    q.rod('Net lace',(r*u.real,rim+r*u.imag,z-.023-k*.19),(.151*v.real,rim+.151*v.imag,z-.213-k*.19),.015,'f2e9d2','Fabric',CastShadow=False)
 q.cylinder('Clock post',0,board+.201,z+.191,.071,.934,dark)
 q.box('Shot clock',0,board+.201,z+1.121,.854,.172,.676,'15161a','Metal')
 for i in [-1,1]:
  q.label('Shot digits','30',0,board+.201+i*.109,z+1.226,.704,.484,'ff4e29',face='Back' if i<0 else 'Front')['Children'][0]['Properties']['LightInfluence']=.08
 q.box('Shot clock top',0,board+.2,z+1.732,.817,.184,.032,'c74228','Neon')
rail_color='c3c0b6'

def scorer(s):
 # Four nominal 102-inch digital panels along the eastern game table.
 for j in range(4):
  q=s.child(9.879,(j-1.5)*102*inch,1j)
  q.box('Scorers table',0,0,floor_z,102*inch,.812,32*inch,'222328','Metal',solid=True)
  q.box('Display apron',0,.424,floor_z,102*inch-.022,.067,34*inch,'131c23','SmoothPlastic')
  q.box('Tabletop',0,0,floor_z+.859,102*inch,.946,.048,'403d3a','Metal')
  q.label('Ad panel','KNIGHTS' if j%2 else 'UCF',0,.473,floor_z+.208,2.26,.474,'edd48c')
  for x in [-.711,.568]:
   q.box('Desk monitor',x,.151,1.107,.477,.071,.359,'19191c','Metal')
   q.box('Monitor foot',x,.155,1.043,.087,.207,.106,'595754','Metal')
 for side in [-1,1]:
  # Seating behind the near sideline. Keep the four corner passages clear.
  q=s.child(-10.284,side*6.73,-1j)
  for r in range(2):
   for j in range(20):seat(q,'Courtside seat',(j-9.5)*.614,-r*.919,floor_z,.584,'282725',True)
   q.box('Folding row',0,-r*.919,.16,12.008,.114,.329,'35312b','Metal')
  q=s.child(10.186,side*9.414,1j)
  for r in range(2):
   for j in range(11):seat(q,'Team bench',(j-5)*.623,-r*.917,floor_z,.593,'222327',True)
   q.box('Team row',0,-r*.917,.16,6.443,.164,.317,'212123','Metal')
  q=s.child(side*4.865,17.557,-1)
  for r in range(2):
   for j in range(9):seat(q,'End seat',(j-4)*.587,-r*.766,floor_z,.557,'2b2825',True)
   q.box('End row',0,-r*.766,.156,4.981,.134,.322,'2b2825','Metal')
def south_club(s):
 # The courtside leaflet shows four tables on the first level and six
 # on the next, with a gap at the centre for two short steps.
 s.box('Courtside carpet',0,-24.18,floor_z,20.817,9.714,.047,'383334','Fabric',solid=True)
 s.box('Club platform',0,-26.59,floor_z+.039,19.476,3.818,.333,'806846','Wood',solid=True)
 s.box('Carpet runner',0,-26.59,floor_z+.372,19.476,3.818,.034,'302e2d','Fabric',solid=True)
 s.box('Club step',0,-24.461,floor_z,2.879,.454,.217,'baa375',solid=True)
 for i in range(10):
  elevated=i>=4
  z=floor_z+(.406 if elevated else .047)
  x=[-6.631,-2.612,2.612,6.631,-8.116,-5.126,-2.107,2.107,5.126,8.116][i]
  y=-26.38 if elevated else -21.75
  q=s.child(x,y)
  q.cylinder('Table base',0,0,z,.562,.058,'282726','Metal')
  q.cylinder('Table post',0,0,z+.031,.099,.689,'958063','Metal')
  q.cylinder('Table',0,0,z+.701,.992,.063,'ab845b','Wood',solid=True)
  q.cylinder('Table number',0,0,z+.767,.172,.147,'eee5d7','SmoothPlastic')
  for a in [-.16*pi,.16*pi,.68*pi,1.32*pi]:
   v=polar(a)
   t=q.child(*xy(.841*v),v*1j)
   seat(t,'Club table seat',0,0,z,.588,'363032',True)
   t.cylinder('Pedestal',0,0,z,.128,.386,'454444')
 s.box('Club fascia',0,-28.887,.19,21.9,.12,2.84,'211e21','Metal')
 s.label('Club identity','C O U R T S I D E     C L U B',0,-28.768,1.289,14.736,.943,'dfc488')
def build(s):
 court(s)
 scorer(s)
 south_club(s)
