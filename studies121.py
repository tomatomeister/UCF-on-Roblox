"""Ara Drive and McCulloch Road exterior studies. Metric dimensions are inferred."""
from studies119 import frame
import shapely as shp
from district import axes
lab='a1113519478'
training='a613254396'
custom={lab,training}
def create(put,parts,i,g,fill):
 o,u,L,D=axes(g)
 if i==training:
  if u.imag<0:u=-u
  p,_=frame(put,parts,o,u)
  green='365343'
  p('Brick enclosure',0,0,.01,L,D,4.11,'945846','Brick',CanCollide=True)
  for side in (-1,1):
   p('Eaves',side*(L/2+.11),0,4.035,.15,D+.57,.28,green,'Metal')
   p('Roof panel',side*L/4,0,4.14,L/2+.26,D+.52,.161,green,'Metal')
   p('Side shade',0,side*(D/2+.61),2.743,5.18,1.32,.147,green,'Metal')
   for end in (-1,1):
    p('Downspout',side*(L/2+.06),end*(D/2-.107),.057,.124,.17,4.02,green,'Metal')
   p('Wall lamp',L/2+.11,side*2.329,3.478,.248,.314,.156,'585048','Metal')
   p('Lamp diffuser',L/2+.11,side*2.329,3.435,.221,.283,.043,'ede6d2','Glass')
  for j in range(15):p('Standing seam',0,-3.57+.51*j,4.299,L+.49,.035,.049,'44664f','Metal')
  p('Roof ridge',0,0,4.3,.226,D+.56,.083,'334e43','Metal')
  for y in (-3,-2.18,-1.5,1.19,2.16,2.88):
   p('Hedge',L/2+.73,y,.014,1.12,1.19,.878,'475c27','Grass',Shape='Ball')
  return 4.35
 if u.real<0:u=-u
 origin=1131.0-1115.4j
 p,sign=frame(put,parts,origin,u)
 cream='efe9d9'; dark='424347'; metal='7f8585'
 h=5.45
 fill(g,h,.19,'eeeae1','Concrete',.08)
 fill(g,.085,.108,'bbb7ab','Concrete',.08)
 # Leave the projecting western wing open below the lintels.
 coords=max(shp.get_parts(g),key=lambda r:r.area).simplify(.25).exterior.coords
 for a,b in zip(coords,list(coords)[1:]):
  a,b=complex(*a),complex(*b)
  if abs(b-a)>24 and ((a+b-2*origin)/(2*u)).real < -10:
   if ((a-origin)/u).imag<0:a=origin-11.92*u
   else:b=origin-11.92*u
  m=(a+b)/2
  q=(m-origin)/u
  v=(b-a)/abs(b-a)
  wall,_=frame(put,parts,m,v)
  west=q.real<.2 and q.imag<-.9
  low=3.52 if west else .06
  wall('Limestone wall',0,0,low,abs(b-a)+.043,.213,h-low,cream,'Concrete',CanCollide=True)
  wall('Parapet trim',0,0,h-.065,abs(b-a)+.071,.277,.118,metal,'Metal')
 p('Lab rear wall',-5.926,0,.08,12.15,.22,h-.08,cream,'Concrete',CanCollide=True)
 p('Loading shutter',-4.77,-.145,.095,4.21,.091,3.31,'655f58','Metal')
 for j in range(15):p('Shutter rib',-4.77,-.209,.24+j*.2,4.17,.037,.026,'56534e','Metal')
 for x in (-11.91,-5.94,0):p('Bay pier',x,-7.748,.065,.59,.58,3.51,cream,'Concrete',CanCollide=True)
 p('Side lintel',-11.866,-3.89,3.52,.348,7.99,1.94,cream,'Concrete')
 p('Side pier',-11.866,0,.064,.612,.57,3.58,cream,'Concrete',CanCollide=True)
 x=13.36
 p('Entrance slab',x,-1.38,.023,6.94,2.96,.117,'d6d3c5','Concrete',CanCollide=True)
 p('Portal panel',x,-.382,.137,4.05,.641,5.51,'868d90','Metal')
 p('Entry glazing',x,-.747,.144,3.86,.097,2.622,'253339','Glass')
 for dx in (-1.89,-.87,0,.87,1.89):p('Entry stile',x+dx,-.83,.143,.063,.087,2.624,'66686b','Metal')
 for z in (.159,2.243,2.732):p('Transom',x,-.835,z,3.84,.081,.067,'747479','Metal')
 for dx in (-.084,.084):p('Entry pull',x+dx,-.925,.905,.043,.11,.471,'cbccbf','Metal')
 p('Door hood',x,-1.125,2.81,4.32,1.91,.106,'45484c','Metal')
 for dx,letters in ((-2.57,'MAE'),(2.57,'OML')):
  p('Letter tower',x+dx,-.728,.11,1.32,1.579,5.979,dark,'Metal')
  for j,c in enumerate(letters):sign(c,x+dx,-1.569,5.49-j*.789,.861)
 for xx in (4.47,7.55,24.57):
  p('Utility door',xx,-.147,.088,1.31,.122,2.21,'898c86','Metal')
  p('Door jamb',xx,-.245,2.28,1.434,.173,.083,'53575a','Metal')
 for xx in (2,6,18.55,23.13,28.2):
  p('Wall pack',xx,-.219,4.24,.327,.284,.26,'69645e','Metal')
 for xx,yy in ((-3.3,5),(-3.26,11),(22.2,5),(22.15,11)):
  p('Roof curb',xx,yy,h,1.68,1.57,.326,'858383','Metal')
  p('Roof vent',xx,yy,h+.319,.82,.831,1.047,'b3b6b1','Metal')
  p('Vent cap',xx,yy,h+1.358,1.08,1.06,.186,'818284','Metal')
 # Front yard visible from the public approach.
 for xx in (1.17,8.43,18.14,26.73):
  p('Fence end',xx,-3.31,.072,.084,.084,1.94,'666862','Metal')
 for left,right in ((1.17,8.43),(18.14,26.73)):
  middle=(left+right)/2
  for z in (.245,1.924):p('Fence rail',middle,-3.31,z,right-left,.056,.059,'848982','Metal')
  for j in range(1,22):
   p('Fence upright',left+(right-left)*j/22,-3.31,.25,.032,.032,1.683,'72776f','Metal')
 return h+.053

def paving(put,road):
 # Follow the existing mapped driveway terminus and grade instead of a flat raised slab.
 road(put,1145.374719-1122.476965j,1144.56-1116.89j,6.72,.033,.104,'616362','Asphalt','Lab approach',.75)
 road(put,1141.05-1117.27j,1148.12-1116.61j,1.63,.062,.104,'ccc5b5','Concrete','Lab landing')
 road(put,1130.94-1117.89j,1140.95-1116.96j,4.84,.028,.106,'bdb9aa','Concrete','West apron')
 road(put,1148.24-1116.56j,1161.09-1115.36j,4.41,.029,.104,'bdb9aa','Concrete','East apron')
 road(put,1148.37-1120.88j,1147.12-1134.92j,7.04,.027,.105,'616362','Asphalt','Visitor parking')
