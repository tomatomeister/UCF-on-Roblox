"""Tower III shared space detailing. Placement follows public Housing guidance."""
import math

def laundry(p,F,f):
 floor=.189 if f==0 else .048
 # Plinth meets the finished floor on both lobby and residential levels.
 p('Laundry base',0,5.7,floor,6.36,1.028,.219-floor,'737579','Metal')
 for j in range(6):
  a=(j-2.5)*1.06
  F('Machine toe',a,5.184,.232,.917,.047,.093,'525456','Metal')
  F('Machine trim',a,5.184,1.408,.967,.048,.036,'979c9b','Metal')
  F('Control bezel',a+.19,5.129,1.174,.338,.045,.156,'161f23')
  for k in range(3):
   F('Cycle key',a-.34+k*.088,5.103,1.227,.061,.036,.056,'e5e5dd' if k<2 else '719e91')
  F('Machine label',a-.305,5.18,1.014,.242,.045,.092,'e8e7dc')
  for row in range(2):
   F('Label line',a-.305,5.149,1.03+.03*row,.171,.019,.015,'777b7d')
  if j<3:
   F('Soap drawer',a,5.181,.316,.606,.052,.066,'f1f1ef')
   F('Drawer slot',a,5.146,.336,.25,.027,.023,'858786')
  else:
   for k in range(4):F('Air slot',a,5.173,.255+.028*k,.554,.031,.015,'63676a')
 for side in (-1,1):
  for y in (1,3.9):
   F('Counter foot',side*3.38,y,floor,.806,.094,.193-floor if f else .032,'565a5a','Metal')
  for j in range(4):
   F('Towel hem',side*3.095,3.6,1.064+.091*j,.022,.772,.023,'ede9db')
  for j in range(2):
   F('Detergent label',side*3.386,1.2+.3*j,1.12,.016,.179,.139,'edece2')
  F('Wall splash',side*3.872,2.44,1.047,.051,3.77,.112,'b9b7ac')
 for x in (-2,2):
  F('Ceiling panel',x,3.04,3.275,3.98,6.04,.105,'e1ded6')

def chair(F,parts,j,U):
 # Padded rolling task chairs and white articulated lamp visible in IMG_2668.
 for a in range(5):
  angle=a*math.tau/5
  x,y=j+.263*math.cos(angle),4.93+.263*math.sin(angle)
  F('Chair wheel',x,y,.059,.086,.075,.086,'1e2225',Shape='Ball')
  v=U*complex(math.cos(angle),math.sin(angle))
  F('Chair spoke',j+.135*math.cos(angle),4.93+.135*math.sin(angle),.119,.283,.055,.044,'343638','Metal',rot=[v.real,0,v.imag,0,1,0,-v.imag,0,v.real])
 for side in (-1,1):
  F('Arm bracket',j+side*.259,4.91,.451,.038,.057,.245,'292d30','Metal')
  F('Arm rest',j+side*.259,4.934,.676,.069,.293,.049,'222426')
 F('Chair pad',j,4.661,.502,.537,.126,.563,'303234')
 parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
 F('Back spine',j,4.592,.377,.066,.061,.489,'191b1d','Metal')

def lamp(F):
 F('Desk lamp base',1.829,6.012,.813,.207,.197,.042,'e6e3da','Metal')
 F('Desk lamp post',1.829,6.012,.855,.036,.037,.525,'e3e3df','Metal')
 F('Lamp elbow',1.829,6.012,1.327,.091,.085,.094,'45484c','Metal')
 F('Lamp boom',1.829,5.869,1.365,.035,.317,.037,'e3e3df','Metal')
 F('Task light hood',1.829,5.695,1.319,.176,.111,.091,'393d3c','Metal')
 F('Task light diffuser',1.829,5.695,1.301,.162,.102,.019,'fff4dc','Neon')
