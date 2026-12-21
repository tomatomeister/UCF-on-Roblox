"""LYNX shelters by Garage A and the fire station west elevation. Approximate metres."""
from details import kit
from district import axes
import math
shelters=['a2935779024','a2935779026','a2935779028','a2935779030']
station='a309480096'

def platform(put,parts,g,i,areas):
 o,u,L,D=axes(g)
 if u.real<0:u=-u
 def detail(*args,**kwargs):
  kwargs['CanCollide']=False
  put(*args,**kwargs)
 p,sign,*_=kit(detail,parts,o,u)
 metal='745747'
 pale='d8cbbb'
 # Barrel vault from chords and arched end ribs.
 R=D*.695
 angle=math.asin(D*.5/R)
 for j in range(14):
  a=angle*((j+.5)/7-1)
  c=math.cos(a);s=math.sin(a)
  rot=[u.real,-u.imag*s,u.imag*c,0,c,s,-u.imag,-u.real*s,u.real*c]
  y=R*s;z=3.33+R*(c-math.cos(angle))
  p('Barrel roof',0,y,z,L+.19,2*R*math.sin(angle/14)+.022,.093,pale,'Metal',rot=rot)
  for end in (-1,1):p('Arch rib',end*L/2,y,z-.136,.154,2*R*math.sin(angle/14)+.028,.19,metal,'Metal',rot=rot)
 for side in (-1,1):
  p('Canopy edge',0,side*D/2,3.18,L+.25,.154,.21,metal,'Metal')
  for j in (-1,0,1):
   put('Transit seat',o+u*complex(j*1.136,side*.52),.55,(1.11,.081,.472),'323737','Metal',u*side,cls='Seat')
  for j in range(4):p('Bench slat',0,side*.302,.65+.103*j,3.44,.057,.069,'343c3e','Metal')
  for x in (-1.33,1.33):p('Bench leg',x,side*.52,.065,.079,.344,.445,'373737','Metal')
 for x in (-L*.43,0,L*.43):
  p('Transit post',x,0,.04,.231,.231,3.31,metal,'Metal')
  p('Truss tie',x,0,3.19,.14,D,.156,metal,'Metal')
  for signum in (-1,1):
   a=signum*.5
   c=math.cos(a);s=math.sin(a)
   p('Truss brace',x,signum*D*.21,2.653,.095,D*.47,.121,metal,'Metal',rot=[u.real,u.imag*s,u.imag*c,0,c,-s,-u.imag,u.real*s,u.real*c])
 for z in (1.12,1.28,1.44,1.6,1.76):
  p('Timetable rule',4.33,-.129,z,.89,.021,.046,'768a86')
 p('Timetable',4.33,0,.4,1.17,.186,1.82,'f4ecd7')
 for x in (3.69,4.96):p('Timetable frame',x,0,.06,.09,.202,2.28,metal,'Metal')
 idx=shelters.index(i)
 if idx<3:
  q,v,W,_=axes(areas[shelters[idx+1]][1])
  if v.real<0:v=-v
  start=o+u*L/2;end=q-v*W/2
  t=(end-start)/abs(end-start)
  w=abs(end-start)
  P,*_=kit(detail,parts,(end+start)/2,t)
  for side in (-1,1):
   for face in (-1,1):
    P('Transit masonry',side*(w/2-.41),face*1.98,.042,.55,.55,3.38,'a07356','Brick')
    P('Station plinth',side*(w/2-.41),face*1.98,.042,.61,.61,.35,'836c5e','Concrete')
   P('Station beam',0,side*1.97,3.19,w,.54,.7,'a87959','Brick')
   P('Cross header',side*(w/2-.31),0,3.19,.49,4.33,.69,'ac805f','Brick')
  for j in range(16):
   fraction=1-j/16
   P('Pavilion hip',0,0,3.88+j*.116,(w+.13)*fraction,4.97*fraction,.12,'675e5a','Metal')
  P('Pavilion ridge',0,0,5.72,.32,.31,.114,metal,'Metal')

