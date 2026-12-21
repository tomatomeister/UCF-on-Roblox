"""Street elevations. Keys match the campus map photos in references/studies.json.
Heights use estimated 3.7 m floors. All ornament stays outside the collision model.
"""
import shapely as s
profiles={
 'a308490556':(20,4,'a0785b'),
 'a309479598':(30,3,'997b67'),
 'a308490504':(80,3,'88554a'),
 'a588865226':(90,3,'884e3e'),
 'a308490604':(14,3,'90543f'),
 'a308490482':(116,4,'ae805f'),
 'a309479830':(8,2,'694039')}
def finish(part,i,a,b,g):
 k,n,_=profiles[i]
 L=abs(b-a);u=(b-a)/L;c=(a+b)/2;H=3.7*n
 out=u*1j
 if g.contains(s.Point((c+out*.2).real,(c+out*.2).imag)):out=-out
 cream='e5daca';metal='a3a6a1';dark='26363f'
 def f(name,x,h,w,t,d,color,m='Concrete',offset=.2):
  part(name,c+u*x+out*offset,h,(w,t,d),color,m,u,CanCollide=False)
 def pane(x,h,w,t,color=dark,bars=1):
  f('Recess shadow',x,h,w+.14,t+.16,.07,'373331',offset=.16)
  f('Tinted pane',x,h,w,t,.08,color,'Glass',.21)
  for direction in [-1,1]:f('Aluminum head and sill',x,h+direction*t/2,w+.12,.073,.18,metal,'Metal',.25)
  for j in range(bars+1):f('Glazing cap',x+w*(j/bars-.5),h,.061,t,.08,metal,'Metal',.284)
 if k in (123,998,156,157,158):
  final_studies(k,L,f,pane)
  return
 if str(k) in mapping:
  campus(k,n,L,f,pane)
  return
 if k==14:
  f('Overhanging roof',0,H,L+.59,.61,1.66,'d3c9b9')
  count=max(1,round(L/1.64));pitch=L/count
  for j in range(count):
   x=(j+.5)*pitch-L/2
   f('Brick blade',x-pitch/2,8.57,.199,4.35,.73,'824a39','Brick')
   pane(x,9.17,pitch*.57,2.15)
   if j%6 in (0,1,2):
    for z in (1.86,5.46):pane(x,z,pitch*.53,1.62)
  return
 if k==8:f('Dark fascia',0,H-.31,L+.14,1.09,.62,'403f43','Slate')
 if k==80 and abs(c-complex(122,105))<14:
  f('Rotunda pier',-L/2,5.51,.34,H,.61,cream,offset=.36)
  f('Clerestory glass',0,7.1,L,6.76,.18,'334655','Glass',.23)
  f('Entrance glass',0,1.68,L,3.34,.14,'2c3c40','Glass',.24)
  for j in range(1,max(2,round(L/1.22))):
   f('Rotunda mullion',L*(j/max(2,round(L/1.22))-.5),5.42,.088,10.82,.14,cream,'Metal',.36)
  for h in (3.7,7.41,10.98):f('Rotunda band',0,h,L+.16,.67,.63,cream,offset=.31)
  f('Canopy',0,H+.37,L+.88,.26,2.51,'ede9e0',offset=.82)
  return
 if k==116 and c.imag> -155 and 190<c.real<251:
  for level in range(n):
   h=level*3.7
   pane(0,h+1.88,L-.08,3.35,'537f8c',max(1,round(L/1.53)))
   f('Spandrel',0,h+3.4,L,.6,.23,'a1adb1','Metal',.32)
   f('Sunshade',0,h+3.09,L,.11,.81,'d7dedb','Metal',.54)
  return
 if k==20:
  for level in range(n):
   f('Cast concrete ribbon',0,level*3.7+3.38,L,.93,.12,'c3c1b6')
  if L>24:
   for side in [-1,1]:f('Brick return',side*(L/2-.51),H/2,1.07,H,.72,'94684e','Brick')
 if k in (80,90):
  f('Limestone base',0,1.93,L,3.83,.12,cream)
  f('Outer pilaster',-L/2+.44,H/2,.91,H,.62,cream)
  f('Stone lintel',0,3.64,L,.45,.72,cream)
 pitch={20:7.7,30:3.51,80:3.59,90:3.49,116:8.62,8:3.94}[k]
 count=max(1,round(L/pitch));w=L/count
 for j in range(count):
  x=(j+.5)*w-L/2

  if k in (80,90):
   f('Arcade recess',x,1.64,w-.47,3.12,.12,'3b3834',offset=.34)
   f('Arcade column',x-w/2,1.71,.51,3.43,.76,cream,offset=.45)
  for level in range(int(k in (80,90)),n):
   h=level*3.7+1.92
   if k==20:pane(x,h,w*.36,1.97,dark,2)
   elif k==116:
    pane(x,h,w*.78,1.96,'47606c',max(2,round(w/1.62)))
    f('Dark brick band',x,h+1.41,w,.58,.14,'554946','Brick')
   elif k in (80,90):
    pane(x,h,w*.48,2.16,'314452',2)
    f('Transom',x,h+.65,w*.49,.072,.11,cream,'Metal',.3)
   else:
    pane(x,h,w*.39,1.61,'354347',2)
    f('Masonry sill',x,h-.89,w*.39+.31,.18,.31,'c2af97',offset=.27)
    if k==8:f('Pier',x-w*.36,H/2,.29,H-.94,.6,'694039','Brick')

