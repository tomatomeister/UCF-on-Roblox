"""Individual, district and mapped support studies for the 122 baseline records."""
from pathlib import Path
import csv,math
import shapely as s
from details import pair,kit
from district import axes

def ids(numbers):
 return {'a'+n for n in numbers.split()}
# Explicit baseline identifiers keep geometry independent of the working inventory.
baseline=set(Path('references/baseline13.txt').read_text().split())
hotel=ids('1839585486 1839585488')
libra=ids('309479642 309479786 309479950')
arts=ids('319837382 319837386')
industrial=ids('342122474 342122476 309480082 922992000 309479732 2833561050')
greek=ids('319837326 1216307586 1216307588 1216307590')
seating=ids('2698113458 2698113464 315876490')
green=ids('1253577698 2852180376')
studies=ids('2852180376 1113519478 613254396 1373670860 2732683656 2833561050 619689180 319837326 542574628 542574632 542574634 788508744 309479732 309480216 309480096 2935779024 2935779026 2935779028 2935779030 315876490 1839585488 1216307586 1216307588 1216307590 4228005 2698113458 309479674 922992000 542581700 542581696 319837354 1652843846 542581704 308490634 319837332 319837382 1654448016 309479642 309479950 319837340 309479808 309479844 309480188 315870004 315876478 609830006 308490426 309479786 319837386 309479800 308490436 342122474 342122476 542574626 1839585486')
tank='a309480216'
def shelter(i,t):
 return t['building']=='roof' or t.get('amenity')=='shelter' or i=='a542574626'
def stadium_aux(i):
 return 2698222550<=int(i[1:])<=2698222586 and i!='a2698222558'
def levels(i,t,g):
 if i in ('a309479674','a542581700'):return 1
 if i=='a1839585488':return 1
 if i in hotel:return 5
 if i in libra:return 4
 if i in greek or i in arts:return 2
 if i==tank:return 5
 if i in green or stadium_aux(i) or g.area<205 or t.get('amenity')=='toilets':return 1
 if i in ids('609830006 308490426 319837340'):return 3
 if i in ids('342122476 542581696 1929169202 319837354 1652843846'):return 1
 return int(t.get('building:levels',2))
def finish(i,t,g):
 if i in ('a542581696','a319837354','a1652843846'):return 'bb7e5b' if i=='a1652843846' else 'd3b796'
 if i in hotel:return 'dedbce'
 if i in libra:return 'ad7653' if i!='a309479786' else '917565'
 if i=='a922992000':return '935846'
 if i in ('a309479674','a542581700'):return 'ddc7a6'
 if i in industrial:return 'beb5a1'
 if i in arts:return '854d3e'
 if i in green or i==tank:return 'bcbfc0'
 if i in greek:return '985c4b' if i.endswith(('90','26')) else 'c9baa7'
 if stadium_aux(i):return 'aea697'
 if i=='a609830006':return 'b08062'
 if i=='a308490426':return '8f5540'
 if i=='a319837340':return 'deb47d'
 return 'b8ae9c' if g.area<205 else 'a16b53'
def classify(i,t):
 if i in studies:return 'photo-informed exterior'
 return 'estimated shell'

