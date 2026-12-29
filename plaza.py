"""East Plaza storefronts. Estimated tenant boundaries, in the mapped ground-floor footprint."""
from residence import O,U,joinery
from details import kit
from shapely.geometry import Point
import math
open_sites=['a2935642308','a2935642310','a2935642312','a2935642314','a2935642316','a2852261288']
def shade(part,parts,fill,sites):
 for j,i in enumerate(open_sites):
  tags,g=sites[i]
  assert tags.get('amenity')=='shelter' or tags.get('leisure')=='bandstand'
  if j==5:continue
  from tension import canopy
  canopy(part,parts,g,j)
def tenants(g):
 out={}
 for x,name in [(-33.8,'Barnes & Noble'),(37.7,'Burger U')]:
  z=O+U*complex(x,46)
  q=Point(z.real,z.imag)
  out[g.boundary.interpolate(g.boundary.project(q))]=name
 return out
def storefront(part,parts,a,b,cut):
 v=(b-a)/abs(b-a);L=abs(b-a);c=(a+b)/2
 if (v/U).real>0:v=-v
 p,F,*_=joinery(part,parts,c,v,0)
 p('Shop lintel',0,0,3.02,L+.04,.36,.64,'dbb489')
 F('Arcade shade',0,-.91,3.39,L+.02,1.97,.12,'33726a','Metal')
 F('Arcade edge',0,-1.87,3.17,L,.1,.26,'27514e','Metal')
 if not cut:
  p('Store glazing',0,0,.19,L,.13,2.88,'497078','Glass',Transparency=.48)
  for j in range(max(1,round(L/1.45))):
   x=-L/2+j*L/max(1,round(L/1.45))
   F('Mullion',x,0,.15,.09,.24,2.94,'2e393c','Metal')
  p('Base',0,0,0,L,.28,.39,'86654c','Brick')
  F('Rail',0,0,2.48,L,.21,.08,'394146','Metal')
 else:
  for side in (-1,1):
   w=(L-2.48)/2
   p('Store glazing',side*(w+2.48)/2,0,.16,w,.16,2.87,'53747b','Glass',Transparency=.52)
   for j in range(1,math.ceil(w/1.45)):
    F('Mullion',side*(1.24+j*w/math.ceil(w/1.45)),0,.14,.087,.23,2.93,'334044','Metal')
 for x in [-L/2,L/2]:
  p('Shop pier',x,0,.08,.23,.39,3.18,'d8bda0')
