"""Photo study of the scoreboard, arena lighting bridges and high steel."""
from math import hypot
from arena_bowl import ft,level,offset,dark,rail,stone,site
from arena_shell import curve,cap
from commons_geometry import rgb
import math
steel='878681'
cool='9e9f9c'
black='1b1c20'
gold='e9c485'
white='faf5ef'
def lamp(obj,brightness,radius=48,tone=(1,.944,.885),down=False):
 prop=dict(Color=list(tone),Brightness=brightness,Range=radius,Shadows=False)
 if down:prop.update(Angle=132,Face='Bottom')
 obj['Children']=[dict(ClassName='SpotLight' if down else 'PointLight',Name='Arena wash',Properties=prop)]
def wash(s,x,y,z,power=1.12,radius=52):
 o=s.box('Reflected light',x,y,z,.131,.129,.027,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False)
 lamp(o,power,radius)
def steel_level(x,high):
 # 54 to 58 feet and 67 to 71 feet over the rigging grid.
 return .233+ft*((71 if high else 58)-4*min(1,(x/(64*ft))**2))
def grid(s):
 # Lower and upper chords. Tall rakers terminate at the edges of the vault.
 for row in range(-5,6):
  y=row*24*ft
  points=[i*16*ft for i in range(-7,7)]
  def z(x,upper):return min(steel_level(x,upper),curve(x+offset.real)-(.717 if upper else 2.478))
  for j,(x,X) in enumerate(zip(points,points[1:])):
   low,high=z(x,False),z(x,True)
   l,H=z(X,False),z(X,True)
   if abs(y)<4.1 and abs(x+8*ft)<4:continue
   for h,k in [(low,l),(high,H)]:
    s.rod('Truss chord',(x,y,h),(X,y,k),.212,cool,'Metal',False,width=.289,overlap=.141)
    s.rod('Flange',(x,y,h-.126),(X,y,k-.126),.068,steel,'Metal',False,width=.413,overlap=.072)
   s.rod('Web post',(x,y,low),(x,y,high),.137,steel,'Metal',False,width=.151)
   s.rod('Web diagonal',(x,y,low if j%2 else high),(X,y,H if j%2 else l),.134,cool,'Metal',False,width=.149)
 for i in range(-6,6):
  x=16*ft*i
  h=min(steel_level(x,True),curve(x+offset.real)-.702)
  s.box('Longitudinal purlin',x,.407,h, .191,73.99,.187,'7e7e7b','Metal')
  if abs(i)<=4 and i:
   z=steel_level(x,False)
   s.box('Low longitudinal',x,0,z, .141,73.23,.171,'999996','Metal')
   for j in range(-9,10,2):s.cylinder('Rigging drop',x,j*12*ft,z,.094,h-z,steel)
 # Ten lighting bridges, eight heads each. Their visible height remains
 # independent of the local indirect illumination used for the maple floor.
 for row in range(-5,5):
  y=(row+.5)*12*ft
  z=16.109
  s.box('Light bar',0,y,z,28.687,.249,.254,steel,'Metal')
  for d in [-1,1]:
   s.cylinder('Light support',d*11.81,y,z,.086,1.39,'545453')
  for j in range(8):
   x=(j-3.5)*3.627
   s.box('LED holder',x,y,z-.346,.546,.429,.38,'4d4f51','Metal')
   s.cylinder('Game light',x,y,z-.439,.392,.104,'fffaf0','Neon',CastShadow=False)
 for y in [-14.25,-4.752,4.752,14.25]:
  for x in [-8.753,0,8.753]:wash(s,x,y,9.473,.81,56)
 for y in [-27.693,-17.842,-7.15,5.165,19.21,28.209]:
  for x in [-24.733,24.733]:wash(s,x,y,13.462,.636,55)
 for x in [-12.178,0,12.178]:
  wash(s,x,29.241,13.282,.787,58)
  wash(s,x,-31.734,13.62,.74,59)
 for x in [-37, -24.673, -12.19,0,12.19]:
  wash(s,x,-42.718,15.371,.643,43)
 for y in [-21.38,-8.134,7.62,19.296]:wash(s,-36.7,y,15.301,.552,44)

def letters(q,name,text,x,y,z,w,h,color):
 p=q.label(name,text,x,y,z,w,h,color)
 p['Children'][0]['Properties'].update(LightInfluence=.06,CanvasSize=[round(72*w/h),72],MaxDistance=419)
def display(s):
 # Four local faces and a continuous band. The board shows a pre-game view.
 bottom=8.319
 half=3.567
 s.box('Video cabinet',0,0,bottom,half*2,half*2,6.412,black,'Metal')
 for axis in [1,1j,-1,-1j]:
  q=s.child(0,0,axis,bottom)
  q.box('Display surround',0,half,.113,7.224,.185,6.35,'171b20','Metal')
  q.box('Ticker',0,half+.128,.171,7.127,.182,.694,'c9a363','SmoothPlastic')
  letters(q,'Ticker message','UCF     •     ORLANDO',0,half+.244,.23,6.765,.542,'221f1d')
  q.box('Score strip',0,half+.153,.951,7.126,.151,.611,'303439','SmoothPlastic')
  letters(q,'Pregame score','UCF    0        20:00        0    GUEST',0,half+.244,1.062,6.919,.421,'faf6e5')
  q.box('Video display',0,half+.129,1.682,6.966,.174,3.918,'2b2c33','SmoothPlastic')
  for i in range(7):
   # Transverse bars echo the stationary identity card seen before tipoff.
   q.rod('Display graphic',(-3.355+.835*i,half+.226,1.762),(-1.876+.835*i,half+.226,5.432),.27,'373636','SmoothPlastic',False,width=.021)
  letters(q,'Pregame title','UCF',0,half+.289,2.569,5.86,2.743,'f3d08a')
  letters(q,'Pregame line','B  A  S  K  E  T  B  A  L  L',0,half+.291,2.046,5.961,.519,white)
  q.box('Board trim',0,half+.129,5.651,7.09,.189,.069,'d8bd78','Neon')
  letters(q,'Board header','Addition Arena',0,half+.231,5.812,6.42,.623,white)
  q.box('Top rail',0,half,6.51,7.4,.381,.135,'53534d','Metal')
  for x in [-2.149,2.149]:
   q.cylinder('Suspension cable',x,2.276,6.41,.047,6.913,'36363a')
   for j in range(4):
    q.box('Sound cluster',x,3.137-.074*j,6.573+j*.308,.948,.697,.303,'242325','Metal')
 s.box('Scoreboard underside',0,0,bottom-.151,6.625,6.625,.181,'262627','Metal')
 for axis in [1,-1]:
  t=s.child(0,0,axis)
  for j in range(-3,4):
   x=j*2.089
   color='1e2124' if j%2 else 'b99452'
   q=t.child(-20.476,x+4.115,1j)
   z=13.187
   q.box('Hanging pennant',0,0,z,1.528,.055,3.139,color,'Fabric')
   for k in [-.56,.56]:q.cylinder('Pennant drop',k,0,z+3.093,.023,1.064,steel)
   q.box('Binding',0,0,z+.116,1.546,.074,.079,white,'Fabric')
   for a in [-1,1]:
    q.label('Athletics','UCF',0,.054*a,z+1.348,1.293,.811,white if j%2 else black,face='Front' if a==1 else 'Back')
def build(s):
 grid(s)
 display(s)
