"""Tower III's low shops, rooftop setback and East Plaza elevation. Local dimensions in metres."""
from residence import U,O,location,joinery
from details import kit,pair
import shapely as s
import math
def upper(g):
 from tower_shell import upper as residential
 return residential(g)
def low(a,b):
 z=((a+b)*.5-O)/U
 return z.imag>26.75 or z.real< -43.7 or (z.imag>13 and abs(z.real)>40) or (z.real< -41 and z.imag>8)
def silhouette(put,parts,fill,g,edges):
 h=upper(g)
 fill(g.difference(h),5.66,.18,'ddd8ca','Concrete',.08)
 for a,b in edges(h.simplify(.18)):
  c=(a+b)/2; z=(c-O)/U
  if z.imag<8.977:continue
  if not (low(a,b) or abs(z.real+42.6)<.05 or z.imag>26.45):continue
  L=abs(b-a)
  if L<.12:continue
  u=(b-a)/L
  if not h.contains(s.Point(*pair(c+u*.13j))):u=-u
  p,F,*_=joinery(put,parts,c,u,0)
  p('Residence setback',0,0,5.62,L+.055,.26,20.29,'ece0c5','Concrete')
  F('Roof edge',0,0,25.68,L+.18,.59,.45,'f6eddd','Concrete')
  n=max(1,round(L/3.64))
  if L<2.8:continue
  for j in range(n):
   x=L*((j+.5)/n-.5)
   if j%6 in (2,3):
    F('Warm grey bay',x,-.159,5.68,L/n,.079,19.95,'82796a','Concrete')
    F('Vertical trim',x-L/n*.47,-.23,5.68,.24,.19,19.93,'f7eddd')
   for f in range(2,7):
    y=f*3.7
    F('Window surround',x,-.204,y+1,1.97,.097,1.84,'fbf2e1')
    F('Window glass',x,-.27,y+1.1,1.74,.08,1.59,'2f4148','Glass')
    F('Meeting stile',x,-.32,y+1.1,.064,.041,1.61,'ded9ca','Metal')
    if f in (3,6) and j%6 in (2,3):awning(put,c+u*complex(x,-.71),u,y+2.78,2.23,1.1,.32)
  for f in (2,5):F('String course',0,-.33,f*3.7,L,.28,.21,'fbf4e5')
 return h
def awning(put,c,u,h,w,d,rise):
 # Tilt the outer lip down toward the viewer.
 r=math.hypot(d,rise);v=d/r;t=rise/r
 put('Standing seam canopy',c,h,(w,.105,r),'378676','Metal',u,rot=[u.real,u.imag*t,u.imag*v,0,v,-t,-u.imag,u.real*t,u.real*v],CanCollide=False)
 put('Canopy lip',c-1j*u*d/2,h-rise/2-.074,(w,.16,.097),'23695e','Metal',u,CanCollide=False)
def shop(put,parts,a,b,cut,retail):
 L=abs(b-a);c=(a+b)*.5;u=(b-a)/L
 if (u/U).real>0:u=-u
 z=(c-O)/U
 p,F,*_=joinery(put,parts,c,u,0)
 sign=kit(put,parts,c,u)[1]
 front=z.imag>44 and abs((u/U).real)>.93
 main=front and (cut or abs(z.real-21)<4 or abs(z.real-7)<3)
 top=7.78 if main else 5.88
 tint='b56e50' if z.real>0 and main else 'd6ae82' if main else 'e3cc9f'
 F('Shop parapet',0,0,3.03,L+.08,.41,top-3.03,tint,'Concrete')
 F('Coping',0,0,top,L+.22,.76,.23,'f7edd9','Concrete')
 if not front or L<2:return
 F('Soffit',0,-1.03,3.32,L+.04,2.23,.23,'c9ad7e')
 F('Fascia',0,-2.09,3.17,L+.08,.24,.43,'cfac7b')
 if not main:
  awning(put,c-1.49j*u,u,3.95,L+.12,2.65,.67)
  F('Relief',0,-.24,4.46,L-.48,.16,1.04,'faf0da')
  F('Recess',0,-.352,4.57,L-.69,.085,.82,'d7bc90')
  if L>7 and retail:sign('BOOKS' if z.real< -35 else 'GIFTS',0,-.46,4.68,3.19)
 else:
  # Raised entrance bays with pronounced glass clerestories.
  F('Clerestory',0,-.25,4.48,L-.7,.14,2.41,'2f4445','Glass')
  n=max(2,round(L/1.27))
  for j in range(n+1):F('Teal mullion',(j/n-.5)*(L-.72),-.368,4.45,.066,.093,2.49,'36766b','Metal')
  F('Clerestory sill',0,-.36,4.38,L-.55,.16,.116,'3f796c','Metal')
  for x in [-L/2+.21,L/2-.21]:
   F('Pier return',x,-1.15,3.46,.51,2.38,top-3.47,tint)
  F('Store upper wall',0,-2.11,3.42,L,.19,top-3.47,tint)
  F('Store upper glazing',0,-2.24,4.53,L-.78,.09,2.39,'24383a','Glass')
  for j in range(n+1):F('Vert', (j/n-.5)*(L-.78),-2.32,4.51,.07,.08,2.43,'3b8677','Metal')
  F('Crown',0,-1.19,top,L+.26,2.92,.26,'f0e5d5')
  if z.real>0:awning(put,c-3.03j*u,u,3.98,L-.24,1.79,1.05)
  if cut or 16<z.real<25:
   if z.real<0:
    sign('BARNES & NOBLE',0,-2.46,3.74,L-.67)
    F('Gold fascia',0,-2.37,3.33,L,.36,.4,'c79640')
   else:sign('BURGER U' if cut else 'PICKUP',0,-2.47,4.54,min(L-.8,4.85))
 for j in range(1 if L<5 else 2):
  x=-L/2+.32 if not j else L/2-.32
  F('Colonnade',x,-2.02,.12,.59,.62,3.15,tint,'Concrete')
  for k in range(3):F('Masonry block',x,-2.02,.133+k*.27,.66,.68,.252,'947867','Brick')
  F('Column cap',x,-2.02,3.01,.73,.74,.179,'e5cea5')
