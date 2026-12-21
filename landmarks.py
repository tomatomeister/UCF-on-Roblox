import reflecting,memory_mall,knights_plaza
from details import *
import shapely as s
def facade(put,parts,k,a,b,g,height,cut):
 L=abs(b-a);q=(a+b)/2;u=(b-a)/L
 if not g.contains(Point(*pair(q+u*.45j))):u=-u
 p,sign,*_=kit(put,parts,q,u)
 if k in ['1','137','88'] and L>6:
  n=math.ceil(L/6)
  top={'1':height,'137':height,'88':8}[k]
  if k=='1':
   p('Canopy',0,-1.45,4.12,L,3.4,.53,'efe5d4','Concrete')
   p('Frieze',0,-.47,8.1,L,.85,1.07,'f4e5cf','Concrete')
  p('Entablature',0,-1.06,top-.51,L,2.55,.61,'fff4d9' if k=='1' else 'ddb88e','Concrete')
  for j in range(n):
   x=L*((j+.5)/n-.5)
   if not cut or k=='1' and abs(x)>2.3:
    p('Column',x,-1.86,0,.53,.54,top-.4,'f4ecdc' if k=='1' else 'd3a780','Concrete')
    p('Base',x,-1.86,0,.8,.8,.63,'ab7152','Brick')
   if k=='1':
    p('Fin',x,-.51,6.7,.49,1.7,top-6.45,'fffaf1','Concrete')
   if k=='137':
    p('Shop canopy',x,-1.02,3.19,L/n-.35,1.82,.25,'bd845d','Fabric')
    if not cut or k=='1' and abs(x)>2.3:p('Shopfront',x,-.21,.18,L/n-.54,.15,2.96,'28414c','Glass')
 if k in ['91','2','40']:
  if k=='2':
   p('Crown',0,0,height-.45,L+.25,1.92,.54,'b69b76','Concrete')
   for j in range(int(L/1.5)):
    p('Sun screen',-L/2+.75+j*1.5,-.44,height-3.45,.13,.75,3,'f2dab4','Concrete')
  if k=='91':p('Cream course',0,0,height-3.5,L,.35,3.4,'e6dbc5','Concrete')
  if k=='40' and L>8:p('Pier',0,-.33,3.16,1.26,.82,height-2.6,'8b3841','Brick')
  if k!='40':
   for j in range(1,round(height/3.7)):
    p('Limestone',0,0,j*3.7,L,.51,.32,'dfbd98','Concrete')
 if k=='132' and L>5:
  n=max(1,int(L/4))
  for j in range(n):
   x=L*((j+.5)/n-.5)
   if j%3==0:
    p('Awning',x,-.55,6.71,2.95,1.1,.14,'488974','Metal')
    p('Valance',x,-1.05,6.47,2.95,.09,.3,'467e73','Metal')
   if j%4==1 and L>12:p('Terracotta',x,-.165,3.4,.34,.13,height-3.28,'bf6145','Concrete')
 if k=='135' and q.real<644 and 641<q.imag<746:
  bays=max(1,round(L/6.5))
  span=L/bays
  for j in range(bays):
   x=(j+.5)*span-L/2
   for z in (0,5,10):
    p('Concourse shadow',x,-.24,z+.2,span-.08,.21,4.75,'27292b','Metal',CanCollide=False)
    p('Concourse beam',x,-.52,z+4.81,span,.55,.245,'73787a','Metal',CanCollide=False)
    length=math.hypot(span,4.72)
    v=span/length;t=4.72/length*(-1 if j%2 else 1)
    put('Diagonal brace',q+u*complex(x,-.489),z+2.53,(length,.167,.159),'646968','Metal',rot=[u.real*v,-u.real*t,u.imag,t,v,0,-u.imag*v,u.imag*t,u.real],CanCollide=False)
   p('Steel post',x-span*.5,-.61,0,.39,.46,16,'aaaaa5','Metal',CanCollide=False)
  return
 if k=='135' and L>4:
  for j in range(math.ceil(L/5)):
   x=L*((j+.5)/math.ceil(L/5)-.5)
   p('Support',x,-.28,0,.58,.62,height,'bcb6a5','Concrete')
  p('Fascia',0,-.3,height-2.34,L,.19,1.82,'20282e','Metal')
  p('Gold trim',0,-.32,height-.55,L,.22,.3,gold)
