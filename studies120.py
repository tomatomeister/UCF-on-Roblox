"""Student-athlete center east front and historic Ferrell Commons entrance."""
from studies119 import frame
center='a1373670860'
commons='a2732683656'
colors={center:'965443',commons:'815348'}
def draw(put,parts,i,a,b,g,h):
 m=(a+b)/2
 L=abs(b-a)
 u=(b-a)/L
 if ((m-complex(g.centroid.x,g.centroid.y))/u).imag>0:u=-u
 p,sign=frame(put,parts,m,u)
 def front(name,x,z,w,t,c,offset=.2,d=.13,mat='Concrete'):
  p(name,x,-offset,z,w,d,t,c,mat)
 ivory='f1e8d4';steel='45494e';glass='345766'
 front('Roof edge',0,h-.12,L+.08,.24,steel,.1,.38,'Metal')
 if i==commons:
  if m.imag<-497 and L>20:
   m=complex(105.414158,-498.312)
   p,sign=frame(put,parts,m,u)
   # Retain the existing destination and entrance clearance.
   front('Recess lintel',0,3.08,10.76,1.26,'77483c',.44,.93,'Brick')
   front('Entry overhang',0,3.04,9.12,.172,'b1a59a',1.62,3.37)
   front('Canopy trim',0,3.16,9.21,.109,steel,3.27,.136,'Metal')
   for x in (-4.99,4.99):
    front('Entry pier',x,.03,1.04,4.21,'815348',.52,1.25,'Brick')
   for j in range(8):front('Vent slat',-7.31,1.54+j*.1,1.52,.072,'a2abb0',.22,.162,'Metal')
   sign('Ferrell Commons',0,-.966,3.58,6.79)
  return
 if L<3:return
 front('Upper stucco',0,3.64,L,7.4,ivory,.17,.16)
 front('Base band',0,.03,L,.29,'74675c')
 if m.real>833:
  front('Atrium glazing',0,.12,6.52,10.62,glass,.33,.194,'Glass')
  for x in range(-3,4):front('Vertical mullion',x*1.057,.12,.073,10.62,steel,.449,.077,'Metal')
  for j in range(1,8):front('Spandrel',0,1.39*j,6.56,.104,steel,.454,.093,'Metal')
  for side in (-1,1):
   for x in (3.88,6.48):
    front('Brick tower',side*x,.06,1.05,11.06,'9d5643',.394,.558,'Brick')
    front('Pier cap',side*x,11.12,1.18,.219,ivory,.418,.696)
   for z in (4.66,8.14):front('Slot window',side*5.171,z,1.53,1.51,glass,.302,.139,'Glass')
   front('Gold plaque',side*5.17,1.65,.68,.72,'bd9641',.32,.163,'Metal')
  front('Entry glass',0,.07,6.41,2.77,'1e333c',.548,.101,'Glass')
  for x in (-3.16,-2.08,-1.04,0,1.04,2.08,3.16):
   front('Vestibule stile',x,.069,.073,2.78,'292e30',.639,.089,'Metal')
  for z in (.08,2.39,2.82):front('Vestibule rail',0,z,6.48,.087,'262c32',.641,.096,'Metal')
  for x in (-1.13,-.95,.95,1.13):
   front('Vestibule pull',x,.91,.044,.549,'a8aaa4',.734,.092,'Metal')
  front('Entrance brow',0,2.91,6.59,.173,steel,.838,1.185,'Metal')
  for side in (-1,1):
   for z in (.42,1.23,2.01,2.66):
    front('Pier course',side*5.17,z,3.25,.05,'784030',.35,.08,'Brick')
  front('Crown',0,10.588,12.49,1.695,'d0cabb',.12,1.22)
  for j in range(-6,7):
   elevation=12.51-.024*j*j
   front('Crown backing',j*1.03,11.42,1.03,elevation-11.42,'d0cabb',.12,1.22)
   front('Crown coping',j*1.03,elevation,1.052,.30,steel,.53,2.47,'Metal')
  sign('Wayne Densch Center',0,-.81,11.17,8.1)
  return
 n=4 if L<16 else 12
 pitch=L/n
 for j in range(n):
  x=-L/2+pitch*(j+.5)
  for z in (.61,4.54,8.04):
   front('Center glass',x,z,pitch-.65,1.83,glass,.29,.125,'Glass')
   front('Center mullion',x,z,.061,1.83,steel,.376,.067,'Metal')
   front('Center sill',x,z-.1,pitch-.52,.118,ivory,.325,.236)
  front('Sun fin',x-pitch/2,3.68,.219,7.32,ivory,.431,.752)
  front('Window shade',x,9.906,pitch-.22,.131,ivory,.423,.806)