# The map joins are explicit so that regeneration does not infer styles from names.
import json
from pathlib import Path
mapping=json.loads(Path('references/additional.json').read_text())
groups=[
 ((9,10,11),2,'794b3a'),((32,),4,'8e7965'),((86,),4,'9c7960'),
 ((102,108,109,110),3,'d99558'),((104,106,111,113),3,'e6c992'),
 ((105,107,112,114),2,'e8d09c'),((100,),1,'d8b392'),((402,),1,'8a5339'),
 ((6,),2,'918577'),((13,29),2,'855844'),((16,),2,'d6cfc2'),((19,),2,'754435'),
 ((27,),1,'965e4b'),((49,),1,'c6bbaa'),((51,87),2,'894838'),((71,),1,'774637'),
 ((77,),3,'dbc77c'),((93,),4,'a96549'),((99,),3,'ab7c68'),((121,),4,'9b563f'),
 ((127,),3,'aa6850'),((128,),4,'c7b995')]
for keys,floors,tint in groups:
 for number in keys:
  profiles[mapping[str(number)][0]]=(number,floors,tint)
pitched={100,104,105,106,107,110,111,112,113,114,402}
def roof(fill,g,k,H):
 # Offset courses follow the concave wings and courtyards.
 color='74695f' if k==115 else 'a45d40' if k==100 else '795647' if k==402 else 'b8b5a8'
 for j in range(10):
  shape=g.buffer(.45-j*.78,join_style=2,mitre_limit=1.7)
  if shape.is_empty:break
  fill(shape,H+.27+j*.155,.163,color,'Concrete',.35)

def campus(k,n,L,f,pane):
 h=n*3.7
 pale='eee4ce';bronze='473935'
 def row(target):
  count=max(1,round(L/target));w=L/count
  return [((j+.5)*w-L/2,w,j) for j in range(count)]
 if k in (9,10,11):
  f('Mansard fascia',0,h-.39,L+.35,1.22,1.08,'424248','Slate')
  f('Shadow course',0,h-1.04,L,.125,.9,'d6c6a1')
  for x,w,j in row(4.8):
   for y in (1.85,5.39):pane(x,y,1.07,1.7,'393739')
   f('Projecting brick pier',x-.91,h*.43,.31,h*.86,.66,'794b3a','Brick')
  return
 if k in (32,86):
  for z in range(n):
   f('Stone bed joint',0,3.7*z+.12,L,.15,.4,'b59e86')
   for x,w,j in row(3.55):
    pane(x,z*3.7+1.89,1.45 if k==32 else 1.17,1.52,'3f4344')
    f('Stone lintel',x,z*3.7+2.76,1.66,.15,.37,pale)
  return
 if str(k) in extra and k!=101:
  second(k,n,L,f,pane,row)
  return
 if 101<=k<=114:
  f('Sandstone plinth',0,.48,L,.96,.42,'bb8659')
  f('Ivory eave',0,h,L+.34,.24,1.12,pale)
  for x,w,j in row(4.05):
   center=abs(x)<.51*w and L>11
   if center:f('Accent bay',x,h/2,w-.1,h-.16,.1,'c38455' if k!=110 else 'ebc98a',offset=.154)
   for level in range(n):
    y=level*3.7+1.87
    wide=center and k in (105,107,112,114)
    pane(x,y,min(w*.78,2.44 if wide else 1.31),3.18 if wide else 1.91,'3e4548',3 if wide else 1)
    f('Sash',x,y,.99 if not wide else 2.22,.069,.1,pale,'Metal',.3)
    if center and level and not wide and k not in (108,109):
     for j2 in range(4):
      f('Green hood',x,y+1.04-j2*.135,1.92,.17,.23,'305349','Metal',.36+j2*.185)
  return
 if k in (16,49,128):
  if k==16:f('Brick dado',0,1.31,L,2.62,.4,'865746','Brick')
  if k==128:
   for x,w,j in row(1.35):f('Sheet metal rib',x,h/2,.054,h,.33,'b3a688','Metal')
  for x,w,j in row(4.6 if k!=128 else 5.5):
   pane(x,h*.67 if k!=49 else h*.51,2.93 if k==128 else 1.05,2.04 if k==128 else 1.05,'4d5455')
  return
 if k in (6,13,19,27,29,71,77,100,402):
  c='afa494' if k==6 else 'f1e9db' if k not in (77,402) else 'dcd08e' if k==77 else '734126'
  f('Deep fascia',0,h-.43,L+.16,.98 if k!=6 else 1.87,1.05,c)
  for x,w,j in row(4.5 if k!=6 else 2.36):
   if k in (19,27,402) and j%3!=1:continue
   f('Portico pier',x-w*.46,(h-1)/2,.33,h-1,.61,c)
   pane(x,1.65,w*.74,2.5,'2e3434',3)
  return
 for level in range(n):
  y=3.7*level
  if k==121 and level:f('Metal cladding',0,y+1.85,L,3.69,.06,'c9d3db','Metal',.154)
  if k in (51,87,99,93,127):f('Stone string course',0,y+.6,L,.185 if k!=99 else .59,.37,pale)
  for x,w,j in row(5.3 if k in (93,99) else 4.25):
   if k==121 and not level and j%4:continue
   width={121:.42 if j%3 else .79,51:.48,87:.37,99:.96,93:.85,127:.87}[k]
   pane(x,y+1.97,w*width,1.18 if k==127 else 1.64,'37505f',3 if width>.7 else 1)
   if k==51 and not level:f('Colonnade',x-w*.49,1.79,.43,3.58,.78,pale)
   if k==99:f('Horizontal shade',x,y+2.96,w,.17,.87,'dfddda')