def grounds(put,parts,areas,edges,fill,exclude):
 # Stadium field inside mapped inner opening
 for poly in s.get_parts(areas['a4228005'][1]):
  for ring in poly.interiors:
   field=Polygon(ring)
   if field.area<4000:continue
   fill(field,.06,.12,'3f803f','Grass')
   q=complex(*field.centroid.coords[0])
   p,sign,*_=kit(put,parts,q,1)
   for row in range(-10,11):p('Yard line',0,row*4.572,.068,48.77,.12,.02,'fff9db',CanCollide=False)
   for y in [-50.3,50.3]:p('End zone',0,y,.063,48.77,9.14,.026,dark)
   for side in [-1,1]:
    p('Side line',side*24.38,0,.09,.15,109.73,.02,cream,CanCollide=False)
    for j in range(9):p('Terrace',side*(26+j*1.16),0,0,1.18,98,.65+j*.67,'cabda5' if j%4 else dark,'Concrete')
 sign=kit(put,parts,626+696j,1j*-1)[1]
 sign('BOUNCE HOUSE',0,0,10,18)
def fixtures(put,parts,paths,local,exclude,areas):
 import random,tower_court,union_gardens
 random.seed(91)
 sites=[]
 for r in paths:
  line=local(s.from_wkt(r[2]))
  if line.length<26 or r[1].get('footway')=='crossing':continue
  for j in range(int(line.length/29)):
   pt=line.interpolate(j*29+14)
   if not areas['a2318457'][1].contains(pt):continue
   u=complex(*line.interpolate(j*29+15).coords[0])-complex(pt.x,pt.y)
   if abs(u)<.1:continue
   u/=abs(u)
   q=complex(pt.x,pt.y)+u*3.35j
   if exclude.intersects(Point(*pair(q))) or any(abs(q-v)<20 for v in sites):continue
   from residence import U,O
   local_pos=(q-O)/U
   if 42<local_pos.imag<52 and abs(local_pos.real)<55:
    if min(abs(local_pos.real-x) for x in [-34,0,37.7])<3:continue
    q=O+U*complex(local_pos.real,50.18-local_pos.real*.0204)
   sites.append(q)
   if reflecting.managed(q) or memory_mall.managed(q) or knights_plaza.managed(q) or tower_court.managed(q) or union_gardens.managed(q):
    if len(sites)%3 and len(sites)%2==0 and not exclude.intersects(Point(*pair(q+u*4.1))):random.random()
    continue
   p,*_=kit(put,parts,q,u)
   p('Lamp post',0,0,0,.145,.145,4.62,dark,'Metal')
   p('Footing',0,0,0,.39,.39,.61,dark,'Metal')
   p('Bracket',0,-.44,4.58,.14,1.04,.13,dark,'Metal')
   p('Luminaire',0,-.9,4.37,.55,.62,.21,'fff0cd','Neon')
   p('Shade',0,-.9,4.59,.72,.78,.14,dark,'Metal')
   from residence import U,O
   local_pos=(q-O)/U
   if 42<local_pos.imag<53 and abs(local_pos.real)<55:
    random.random() if len(sites)%3 and len(sites)%2==0 else None
    continue
   if len(sites)%3==0:
    for l in range(4):p('Bench',2.2,.13*l,.46,2.1,.112,.078,wood,'Wood')
    for x in (1.37,3.03):p('Foot',x,.2,0,.11,.47,.46,dark,'Metal')
    p('Backrest',2.2,.43,.58,2.12,.09,.34,wood,'Wood')
   elif len(sites)%2==0:
    q+=u*4.1
    if not exclude.intersects(Point(*pair(q))):palm(put,q,5.8+random.random()*2)
def shop(put,parts,q,u,name):
 p,sign,lamp,table,chair,_=kit(put,parts,q,u)
 for x in [-4,4]:
  p('Partition',x,5.3,0,.15,10.6,3.84,'efe1c8')
  p('Pillar',x,-1.47,0,.43,.51,6.92,'e7c798','Concrete')
  p('Plinth',x,-1.47,0,.68,.7,.56,'a77b58','Brick')
 p('Rear',0,10.55,0,8,.18,3.8)
 p('Ceiling',0,5.25,3.78,8,10.5,.19,'eee7d8')
 p('Counter',0,7.2,0,5,.96,1.21,wood,'Wood')
 p('Stone',0,7.2,1.21,5.2,1.06,.12,cream,'Marble')
 p('Register',1.8,7.21,1.33,.5,.37,.38,dark)
 sign(name,0,10.4,2.32,5.7)
 for side in [-1,1]:
  x=side*2.43
  p('Shop window',x,-.22,.29,2.21,.25,2.47,'426174','Glass')
  p('Divider',x,-.39,.23,.085,.12,2.6,'eee6ce')
  if 'Mail' in name:
   for row in range(5):
    for col in range(5):p('Mailbox',side*3.86,1.1+col*.69,.58+row*.38,.28,.62,.33,'838e92','Metal')
  else:table(x,3.5,1.38)
  lamp(x,5)
 p('Awning',0,-1.15,3.57,7.9,2.31,.19,'548779','Metal')
