"""Building 139, 8112 and the thermal tank. Heights in metres."""
from details import kit,pair
import shapely as s
sprk='a788508744'
office='a309479732'
tank='a309480216'
colors={sprk:'805849',office:'a07358',tank:'8c6050'}

def draw(put,parts,i,a,b,g,H):
 L=abs(b-a);c=(a+b)/2;u=(b-a)/L
 if not g.contains(s.Point(*pair(c+.25j*u))):u=-u
 def emit(*args,**kw):
  kw['CanCollide']=False
  put(*args,**kw)
 p,sign,*_=kit(emit,parts,c,u)
 pale='d2c5b2';metal='a9aba7';dark='353435'
 def face(label,x,z,w,h,color,mat='Concrete',depth=.205,d=.115):
  p(label,x,-depth,z,w,d,h,color,mat)
 if i==tank:
  face('Tank brick veneer',0,0,L+.06,H,'8d5b4c','Brick')
  for z,h in [(0,.84),(4.13,.41),(H-.48,.48)]:
   face('Tank belt',0,z,L+.16,h,pale,depth=.325,d=.16)
  face('Tank pier',-L/2,0,.49,H,pale,depth=.39,d=.31)
  return
 if i==office:
  if 44<c.real<46 and -1356<c.imag<-1353:
   p('Vestibule paving',0,-3.69,.034,L+.07,7.51,.087,'bdb6aa','Concrete')
   for j in range(4):
    p('Entry paving joint',0,-1.81*(j+1),.121,L,.031,.016,'8d867c')
   for dx in [-2.17,0,2.17]:
    p('Entry paving joint',dx,-3.69,.122,.025,7.32,.016,'8d867c')
   p('Entry mat',0,-1.11,.141,2.66,1.18,.029,'3f423f','Fabric')
   face('Entrance soffit',0,3.26,L+.08,.49,'e9dfcc',depth=2.19,d=4.58)
   face('Lobby reveal',0,.05,6.38,3.22,dark,'Metal')
   for x,w in [(-2.315,1.55),(-1.082,.77),(0,1.28),(1.082,.77),(2.315,1.55)]:
    face('Bronze glazing',x,.13,w,3.015,'3d494c','Glass',.296,.06)
   for side in (-1,1):
    face('Vestibule door',side*.59,.09,1.15,2.29,'303537','Metal',.364,.08)
    face('Door pane',side*.59,.29,1.038,1.99,'495252','Glass',.417,.04)
    face('Entry lever',side*.132,.98,.05,.54,'cecbc4','Metal',.501,.101)
   face('Transom',0,2.33,2.45,.079,dark,'Metal',.389,.082)
   sign('100',.575,-.46,1.51,.68)
   for side in (-1,1):face('Brick return',side*(L/2-.282),0,.569,3.29,'a37b5d','Brick',2.01,4.14)
  elif L>8:
   n=max(1,round(L/5.12))
   for j in range(n):
    x=L*((j+.5)/n-.5)
    for z in (1,4.6):
     face('Office window',x,z,2.81,1.92,'344a51','Glass')
     for dx in (-1.34,0,1.34):face('Office frame',x+dx,z,.073,1.94,dark,'Metal',.286,.058)
  face('Office coping',0,H-.19,L+.09,.27,'dacbbb',depth=.26,d=.51)
  return
 # Narrow south end and the curved north-west entry use tall curtain walls.
 south=220<c.real<228 and 272<c.imag<278 and 12<L<15
 curve=c.real<188 and c.imag>305
 entry=195<c.real<201 and 285<c.imag<290 and 6<L<8
 def curtain(x,w):
  face('SPRK curtain glass',x,.17,w,H-.24,'395464','Glass')
  for z in (3.28,7.31,11.41):
   face('Aluminium spandrel',x,z,w,.77,'838d95','Metal',.296,.082)
  count=max(2,round(w/1.42))
  for j in range(count+1):
   face('Curtain mullion',x+w*(j/count-.5),.12,.067,H-.12,metal,'Metal',.375,.074)
  for z in (1.03,2.59,4.29,6.55,8.47,10.68):
   face('Curtain rail',x,z,w,.058,metal,'Metal',.35,.066)
 if curve and c.imag<313 or entry:
  curtain(0,L)
  if entry:
   face('Recessed canopy',0,3.19,L+.03,.177,'a2afb4','Metal',1.32,2.45)
   sign('139',-L*.42,-.508,3.59,.79)
  return
 if south:
  curtain(L*.405,.19*L)
  p('SPRK terrace',0,-3.8,.025,L+.17,7.51,.087,'c1bbaf','Concrete')
  for j in range(6):
   p('Terrace joint',-L/2+j*L/6,-3.8,.113,.03,7.52,.021,'938f86')
  for j in range(1,4):p('Terrace joint',0,-j*1.87,.113,L,.031,.019,'938f86')
  # Circular tops with black pedestal bases at the south windows.
  for x in (-2.24,.19):
   for z,t,d in [(.135,.067,.482),(.19,.661,.088),(.851,.059,1.036)]:
    put('Terrace cafe table',c+u*complex(x,-2.74),z+t/2,(t,d,d),'393c3e','Metal',rot=[0,-1,0,1,0,0,0,0,1],Shape='Cylinder',CanCollide=False)
   for side in (-1,1):
    y=-2.74+side*.789
    p('Terrace seat',x,y,.559,.498,.427,.069,'343638','Metal')
    for dx in (-.186,.186):
     for dy in (-.172,.172):p('Terrace leg',x+dx,y+dy,.129,.035,.036,.44,'343638','Metal')
    for j in range(4):p('Terrace slat',x,y+side*.193,.693+j*.083,.486,.038,.047,'353636','Metal')
    for dx in (-.186,.186):p('Terrace stile',x+dx,y+side*.193,.571,.041,.046,.423,'333638','Metal')
 if L<3:return
 face('SPRK coping',0,H-.14,L+.13,.198,'dfdbd3',depth=.222,d=.42)
 face('Stone course',0,3.49,L+.126,.392,pale,depth=.269,d=.414)
 face('Stone base',0,.04,L+.08,.38,pale,depth=.22,d=.21)
 count=3 if south else max(1,round(L/3.47))
 width=.79*L if south else L
 for j in range(count):
  x=-L/2+width*(j+.5)/count
  w=min(1.77,.53*width/count)
  for z,h in [(.58,2.69),(4.52,2.79),(8.6,2.33)]:
   face('SPRK lintel',x,z+h,w+.09,.28,pale,depth=.264,d=.255)
   face('SPRK light',x,z,w,h,'314854','Glass',.21,.096)
   face('Central stile',x,z,.076,h,metal,'Metal',.292,.064)
   for f in (.325,.739):face('Sash rail',x,z+h*f,w,.058,metal,'Metal',.285,.073)
  for z,h in [(3.882,.621),(7.61,.984)]:
   face('Limestone infill',x,z,w,h,'bcad96',depth=.231,d=.154)
   face('Infill joint',x,z+h*.49,w,.023,'857965',depth=.32,d=.024)