def detail(put,i,a,b,g,H,n):
 L=abs(b-a);c=(a+b)/2;u=(b-a)/L
 if not g.contains(s.Point(*pair(c+.25j*u))):u=-u
 def trim(label,x,y,w,h,col,mat='Concrete',z=.211,d=.146):
  put(label,c+u*complex(x,-z),y,(w,h,d),col,mat,u,CanCollide=False)
 def glass(x,y,w,h,bays=2):
  trim('Recess',x,y,w+.16,h+.15,'3a3935')
  trim('Reflective glazing',x,y,w,h,'304c59','Glass',.302,.063)
  for k in range(bays+1):trim('Mullion',x+w*(k/bays-.5),y,.056,h+.03,'d1cec2','Metal',.352,.061)
  for sign in [-1,1]:trim('Sash rail',x,y+h*.5*sign,w+.14,.071,'cecabc','Metal',.339,.115)
 def grid(pitch):
  cols=max(1,round(L/pitch));w=L/cols
  for k in range(cols):yield (k+.5)*w-L/2,w,k
 if i==tank:
  for h in (.6,H*.48,H-.44):trim('Tank band',0,h,L+.07,.157,'b1a798','Metal',.19,.163)
  return
 if stadium_aux(i):
  trim('Concrete fascia',0,H-.24,L,.45,'d5cfc1')
  if L>5:
   trim('Service recess',0,1.54,L*.61,1.26,'35393b')
   trim('Counter lip',0,.88,L*.66,.12,'797979','Metal',.42,.55)
  return
 if i=='a1839585488':
  front=c.real>-696 and c.imag>-318
  trim('Lobby cornice',0,H-.43,L+.25,.76,'443e39','Metal',.88,1.86)
  trim('Silver coping',0,H-.03,L+.31,.139,'d7d9d6','Metal',.91,1.91)
  if front:
   trim('Arrival walk',0,.076,L+.54,.09,'c5bcaa','Concrete',1.97,3.93)
   trim('Canopy soffit',0,H-.88,L+.34,.16,'664b37','Wood',1.49,3.18)
   trim('Lobby canopy',0,H-.43,L+.48,.78,'3c3735','Metal',3.13,.23)
   trim('Fascia trim',0,H-.016,L+.51,.113,'c6c7c3','Metal',3.15,.29)
  for x,w,j in grid(4.18):
   if front and -302<c.imag<-297 and j==0:
    trim('Lobby door',x,1.46,2.54,2.87,'2b3437','Metal',.39,.14)
    for side in (-1,1):
     trim('Door pane',x+side*.611,1.58,1.107,2.45,'546975','Glass',.48,.055)
     trim('Lobby handle',x+side*.148,1.31,.047,.69,'dad9ce','Metal',.55,.092)
   if front or j%3:
    glass(x,2.081,w-.15,3.85,3)
    trim('Transom bar',x,3.18,w,.072,'bab9af','Metal',.36,.085)
   if front:
    trim('Brick pier',x-w*.5,2.09,.47,4.18,'ac825e','Brick',2.57,.48)
    trim('Pier foot',x-w*.5,.27,.49,.54,'50453f','Brick',2.57,.5)
    trim('Pier cap',x-w*.5,4.03,.54,.12,'f0e6d5','Concrete',2.57,.56)
  return
 if i in hotel:
  trim('Hotel podium',0,1.86,L,3.7,'464a4e')
  trim('Roof return',0,H-.13,L+.23,.34,'f6f3e9','Concrete',.36,.71)
  for x,w,j in grid(3.68):
   if j%5==2:trim('Slate panel',x,H*.604,w,H*.79,'969795','Metal',.174,.07)
   glass(x,1.73,w*.83,2.86,3)
   for f in range(1,n):
    glass(x,1.92+f*3.7,w*.52,1.59)
    trim('Shade',x,2.81+f*3.7,w*.61,.087,'bdbbb3','Metal',.434,.47)
  return
 if i=='a309479674':
  trim('Burgundy fascia',0,H-.092,L+.07,.252,'6e322e','Metal',.434,.91)
  if L<7:return
  front=c.real<209
  for x,w,j in grid(4.46):
   if front and abs(x)<2.3:continue
   glass(x,1.79,w*.55,1.91,1)
  if front and L>10:
   trim('Portico soffit',0,3.3,5.44,.174,'f2e2be','Concrete',1.24,2.55)
   trim('Preschool entry',0,1.441,3.21,2.89,'352a29','Metal',.244,.187)
   for dx in (-.69,.69):
    glass(dx,1.44,1.31,2.68,1)
    trim('Push bar',dx,1.17,1.21,.083,'a2a09a','Metal',.41,.103)
   for sign in (-1,1):
    trim('Square portico post',sign*2.05,1.63,.71,3.27,'e2cba8','Concrete',1.75,.69)
    trim('Plinth',sign*2.05,.32,.83,.64,'c1ae8e','Concrete',1.75,.82)
    back=-sign*u
    put('Gable inset',c+u*complex(sign*1.31,-2.39),3.79,(.141,.86,2.62),'e3cfa6','Concrete',1j*back,cls='WedgePart',CanCollide=False)
    norm=math.hypot(2.74,.91);v=2.74/norm;t=-sign*.91/norm
    put('Porch beam',c+u*complex(sign*1.37,-1.29),3.88,(norm+.13,.216,2.71),'823a35','Metal',rot=[u.real*v,-u.real*t,u.imag,t,v,0,-u.imag*v,u.imag*t,u.real],CanCollide=False)
  return
 if i=='a922992000':
  trim('Plant coping',0,H-.075,L,.214,'dad6c9','Metal',.301,.62)
  trim('Pale parapet',0,H-.69,L,1.01,'a2937d','Concrete',.21,.248)
  if L>14:
   for x,w,j in grid(5.68):
    glass(x,2.96,w*.63,4.61,3)
    for z in (1.81,3.04,4.29):trim('Industrial transom',x,z,w*.645,.102,'a2a5a3','Metal',.364,.083)
    trim('Industrial pier',x-w*.438,3.08,.39,6.16,'8f5747','Brick',.344,.43)
  return
 if i=='a542581700':
  trim('Pool coping',0,H-.11,L+.07,.21,'f5ebd4','Concrete',.29,.503)
  if L>6:
   for x,w,j in grid(4.78):
    glass(x,1.72,w*.73,2.43,2)
    trim('Pool shade',x,3.027,w,.147,'e9e5dc','Concrete',.671,1.439)
  return
 if i in ('a542581696','a319837354','a1652843846'):
  office=i=='a1652843846'
  mail=i=='a319837354'
  trim('Pale fascia',0,H-.093,L+.19,.243,'eee7d8','Concrete',.32,.61)
  trim('Masonry base',0,.346,L,.63,'935f4e','Brick',.196,.21)
  for x,w,j in grid(3.73 if office else 4.24):
   if L<4.8:continue
   if mail:
    trim('Service panel',x,1.72,w*.79,1.67,'364143','Metal',.27,.126)
    trim('Counter',x,.878,w*.84,.112,'cdbda7','Concrete',.48,.662)
    trim('Panel header',x,2.62,w*.89,.137,'ede3d2','Concrete',.345,.45)
   else:
    glass(x,1.88,w*(.58 if office else .78),1.97,2)
    trim('Horizontal sash',x,2.36,w*(.58 if office else .78),.068,'e8ddc9','Metal',.368,.062)
    trim('Cast sill',x,.804,w*.82,.138,'eee4cc','Concrete',.396,.521)
   trim('Pier',x-w*.46,1.79,.253,3.58,'b57958' if office else 'd9b48e','Concrete',.365,.49)
  return
 # UCF STARS archival views of the reading center and theatre.
 if i=='a319837332':
  east=(-1j*u).real>.48 and c.real>-446
  trim('Copper eave',0,H+.15,L+.08,.24,'737b7f','Metal',.37,.69)
  if east:
   for x,w,j in grid(1.53):
    trim('Library curtain glass',x,H*.51,w-.023,H-.16,'385d65','Glass',.206,.103)
    trim('Glazing fin',x-w*.5,H*.51,.055,H-.11,'95a5a8','Metal',.313,.165)
   for z in (.26,1.27,2.41,3.48,4.51,5.77,6.75):
    trim('Glazing transom',0,z,L,.043,'b1bcbb','Metal',.333,.119)
   trim('Silver brow',0,H-.89,L+.05,.59,'b8c6c6','Metal',.375,.26)
  else:
   trim('Brick plinth',0,.41,L,.57,'935f43','Brick')
   trim('Tan belt',0,H-1.36,L,.81,'bc8f69')
   for x,w,j in grid(3.64):
    if j%3==1 and L>9:
     glass(x,1.85,1.69,2.92)
     glass(x,H-1.39,1.69,.82)
    elif c.real<-451:
     trim('Brushed panel',x,3.92,w-.049,2.74,'9eaab0','Metal',.444,.174)
     for z in (2.61,5.21):trim('Panel fixing',x,z,.11,.11,'555d61','Metal',.55,.048)
  return
 if i=='a319837382':
  trim('Theatre roof trim',0,H-.11,L+.11,.26,'dad9d0','Metal',.24,.43)
  if L>49 and c.imag<65:
   trim('Theatre silver screen',0,4.64,22.4,6.88,'c0c8cb','Metal',.23,.16)
   for k in range(39):trim('Rib',-10.83+.57*k,4.68,.037,6.75,'939b9f','Metal',.366,.08)
   for x in (-7,-2,3):glass(x,5.68,.84,.91,1)
   trim('Fly tower',9.31,5.12,5.74,10.24,'c0c6cb','Metal',.29,.61)
   for k in range(3):glass_x=8.37+k*.92;trim('Theatre stair glass',glass_x,4.78,.864,6.69,'36616a','Glass',.64,.086)
   for z in (2.86,4.37,5.86,7.35):trim('Stair sash',9.3,z,2.84,.063,'ced3cf','Metal',.712,.09)
   trim('Fly tower cap',9.31,10.24,6.01,.188,'e4e2db','Metal',.45,1.04)
   trim('Entry canopy',0,3.4,26.12,.32,'eeeadd','Concrete',1.91,3.42)
   for k in range(7):
    trim('Arcade pier',(k-3)*4,1.62,.47,3.24,'a16b53','Brick',3.22,.56)
    if k<6:trim('Theatre lobby glass',(k-2.5)*4,1.6,3.88,3.07,'2b434a','Glass',.72,.09)
  for x,w,j in grid(6.72):
   if L>49 and c.imag<65 and abs(x)<14:continue
   for z in (1.91,5.67):glass(x,z,1.05,1.09,1)
   if j%3==0:trim('Pale vertical',x+1.08,H/2,.45,H-.29,'deccb2')
  return
 if i in arts:
  trim('Silver cladding',0,H*.745,L,H*.51,'b9c0c4','Metal',.17,.079)
  for x,w,j in grid(3.28):
   for f in range(2):glass(x,1.91+f*3.7,w*.31,1.98,1)
   trim('Folded seam',x-w*.45,H*.75,.039,H*.5,'80878b','Metal')
   trim('Side shade',x-w*.18,5.61,.128,2.13,'747a83','Metal',.44,.59)
  return
 if i in libra:
  if i!='a309479786':
   trim('Roof edge',0,H+.08,L+.12,.19,'8e857b','Metal',.22,.42)
   for f in range(1,n):trim('Brick course',0,f*3.7,L,.124,'d4ad85','Concrete',.24,.17)
   if 6.2<L<8.6:
    for j in range(22):
     t=(j+.5)/22-.5
     top=(.5-abs(t))*L*.87+.09
     trim('Gable end',L*t,H+top*.5,L/22+.009,top,'ac6948','Brick',.26,.37)
     put('Gable core',c+u*complex(L*t,2.04),H+top*.5,(L/22+.009,top,4.27),'945e46','Brick',u,CanCollide=False)
    slope=math.hypot(1,.87)
    for side in (-1,1):
     v=1/slope;t=-side*.87/slope
     put('Standing seam roof',c+u*complex(side*L*.25,1.85),H+.17+L*.2175,(L*.5*slope+.28,.185,5.13),'4c4a42','Metal',rot=[u.real*v,-u.real*t,u.imag,t,v,0,-u.imag*v,u.imag*t,u.real],CanCollide=False)
    put('Attic opening',c-.49j*u,H+.86,(.086,.83,.83),'41352f','Metal',1j*u,Shape='Cylinder',CanCollide=False)
    return
   if L<6:return
  for x,w,j in grid(3.59):
   for f in range(n):
    y=1.89+f*3.7
    glass(x,y,1.36,1.61)
    trim('Pale lintel',x,y+.91,1.66,.16,'e1dacc','Concrete',.294,.36)
  return
 if i=='a319837340':
  trim('White eave',0,H-.055,L+.15,.197,'fcf4df','Concrete',.29,.58)
  for x,w,j in grid(4.16):
   wide=L>16 and abs(x)<4.17
   if wide:trim('Cream stucco',x,H/2,w,H,'f2dfbd','Concrete',.18,.049)
   for f in range(3):
    if wide and not f:
     trim('Arcade shade',x,1.19,w*.72,2.38,'423429','Concrete',.264,.079)
     for k in range(12):
      t=(k+.5)/12-.5
      arch=.47*math.sqrt(1-4*t*t)
      trim('Arch shade',x+t*w*.72,2.37+arch/2,w*.061,arch,'423429','Concrete',.264,.079)
     continue
    glass(x,1.97+f*3.7,1.27,1.83,1)
    trim('Sash',x,1.97+f*3.7,1.29,.064,'948e81','Metal',.36,.056)
    trim('Window stool',x,.994+f*3.7,1.52,.12,'e2cfb6','Concrete',.35,.38)
  return
 if i=='a609830006':
  for x,w,j in grid(4.23):
   if j%5==3:continue
   for f in range(n):
    y=1.93+3.7*f
    glass(x,y,w*.68,2.79 if not f else 2.24,3)
    trim('White crossbar',x,y+.41,w*.69,.082,'f4f2e5','Metal',.38,.091)
    trim('Cast lintel',x,y+(1.56 if not f else 1.22),w*.79,.21,'e9e0cf','Concrete',.34,.48)
   if j%3==0:trim('Entry pier',x-w*.46,H/2,.57,H,'e5dfcc','Concrete',.38,.74)
  return
 if i=='a308490426':
  if L<10:return
  for f in range(n):
   glass(0,1.8+f*3.7,L-.42,2.5,max(2,round(L/1.59)))
   trim('Cast spandrel',0,3.37+f*3.7,L,.67,'cac4b9','Concrete',.475,.58)
  for x,w,j in grid(6.31):
   trim('CREOL pier',x,H*.51,.49,H*1.02,'e1dcd2','Concrete',.74,.83)
   for k in range(8):trim('Raked parapet',x+w*((k+.5)/8-.5),H-.84+.102*k,w/8+.018,.16,'f4efe7','Concrete',.64,.24)
  return
 if i in green:
  trim('Translucent panel',0,H*.41,L,H*.73,'a4b2ac','Glass')
  for x,w,j in grid(1.62):trim('Frame',x,H*.49,.079,H*.97,'7c8788','Metal',.31,.09)
  return
 if i in industrial or g.area<205 or i.startswith('a542574'):
  if L>6 and not i in green:
   for x,w,j in grid(12):
    if j==0 and i in industrial:
     trim('Bay',x,1.66,min(3.78,w-.13),3.21,'737578','Metal')
     for k in range(10):trim('Slat',x,.25+k*.31,min(3.56,w-.25),.244,'b2b2a8','Metal',.302,.069)
    else:
     trim('Vent panel',x,2.29,1.61,.79,'585854','Metal')
     for k in range(5):trim('Louver',x,1.99+k*.15,1.49,.064,'96988e','Metal',.32,.132)
  trim('Gutter',0,H-.04,L+.24,.21,'a2a19a','Metal',.32,.39)
  return
 for x,w,j in grid(4.12):
  for level in range(n):
   y=1.94+level*3.7
   glass(x,y,w*(.34 if i in greek or i=='a319837340' else .54),1.59)
   trim('Sill',x,y-.87,w*.61,.129,'dfd3c3','Concrete',.354,.402)
   if i=='a319837326':
    for side in [-1,1]:trim('Shutter',x+.235*side*w,y,.36,1.74,'4f5456','Wood',.27,.12)
   if i=='a319837340' and level and j%4==2:trim('Window hood',x,y+.92,w*.66,.25,'32594d','Metal',.65,.97)
 trim('Crown lip',0,H-.23,L+.15,.24,'dfd8ca','Concrete',.39,.67)