def roof(put,parts,g,h,i):
 # Use polygon containment to keep all equipment away from skylights and roof edges.
 import random
 rng=random.Random(i)
 a,b,*_=g.minimum_rotated_rectangle.exterior.coords
 u=complex(*b)-complex(*a);u/=abs(u)
 x,y,X,Y=g.bounds
 for j in range(min(7,math.ceil(g.area/1800))):
  for trial in range(12):
   q=complex(rng.uniform(x,X),rng.uniform(y,Y))
   if g.contains(Point(*pair(q)).buffer(4.8)):break
  else:continue
  p,*_=kit(put,parts,q,u,h)
  p('Plinth',0,0,0,4.3,2.8,.28,'787e7d','Concrete')
  p('Air handler',0,0,.28,3.8,2.4,1.23,'c4c8c5','Metal')
  for side in (-1,1):
   p('Vent',side*.9,0,1.51,1.5,1.6,.08,'494f51','Metal')
   p('Duct',side*2.42,0,.31,1.22,.88,.68,'969d9e','Metal')
  p('Conduit',0,1.71,.08,5.7,.15,.18,'727573','Metal')
def elevations(put,parts,k,a,b,g,height,cut):
 # Photo studies in references/photos.json. The outer skin sits on surveyed edges.
 import cmath
 from residence import joinery
 m=(a+b)*.5
 L=abs(b-a)
 u=(b-a)/L
 if not g.contains(Point(*pair(m+.45j*u))):u=-u
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,m,u,0)
 def glazing(z,h,n,tint='283941'):
  pitch=L/n
  F('Spandrel',0,-.32,z,L,.19,h,tint,'Glass')
  for j in range(n):
   F('Aluminum',pitch*(j+.5)-L/2,-.442,z,.083,.084,h,'afa899','Metal')
  for y in [z,z+h*.51,z+h-.082]:F('Rail',0,-.45,y,L,.087,.089,'dccdb4','Metal')
 if k=='95' and L>30 and height>7:
  F('Brick course',0,-.22,3.2,L,.23,4.2,'865b48','Brick')
  F('Eave',0,-.54,7.1,L,1.74,.32,'54423c','Metal')
  for j in range(8):
   x=(j-3.5)*L/8
   F('Reveal',x,-.38,.65,3.12,.18,4.73,'3e3126','Brick')
   F('Glass',x,-.51,.77,2.76,.13,4.45,'293a3c','Glass')
   for i in [-1,0,1]:F('Bronze',x+.72*i,-.6,.77,.058,.06,4.45,'917965','Metal')
   for i in range(4):F('Rail',x,-.6,1.46+.96*i,2.78,.08,.059,'877662','Metal')
  return True
 if k=='2' and L>14:
  glazing(height-3.54,2.68,round(L/.93))
  F('Canopy',0,-.9,height-.82,L,2.97,.31,'dec49e','Concrete')
  for j in range(int(L/1.5)):
   F('Brise soleil',-L/2+.75+j*1.5,-.88,height-3.55,.155,1.57,2.83,'e2ceb0','Concrete')
  for i in range(int(L/6)):
    F('Brick pier',-L/2+3+i*6,-.65,3.41,1.35,.83,11.4,'985441','Brick')
  for j in [1,2,3]:glazing(3.7*j+1,1.85,round(L/1.9))
  return True
 if k=='88' and m.imag>-662 and L>14:
  glazing(3.77,5.7,round(L/1.86))
  F('Roof blade',0,-1.24,height-.38,L,4,.43,'dedbd2','Metal')
  for j in range(5):
   F('Buff pier',L*(j-2)/5,-.72,3.48,.87,1.18,7.2,'c7a271','Concrete')
  return True
 return False

def entry_arch(put,parts,k,q,u):
 from residence import joinery
 p,F,_,_,_,_,_,sign,_=joinery(put,parts,q,u,0)
 if k=='88':
  for side in [-1,1]:
   for j in range(3):
    x=side*(1.83+j*1.15)
    F('Vestibule glass',x,-.281,.18,1.1,.085,2.72,'32404a','Glass')
    F('Storefront',x+side*.55,-.37,.15,.082,.112,2.88,'cec6b4','Metal')
    F('Cross rail',x,-.38,.98,1.11,.1,.086,'c5c5bc','Metal')
