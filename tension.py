"""Tensioned fabric on the five mapped open shelters at Knights Plaza."""
from itertools import combinations
from math import cos,sin
import numpy as np
import shapely as S
from commons_geometry import Site,xy
def triangle(put,p,q,r,name='Shade sail',color='f0eadc',mat='SmoothPlastic',thickness=.046):
 a,b,c=max(((p,q,r),(q,r,p),(r,p,q)),key=lambda t:np.linalg.norm(t[1]-t[0]))
 x=(b-a)/np.linalg.norm(b-a)
 foot=a+np.dot(c-a,x)*x
 h=np.linalg.norm(c-foot)
 if h<.015:return
 up=(c-foot)/h
 for end in (a,b):
  v=foot-end
  d=np.linalg.norm(v)
  if d<.015:continue
  back=v/d
  right=np.cross(up,back)
  center=(end+c)*.5
  R=np.stack((right,up,back),axis=1).reshape(9).tolist()
  put(name,complex(center[0],-center[2]),center[1],(thickness,h,d),color,mat,cls='WedgePart',rot=R,CanCollide=False)
def canopy(part,parts,g,index):
 coords=[complex(*v) for v in g.simplify(.111).exterior.coords[:-1]]
 corners=max(combinations(coords,3),key=lambda t:abs(((t[0]-t[1])*(t[0]-t[2]).conjugate()).imag))
 center=sum(corners)/3
 s=Site(part,parts,center)
 theta=(.704+index*2.417)
 def surface(z):
  d=z-center
  return 3.613+.0178*abs(d)**2+.107*(d.real*cos(theta)+d.imag*sin(theta))
 def point(z):return np.asarray([z.real,surface(z),-z.imag])
 # Re-tessellate the surveyed perimeter with a low central tension point.
 # Keep the shade itself noncollidable overhead, with three solid tubular masts.
 border=g.simplify(.074).segmentize(1.016)
 for p,q in zip(border.exterior.coords,list(border.exterior.coords)[1:]):
  p,q=complex(*p),complex(*q)
  a=point(p);b=point(q)
  mid1,mid2=point((p+center)*.5),point((q+center)*.5)
  triangle(part,point(center),mid1,mid2)
  triangle(part,mid1,mid2,a)
  triangle(part,a,b,mid2)
 for z in corners:
  h=surface(z)
  s.cylinder('Shade mast',*xy(z-center),0,.192,h+.259,'c5c4bb','Metal',solid=True)
  s.cylinder('Mast cap',*xy(z-center),h+.249,.27,.112,'e3dccf','Metal')
