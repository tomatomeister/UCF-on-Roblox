"""Metric geometry used by the university's public spaces.
Positive x follows the chosen site axis. Positive y goes counterclockwise from it.
Box elevations are at the bottom. Points on beams and ellipsoids are centers.
"""
from math import cos,sin,pi,hypot
from cmath import exp
import shapely as S

def xy(z):return z.real,z.imag

def polar(a):return exp(1j*a)
def site_polygon(o,u,pts):return S.Polygon([xy(o+u*complex(x,y)) for x,y in pts])
def rgb(s):return [i/255 for i in bytes.fromhex(s)]
upright=[0,-1,0,1,0,0,0,0,1]

class Site:
 def __init__(self,put,parts,o,u=1,h=0):
  self.put,self.parts=put,parts
  self.o,self.u,self.h=o,u/abs(u),h
 def loc(self,x,y):return self.o+self.u*complex(x,y)
 def child(self,x,y,axis=1,z=0):
  return Site(self.put,self.parts,self.loc(x,y),self.u*axis,self.h+z)
 def add(self,name,x,y,z,size,c,m='Concrete',axis=1,solid=False,**kw):
  assert min(size)>=.015,(name,size)
  assert isinstance(m,str) and m,(name,m)
  assert abs(abs(axis)-1)<.00002,(name,axis)
  self.put(name,self.loc(x,y),self.h+z,size,c,m,self.u*axis,CanCollide=solid,**kw)
  return self.parts[-1]
 def box(self,name,x,y,z,w,d,h,c,m='Concrete',**kw):
  return self.add(name,x,y,z+h/2,(w,h,d),c,m,**kw)
 def cylinder(self,name,x,y,z,d,h,c,m='Metal',**kw):
  return self.add(name,x,y,z+h/2,(h,d,d),c,m,rot=upright,Shape='Cylinder',**kw)
 def ball(self,name,x,y,z,w,d,h,c,m='Grass',**kw):
  a=self.add(name,x,y,z,(w,h,d),c,m,**kw)
  a['Children']=[dict(ClassName='SpecialMesh',Name='Form',Properties=dict(MeshType='Sphere'))]
  return a
 def rod(self,name,a,b,d,c,m='Metal',round=True,width=None,overlap=.008,**kw):
  """Slope a straight member between arbitrary metric points without shearing."""
  x,y,l=a;X,Y,L=b
  v=complex(X-x,Y-y);span=abs(v);length=hypot(span,L-l)
  axis=self.u*(v/span if span else 1)
  co=span/length;si=(L-l)/length
  r=[axis.real*co,-axis.real*si,axis.imag,si,co,0,-axis.imag*co,axis.imag*si,axis.real]
  if round:kw['Shape']='Cylinder'
  return self.add(name,(x+X)/2,(y+Y)/2,(l+L)/2,(length+overlap,d,width or d),c,m,rot=r,**kw)
 def ring(self,name,x,y,z,r,w,h,c,m='Concrete',n=32,start=0,end=2*pi,**kw):
  delta=(end-start)/n
  for j in range(n):
   v=polar(start+(j+.5)*delta)
   self.box(name,x+v.real*r*cos(delta/2),y+v.imag*r*cos(delta/2),z,2*(r+w/2)*sin(delta/2)+.004,w,h,c,m,axis=v*1j,**kw)
 def label(self,name,text,x,y,z,w,h,c='faf3d9',font='GothamBold',face='Front',**kw):
  """Lettering on a clear substrate. Face Front is along local +y."""
  obj=self.box(name,x,y,z,w,.024,h,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False,**kw)
  props=dict(Face=face,CanvasSize=[max(36,int(w*120)),max(28,int(h*120))],LightInfluence=.7,MaxDistance=420)
  words=dict(Text=text,TextScaled=True,TextColor3=rgb(c),BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font=font)
  obj['Children']=[dict(ClassName='SurfaceGui',Name=name,Properties=props,Children=[dict(ClassName='TextLabel',Name='Letters',Properties=words)])]
  return obj
 def arch(self,name,x,y,z,w,d,rise,top,c,m='Concrete',n=10):
  """Shallow parabolic soffit under a flat parapet. z is the spring line."""
  assert n%2==0 and top>z+rise
  for j in range(n):
   a,b=2*j/n-1,2*(j+1)/n-1
   ha,hb=[z+rise*(1-v*v) for v in (a,b)]
   hi,lo=max(ha,hb),min(ha,hb)
   xc=x+w*(a+b)*.25
   self.box(name,xc,y,hi,w/n+.002,d,top-hi,c,m)
   if hi-lo<.015:continue
   back=self.u*(1 if hb<ha else -1)
   # Inverted wedge, high end of the wedge points down to the lower spring.
   rot=[back.imag,0,back.real,0,-1,0,back.real,0,-back.imag]
   self.add(name,xc,y,(ha+hb)/2,(d,hi-lo,w/n),c,m,rot=rot,cls='WedgePart')