def stands(part,fill,i,g):
 # Narrow courses rise away from the playing surface, following the original footprints.
 if i!='a315876490':
  x,y,X,Y=g.bounds
  for j in range(12):
   a=x+j*(X-x)/12
   k=11-j if i=='a2698113458' else j
   shape=g.intersection(s.box(a,y-1,a+(X-x)/12,Y+1))
   fill(shape,.42+k*.372,.39,'a19e96' if k%3 else 'd0c7b6','Concrete',.1)

  if i=='a2698113458':
   # West grandstand. The mapped centre extension carries the press cabin.
   o=complex(396,626)
   p,sign,*_=kit(part,[],o,1j)
   def accent(label,x,y,z,w,d,h,col,mat='Metal'):
    p(label,x,y,z,w,d,h,col,mat,CanCollide=False)
   accent('Press base',0,1.56,4.39,15.83,5.7,.265,'6a6863')
   for x in (-7.4,-3.7,0,3.7,7.4):
    for y in (-.79,3.82):accent('Press leg',x,y,0,.26,.26,4.4,'686e70')
   accent('Track press cabin',0,1.56,4.64,15.63,5.48,3.57,'b5aca0','Concrete')
   accent('Track press window',0,-1.21,5.54,14.85,.15,2.08,'2f4650','Glass')
   for j in range(-6,7):accent('Track mullion',j*1.224,-1.31,5.48,.087,.15,2.21,'b6b8b6')
   accent('Track canopy',0,1.35,8.21,16.97,6.78,.31,'e5e0d3')
   for side in (-1,1):
    for k in range(6):
     accent('Grandstand support',side*(3.3+4.52*k),-2.58,0,.27,.31,2.59,'686e70')
    for k in range(6):
     height=.43+(5-k)*.372
     accent('Bleacher rail',side*13.84,-(3.69+1.74*k),height,26.21,.31,.141,'b3b5b4')