extra=json.loads(Path('references/extra.json').read_text())
mapping.update(extra)
for keys,n,c in [
 ((407,404),1,'e0d4bb'),((406,403,409),2,'d1b992'),((401,),2,'e2dfd8'),
 ((410,411),2,'76443b'),((413,405),1,'8b5040'),((21,),3,'ad724a'),((5,),3,'904f4a'),
 ((24,73,65,4,7),1,'925541'),((22,540),1,'dbd9bf'),((120,),4,'774938'),
 ((124,),1,'bbc2b9'),((126,),2,'a39783'),((81,),1,'976043'),((101,),3,'deae6d'),
 ((96,),2,'c2b68d'),((75,),2,'986453'),((74,),2,'adaba5')]:
 for k in keys:profiles[extra[str(k)][0]]=(k,n,c)
houses={407,404,406,403,409,401,410,411,413,405}
pitched.update(houses|{24,65,126,124,81})
def portico(part,g,k,H):
 # Prefer a long elevation facing the central road through Greek Park.
 pts=[complex(x,y) for x,y in g.simplify(.24).exterior.coords]
 def rating(edge):
  a,b=edge
  return min(abs(b-a),24)-.42*abs((a+b)/2-(-510+388j))
 a,b=max(zip(pts,pts[1:]),key=rating)
 u=(b-a)/abs(b-a);c=(a+b)/2
 out=1j*u
 if g.contains(s.Point((c+out*.21).real,(c+out*.21).imag)):out=-out
 width=min(9.4,abs(b-a)*.85)
 if width<4:return
 def post(label,x,y,z,w,h,d,color):
  part(label,c+out*y+u*x,z,(w,h,d),color,'Concrete',u,CanCollide=False)
 post('Recess',0,.39,1.53,2.39,3.06,.12,'3c3632')
 for side in (-1,1):
  post('Entry panel',side*.532,.48,1.34,1.014,2.68,.11,'84312c' if k==411 else '393637')
  for j in (.23,.46):
   post('Porch column',side*j*width,1.73,H/2,.38,H,.42,'eee8d7')
   post('Capital',side*j*width,1.73,H-.28,.56,.2,.57,'fff9e7')
 post('Porch soffit',0,1,H,width+.52,.42,2.44,'ede7d6')
 for j in range(9):
  post('Gable',0,1,H+.29+j*.152,width*(1-j/9),.16,2.2,'dbd6c6')