def firehouse(put,parts,g):
 o,u,L,D=axes(g)
 if u.imag>0:u=-u
 def emit(*args,**kw):
  kw['CanCollide']=False
  put(*args,**kw)
 p,sign,*_=kit(emit,parts,o,u)
 # The frontage faces west. Local right points south.
 brick='8c503f'
 for x,width,z in ((-7.5,L/2,4.12),(L/4,L/2,5.89)):
  put('Firehouse',o+x*u,z/2,(width+.26,z,D),brick,'Brick',u)
  p('Station roof',x,0,z,width+.53,D+.41,.176,'434144','Metal')
 y=-D/2
 for side in (-1,1):
  x=L/4+side*3.37
  p('Bay reveal',x,y-.082,.05,5.66,.15,4.88,'372f2b')
  p('Red bay door',x,y-.202,.071,5.34,.115,4.73,'9d3235','Metal')
  for j in range(13):p('Door joint',x,y-.27,.264+j*.343,5.33,.021,.032,'7c2527','Metal')
  p('Bay window',x,y-.302,1.44,5.31,.047,.638,'34434a','Glass')
  for j in range(5):p('Window frame',x-2.62+1.31*j,y-.345,1.44,.05,.048,.648,'d2cbc0','Metal')
  for z in (1.44,2.06):p('Window rail',x,y-.36,z,5.32,.06,.049,'bdbab1','Metal')
  for dx in (-2.96,2.96):p('Yellow bollard',x+dx,y-.53,.06,.142,.142,1.49,'edbb35','Metal')
 for j in range(16):
  p('Station gable',L/4,0,6.05+j*.081,(L/2+.2)*(1-j/16),D,.09,brick,'Brick')
 for side in (-1,1):
  a=side*.166;c=math.cos(a);s=math.sin(a)
  p('Station roof slope',L/4+side*L/8,0,6.66,L/4+.53,D+.51,.138,'453c36','Metal',rot=[u.real*c,u.real*s,u.imag,-s,c,0,-u.imag*c,-u.imag*s,u.real])
 sign('ORANGE SEMINOLE FIRE STATION 65',L/4,y-.284,5.075,12.02)
 for x in (-12.6,-7.47,-2.9):
  p('Station window',x,y-.105,1.1,2.98,.14,1.64,'2e454d','Glass')
  for dx in (-.74,0,.74):p('Station mullion',x+dx,y-.207,1.1,.04,.073,1.64,'7b705e','Metal')
 p('Station entrance',-7.47,y-.24,.06,2.36,.163,2.81,'2a373c','Glass')
 for j in range(5):p('Station awning',-7.47,y-.24-j*.26,3.41-.13*j,4.32,.31,.16,'534938','Metal')

def paving(put,road):
 # Interpolate at the same grade as the two opposing bus lanes.
 a=-535-144.7j;b=-462-157.18j
 u=(b-a)/abs(b-a)
 road(put,a,b,9.38,.089,.096,'bbb5a7','Concrete','Bus platform')
 for side in (-1,1):
  off=side*4.61j*u
  road(put,a+off,b+off,.18,.136,.061,'dbd5c6','Concrete','Transit curb')
  for j in range(4):
   mid=a+u*(6+19.76*j+side*4.07j)
   road(put,mid-.83*u,mid+.83*u,.68,.146,.021,'ceab51','Concrete','Tactile strip',paint=True)
 for j in range(1,30):
  m=a+u*j*2.45
  road(put,m-4.56j*u,m+4.56j*u,.028,.139,.017,'928d85','Concrete','Paving joint',paint=True)
 road(put,806.6+1056.65j,826.11+1056.29j,14.36,.081,.081,'bfb9aa','Concrete','Bay apron')
 for dy in (-3.45,0,3.45):
  road(put,807+complex(0,1056.65+dy),826+complex(0,1056.29+dy),.042,.123,.019,'a49e96','Concrete','Apron joint',paint=True)
