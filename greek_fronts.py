"""Greek Park Drive, east elevations from Street View. Other elevations inferred."""
from details import kit
import math
K='a1216307586'
F='a1216307588'
X='a1216307590'
colors={K:'d8d6c8',F:'d39f68',X:'eee9db'}
def draw(put,parts,i,a,b,H):
 c=(a+b)/2
 u=(b-a)/abs(b-a)
 if u.imag<0:u=-u
 if u.imag<.88 or abs(c-{K:-650+242j,F:-638+163j,X:-650+196j}[i])>2:return False
 width=abs(a-b)
 if width<9:return False
 def emit(*args,**kw):
  kw['CanCollide']=False
  put(*args,**kw)
 p,sign,*_=kit(emit,parts,c,u)
 white='f6f4ea'
 trim='adc6df' if i==K else white
 p('Porch slab',0,-1.38,.035,width+.1,2.62,.14,'bbb6ad','Concrete')
 p('Porch ceiling',0,-1.38,3.19,width+.42,2.82,.21,white)
 p('Porch face',0,-2.77,3.31,width+.51,.19,.52,trim)
 for z in (3.24,3.82):p('Porch molding',0,-2.8,z,width+.64,.28,.086,white)
 for x in (-width*.46,-width*.154,width*.154,width*.46):
  for d in ((-.23,.23) if i==K else (0,)):
   p('Porch column',x+d,-2.41,.19,.29,.29,3.02,white,'Concrete')
   for z in (.16,3.04):p('Column collar',x+d,-2.41,z,.42,.42,.16,white)
 p('Entry surround',0,-.21,.18,2.36,.21,2.84,white)
 for side in (-1,1):
  x=.486*side
  p('Entry leaf',x,-.356,.18,.944,.106,2.37,'9c302c' if i==X else '283b43','Wood')
  if i!=X:p('Door glass',x,-.425,.53,.74,.039,1.84,'35454a','Glass')
  p('Brass pull',side*.15,-.47,1.03,.041,.048,.36,'ac9261','Metal')
 p('Fanlight',0,-.34,2.62,1.91,.067,.28,'394954','Glass')
 if i==F:
  p('Office plinth',0,-.18,.17,width,.086,.88,'ad9980','Concrete')
  p('Limestone ledge',0,-.24,1.05,width,.16,.11,white)
  for j in range(22):
   p('Gable',0,-1.38,3.9+.097*j,(width+.25)*(1-j/22),2.94,.101,colors[i])
  for side in (-1,1):
   slope=math.atan2(2.15,width/2)
   v=math.cos(slope);w=-side*math.sin(slope)
   p('Bargeboard',side*width*.25,-2.9,4.95,math.hypot(width/2,2.15)+.35,.26,.2,white,rot=[u.real*v,-u.real*w,u.imag,w,v,0,-u.imag*v,u.imag*w,u.real])
  sign('Fraternity and Sorority Life',0,-2.91,4.21,6.33)
 else:
  for floor in range(2):
   for j in range(6):
    if not floor and j in (2,3):continue
    x=width*(j-2.5)/6;z=1.04+floor*3.74
    p('Sash surround',x,-.207,z,1.23,.15,1.76,white)
    p('Divided light',x,-.302,z+.1,1.04,.05,1.53,'34444a','Glass')
    for d in (-.17,.17):p('Glazing bar',x+d,-.34,z+.1,.035,.03,1.54,white)
    for d in range(3):p('Meeting rail',x,-.34,z+.45+d*.39,1.05,.034,.044,white)
  p('Eaves',0,-.19,H-.26,width+.45,.65,.28,white)
  if i==K:
   p('Porch parapet',0,-2.77,3.86,4.5,.23,.42,trim)
   sign('ΚΚΓ',0,-2.93,3.53,2.25)
   p('Cupola',0,8,H+1.43,2,2,1.47,white)
   for j in range(7):p('Cupola louver',0,6.97,H+1.91+j*.12,1.32,.12,.073,'676966')
   for j in range(10):p('Cupola cap',0,8,H+2.9+j*.12,2.64-j*.25,2.64-j*.25,.123,'61564c','Metal')
   p('Finial',0,8,H+4.08,.072,.072,.58,'635444','Metal')
 return True