def second(k,n,L,f,pane,row):
 h=n*3.7
 if k==74:return
 if k in houses:
  f('Eaves',0,h,L+.28,.22,.64,'f2eddf')
  for x,w,j in row(3.48):
   for level in range(n):
    y=level*3.7+1.93
    pane(x,y,1.18,1.78,'334044',2)
    f('Window sash',x,y,1.25,.06,.11,'f7f2df','Metal',.29)
    if k in (411,410,405,404):
     for side in (-1,1):f('Shutter',x+side*.79,y,.3,1.86,.11,'473530','Wood',.23)
    if k in (407,406):
     for j2 in range(4):f('Arch',x,y+.92+j2*.1,1.2-.063*j2*j2,.119,.09,'3c4145','Glass',.245)
  return
 if k==75:
  for j in range(6):f('Limestone course',0,.8+j*1.21,L,.11,.384,'d3b99b')
  if L<14:return
 if k in (4,22,24,540,7,81,73,65,96):
  f('Fascia',0,h-.26,L,.54,.84,'4e4942' if k==540 else 'ebdfcd')
 if k==120:
  f('Panel crown',0,h-.63,L,1.28,.67,'ecebe8')
  f('Panel return',-L/2+.67,h/2,1.35,h,.39,'e4e2dc')
 if k==124:
  for x,w,j in row(2.9):
   f('Translucent sidewall',x,1.61,w,3.18,.17,'b3bbb9','Glass')
   f('Support',x-w*.5,1.74,.072,3.44,.49,'828983','Metal')
  return
 for level in range(n):
  y=level*3.7
  if k==5:
   f('Projecting ledge',0,y+3.53,L,.51,1.16,'d3cfbf')
   if level:f('Precast apron',0,y+.69,L,1.4,.68,'ccc7b5')
  for x,w,j in row(3.92 if k!=120 else 5.15):
   if k==120 and level:
    pane(x,y+1.79,w*.97,3.56,'334553',4)
    for dz in [.92,1.83,2.74]:f('Glazing rail',x,y+dz,w,.07,.09,'a4a6a6','Metal',.31)
    continue
   if k in (5,21,96):f('Vertical pier',x-w*.49,y+1.85,.264,3.7,.68,'ded7ca' if k==5 else 'bca37c')
   if k in (4,22,24,540) and j%3:continue
   if k==126 and level:f('Sun hood',x,y+2.94,2.31,.266,.88,'a49e8c')
   pane(x,y+(2.25 if k==5 else 1.85),w*(.34 if k in (21,5,4) else .64),1.56 if k==5 else 2.01,'35454a',2)

profiles.update({'a1373673704':(123,3,'945e48'),'a308490562':(998,3,'b08461'),
 'a1370977614':(156,5,'ae6649'),'a1370977612':(157,5,'ae6649'),'a1370977610':(158,5,'ae6649')})
pitched.update({156,157,158})
def final_studies(k,L,f,pane):
 if k==123:
  f('Pale top floor',0,9.26,L,3.73,.085,'d5dce0','Metal',.154)
  for j in range(11):f('Cladding seam',0,7.48+.326*j,L,.028,.07,'a5b2ba','Metal',.201)
  f('Buff course',0,6.18,L,.32,.35,'d8b584','Brick')
  count=max(1,round(L/3.86));pitch=L/count
  for j in range(count):
   for level in range(3):
    x=(j+.5)*pitch-L/2;y=1.85+3.7*level
    width=pitch*(.59 if level!=1 else .49)
    pane(x,y,width,2.54 if level==2 else 2.07,'476c80',3 if j%2 else 2)
    f('Window rail',x,y+.63,width,.066,.08,'d3d5ce','Metal',.302)
 elif k==998:
  for j in range(3):
   pane(0,1.8+3.7*j,L-.3,3.46,'28445d',max(2,round(L/1.67)))
   f('Glazed band',0,3.28+3.7*j,L,.623,.22,'546e88','Glass',.24)
   f('Canopy',0,3.69+3.7*j,L+.26,.19,.87,'33383f','Metal',.41)
  if L>12:f('Brick return',L*.34,4.61,L*.26,9.22,.67,'b18463','Brick',.39)
 else:
  count=max(1,round(L/3.75));pitch=L/count
  f('Metal fascia',0,18.38,L+.18,.25,.93,'ebe6da','Metal')
  for j in range(count):
   x=(j+.5)*pitch-L/2
   if j%6 in (0,1):
    f('Ivory panel',x,12.97,pitch,10.93,.09,'e3ded8',offset=.145)
   else:
    f('Tan panel',x,13.04,pitch,10.81,.09,'aa8363',offset=.145)
   for level in range(5):
    y=1.88+level*3.7
    width=min(pitch*.66,1.84 if j%3==1 else 1.17)
    pane(x,y,width,1.59,'384650',2)
    f('Sash',x,y+.083,width,.068,.089,'dcd9cf','Metal',.285)
   if j%5==1:
    f('Window canopy',x,17.88,pitch*.81,.16,1.07,'7b8283','Metal',.51)