def furnish(put,parts):
 # Store axes look toward the street. Depth increases away from the glass.
 for center,width,depth,book in [(-33.8,39,15,True),(37.7,8.1,11,False)]:
  q=O+U*complex(center,45.95)
  p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,q,-U,0)
  _,_,_,table,chair,_=kit(put,parts,q,-U)
  tone='305349' if book else '803e30'
  for side in [-1,1]:
   p('Demising wall',side*width/2,depth/2-.31,.14,.15,depth+.88,3.34,'ede2cf')
  p('Shop back',0,depth,.14,width,.17,3.34,tone)
  F('Threshold mat',0,1.07,.157,2.7,1.61,.021,'524d48','Fabric')
  for j in range(2,depth,4):
   for x in (range(-16,17,4) if book else [0]):
    F('Ceiling track',x,j,3.34,2.42,.16,.096,'474442','Metal')
    for a in (-.8,0,.8):F('Spot lens',x+a,j,3.28,.13,.13,.07,'fff4df','Neon')
  for y in (3,depth-3):light(0,y,3.22)
  if book:
   for x in [-17.6,-12.5,12.5,17.6]:
    p('Apparel foot',x,7.3,.16,2.29,.73,.075,'494344','Metal')
    for side in [-1,1]:p('Rack',x+side*1.08,7.3,.23,.063,.063,1.47,'676463','Metal')
    p('Chrome rod',x,7.3,1.67,2.24,.07,.067,'b4b6b1','Metal')
    for j in range(10):
     a=x-.91+j*.2
     F('Hook',a,7.3,1.52,.026,.029,.18,'c0b8ab','Metal')
     color=['242929','e6b247','e4d8be','4f595b'][(j//3+int(x))%4]
     F('Shirt',a,7.3,.83,.122,.53,.72,color)
     F('Sleeves',a,7.3,1.27,.13,.86,.24,color)
   for x,title in [(-14,'FICTION'),(-7,'SCIENCE'),(0,'COURSE MATERIALS'),(7,'HISTORY'),(14,'ART & DESIGN')]:
    sign(title,x,depth-.14,2.45,5.2)
    for d in [-1.5,1.5]:
     xx=x+d
     p('Bookcase',xx,depth-.37,.15,2.94,.51,2.04,'805432','Wood')
     for r in range(5):
      h=.24+r*.38
      F('Shelf',xx,depth-.68,h,2.94,.33,.045,'c39366','Wood')
      for n in range(13):
       F('Book group',xx-1.34+n*.222,depth-.71,h+.045,.209,.26,.22+.026*((n+3*r)%4),['c98150','2c5356','e4d9b7','6f3e36','43516b','bf9b45'][(n+r+int(xx))%6])
   for x in [-15,-10,-5,5,10,15]:
    for y in [4.6,10]:
     p('Display table',x,y,.15,1.65,2.33,.71,'986441','Wood')
     p('Display top',x,y,.86,1.79,2.45,.088,'e6bc89','Wood')
     for j in range(4):
      for a in [-1,1]:
       F('Paper',x+a*.4,y+j*.53-.79,.95,.51,.37,.19,'f5e6c7')
       F('Book cover',x+a*.4,y+j*.53-.79,1.14,.526,.384,.029,['496a78','844638','bfa456','315450'][(j+int(x)+a)%4])
  else:
   for side in [-1,1]:
    _,trim,_,_,pic,*_=joinery(put,parts,q-U*complex(3.93*side,0),-U*side*1j,0)
    for y in [2.88,6.09]:
     pic(y*side,0,1.18,2.34,1.18,['814233','c4874b','d6b894','3f4440'])
    for j in range(18):F('Wainscot',side*3.93,j*.53+.57,.15,.06,.504,.89,'704639','Wood')
   for y in [3,6]:
    for x in [-2.42,2.42]:
     table(x,y,1.33)
     F('Napkins',x,y,.82,.23,.15,.18,'f3ece0')
   for x in [-2.5,0,2.5]:
    p('Menu board',x,10.83,1.69,2.37,.1,1.32,'202c30')
    for j in range(5):
     F('Menu line',x-.19,10.76,1.87+j*.2,1.43,.024,.042,'f1d9a6')
     F('Price',x+.82,10.76,1.87+j*.2,.26,.024,.042,'efbb59')
  y=depth-2.25
  p('Checkout',0,y,.15,5.6,1.13,1.01,'975b39','Wood')
  p('Countertop',0,y,1.16,5.76,1.24,.092,'d8c9b5','Marble')
  for x in [-1.6,1.6]:
   p('Register',x,y,1.25,.36,.32,.17,'34383d')
   p('Display',x,y,1.42,.49,.09,.32,'233139')
   F('LCD',x,y-.053,1.46,.42,.021,.23,'769c9f')
  sign('CHECKOUT' if book else 'ORDER HERE',0,y-.59,.39,3.38)
 # Parcel lockers against the actual west wall.
 p,F,*_=joinery(put,parts,O+U*complex(18,45.48),-U,0)
 p('Parcel cabinet',0,-.41,.06,4.62,.53,2.11,'454d50','Metal')
 for j in range(8):
  for k in range(5):F('Parcel door',j*.56-1.96,-.69,.11+k*.404,.54,.044,.382,'d6a542' if j!=3 else '3d505c','Metal')
 F('Touchscreen',-.28,-.73,1.01,.36,.05,.42,'99cbd4')
 kit(put,parts,O+U*complex(18,45.48),-U)[1]('PARCEL PICKUP',0,-.71,2.24,4.1)

def rear_walk(put,parts):
 # w1416775264 runs from the central rear portal to the East Plaza
 # sidewalk. Follow the original survey line all the way to the apron.
 from commons_geometry import Site
 from tower_court import shrub
 from plaza_landscape import tuft
 from random import Random
 start=.193+26.70j
 end=.633+46.92j
 direction=(end-start)/abs(end-start)
 s=Site(put,parts,O+U*start,U*direction)
 length=abs(end-start)
 rng=Random(321)
 s.box('Rear approach',length/2,0,.026,length,3.07,.111,'d3c6ae','Concrete',solid=True)
 for k in range(1,10):
  s.box('Rear walk joint',k*length/10,0,.134,.024,3.06,.015,'a1947e')
 for side in (-1,1):
  s.box('Walk edging',length/2,1.536*side,.115,length,.203,.049,'b78161','Brick')
  for j in range(22):
   s.box('Brick header',.23+j*.938,1.534*side,.157,.025,.19,.016,'cbb39c')
  s.box('Hedge bed',length/2,side*2.17,.029,length-3.7,1.017,.072,'6d5540','Ground')
  for k in range(17):
   x=2.79+k*.864
   if k in (0,5,10,16):
    tuft(s,x,side*2.156,.099,rng,rng.uniform(.69,.94))
   else:
    shrub(s,x,side*(2.216+rng.uniform(-.12,.14)),rng,rng.uniform(.61,.87))
 # The raised door sill and sidewalk meet the walk without a step.
 s.box('Rear threshold',.373,0,.116,.738,2.722,.038,'baaf9d','Concrete',solid=True)
 s.box('Plaza landing',length+.425,0,.033,1.038,3.06,.104,'d3c6ae','Concrete',solid=True)

def sidewalk(put,parts):
 rear_walk(put,parts)
 # Poured apron between a mapped footway and the curb. The edge follows East Plaza Drive.
 p,F,*_=joinery(put,[],O,U,0)
 for j in range(25):
  x=-54+4*j
  y=48.84-.0204*x
  p('Shop apron',x,y,.005,4.02,3.36,.119,'d6caba','Concrete')
  F('Expansion joint',x-1.98,y,.122,.032,3.36,.018,'9a907e')
  F('Edge course',x,y+1.49,.122,4,.28,.024,'b17858','Brick')
  F('Curb',x,y+1.7,.025,4,.16,.127,'c6b9a7','Concrete')
