"""Honors Room 233. Finish study based on BHC's IMG_2668, dimensions inferred."""
import math
from details import kit

def ceiling(F,parts):
 F('Acoustic ceiling',0,3.17,2.995,7.87,6.38,.112,'dedbd0')
 for k in range(11):F('Ceiling grid',-3.9+.78*k,3.17,2.963,.024,6.32,.032,'a9a697','Metal')
 for k in range(9):F('Ceiling grid',0,.05+.78*k,2.963,7.8,.024,.032,'a9a697','Metal')
 for x in (-1.95,1.95):
  for y in (1.22,4.34):
   F('Troffer bezel',x,y,2.954,.769,.769,.04,'969386','Metal')
   F('Troffer lens',x,y,2.94,.692,.692,.028,'fff6dc','Neon')
   parts[-1]['Children']=[dict(ClassName='PointLight',Name='Lab light',Properties=dict(Brightness=.39,Range=19,Color=[1,.96,.87]))]
 for x in (-.39,2.73):
  F('Air return',x,2.78,2.954,.747,.745,.036,'88877e','Metal')
  for j in range(9):F('Return blade',x,2.46+j*.078,2.929,.687,.044,.043,'c7c5b9','Metal')
 F('Ceiling disc',-2.73,3.56,2.925,.154,.154,.052,'f6f3eb')

def upholstery(trim,parts,n,col):
 def pad(name,x,y,z,w,d,t,color):
  trim(name,x,y,z,w,d,t,color,'SmoothPlastic')
  parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
 seam='b5aba0' if n==2 else '464549'
 for side in (-1,1):
  x=side*(n*.4+.067)
  pad('Rolled arm',x,0,.636,.171,.926,.091,col)
  pad('Arm nose',x,.451,.197,.147,.045,.481,col)
  trim('Arm piping',x+side*.084,.013,.621,.017,.775,.016,seam)
  for y in (-.33,.34):
   trim('Chrome glide',x,y,.057,.065,.063,.045,'696663','Metal')
 for k in range(n):
  x=(k-(n-1)/2)*.8
  pad('Seat crown',x,.099,.419,.784,.71,.064,col)
  pad('Cushion roll',x,.441,.218,.797,.054,.226,col)
  trim('Padded back',x,-.199,.421,.766,.111,.446,col)
  pad('Back bolster',x,-.146,.41,.779,.089,.47,col)
  pad('Back crown',x,-.315,.84,.809,.224,.113,col)
  trim('Back welt',x,-.213,.876,.672,.019,.019,seam)
  for side in (-1,1):
   trim('Cushion welt',x+side*.374,.12,.432,.017,.552,.018,seam)

def lettering(put,parts,o,u,h):
 # Lettering occupies the wall above the end of the desk.
 p,*_=kit(put,parts,o+u*complex(3.89,4.806),-1j*u,h)
 for label,z,w,ht in [('Tower 3 Lab',2.029,2.48,.345),('Open  24/7',1.809,1.028,.159)]:
  p('Wall lettering',0,0,z,w,.023,ht,'e8e2d7',Transparency=1,CanCollide=False)
  parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Wall text',Properties=dict(Face='Back',CanvasSize=[round(200*w),round(200*ht)]),Children=[dict(ClassName='TextLabel',Name='Lettering',Properties=dict(Text=label,TextScaled=True,TextColor3=[.094,.097,.111],BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='GothamBold'))])]

def furnishings(F,parts):
 # Small rolling desk and a canvas hamper beyond the computer row.
 for x in (-3.04,-2.46):
  for y in (5.79,6.13):
   F('Caster',x,y,.052,.069,.072,.069,'4a4943','Metal',Shape='Ball')
 for j in range(4):
  F('Table rail',-2.749,6.056,.278+j*.106,.555,.033,.027,'f8f7f1','Metal')
 F('Hamper',3.48,3.765,.075,.634,.648,.829,'386477','Fabric')
 for side in (-1,1):
  F('Bin rim',3.48+side*.321,3.765,.894,.032,.689,.046,'252f31','Metal')
  F('Bin rim',3.48,3.765+side*.326,.894,.687,.036,.046,'252f31','Metal')
  for sy in (-1,1):F('Cart tube',3.48+side*.318,3.765+sy*.324,.064,.032,.032,.851,'2c383b','Metal')
 for k in range(10):
  a=k*math.tau/10
  F('Variegated leaf',-3.54+.136*math.cos(a),5.84+.136*math.sin(a),.31,.043,.029,.55+.226*math.sin(2.7*k),'8b9951')

def stars(parts):
 # Layer translucent, rounded fields behind small points of light.
 import random
 rng=random.Random(233)
 layers=[]
 def spot(name,x,y,w,h,c,t,angle=0):
  layers.append(dict(ClassName='Frame',Name=name,Properties=dict(
   BackgroundColor3=[v/255 for v in bytes.fromhex(c)],BackgroundTransparency=t,
   BorderSizePixel=0,AnchorPoint=[.5,.5],Position={'UDim2':[[0,round(x)],[0,round(y)]]},
   Size={'UDim2':[[0,round(w)],[0,round(h)]]},Rotation=angle),
   Children=[dict(ClassName='UICorner',Properties=dict(CornerRadius={'UDim':[.5,0]}))]))
 for j in range(90):
  x=rng.uniform(28,972)
  y=263+62*math.sin(.009*x)+32*math.sin(.021*x)+rng.uniform(-78,78)
  spot('Cloud',x,y,rng.uniform(115,310),rng.uniform(45,141),rng.choice(['b85534','db823c','752d23','d9af78','4c678d']),.815,rng.uniform(-32,22))
 for j in range(47):
  x=rng.uniform(0,1000)
  y=289+61*math.sin(.009*x)+34*math.sin(.021*x)
  spot('Dust',x,y+rng.uniform(-19,22),rng.uniform(55,184),rng.uniform(18,84),'351d29',.53,rng.uniform(-40,36))
 for j in range(165):
  x,y=rng.uniform(5,995),rng.uniform(7,494)
  size=rng.choice([2,3,4,5,6])
  if j%13==0:
   spot('Glow',x,y,22,22,'ffe3a1',.81)
   spot('Flare',x,y,3,27,'fff7db',.39)
   spot('Flare',x,y,27,3,'fff7db',.39)
  spot('Star',x,y,size,size,'fff8d9' if j%3 else 'bcdfff',.07)
 parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Night sky',Properties=dict(Face='Back',CanvasSize=[1000,500],LightInfluence=.28,ClipsDescendants=True),Children=layers)]
