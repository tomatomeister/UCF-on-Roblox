"""Continuous, site-registered UVs for lawns, compass inlays and paving.
Native collision geometry stays in place when runtime materials are disabled.
Coordinates in these tables are metres along the site's own reference axes.
"""
from pathlib import Path
import json,math
import numpy as np
import shapely as S

class Overlay:
 def __init__(self,site):
  self.site=site
  self.all={}
 def add(self,name,region,z,kind,pitch,color,theta=0):
  assert name not in self.all and pitch>0
  region=S.make_valid(region)
  assert region.area>.001
  x,y,X,Y=region.bounds
  if kind=='Turf':
   # Small cells allow gradual changes in turf tone. The northern field shows
   # a light longitudinal mower stripe. Keep the whole lawn level.
   u,v=np.meshgrid(np.arange(x,X,1.62),np.arange(y,Y,4.41))
   subdivisions=S.box(u.ravel(),v.ravel(),u.ravel()+1.62,v.ravel()+4.41)
   inputs=S.intersection(region,subdivisions)
  else:inputs=[region]
  tris=S.get_parts(S.constrained_delaunay_triangles(inputs))
  result=[]
  ox,oy=.5*(x+X),.5*(y+Y)
  verts=[];index={}
  def vert(a,b):
   key=(round(a-ox,4),round(b-oy,4))
   if not key in index:
    index[key]=len(index)+1
    verts.extend(key)
   return index[key]
  polys=S.get_coordinates(tris).reshape((-1,4,2))
  for (a,b),(c,d),(e,f),_ in polys:
   area=(c-a)*(f-b)-(e-a)*(d-b)
   if abs(area)<.000007:continue
   p,q,r=vert(a,b),vert(c,d),vert(e,f)
   if p==q or p==r or q==r:continue
   if area<0:q,r=r,q
   result.extend((p,q,r))
  assert 0<len(result)<19998*3 and len(verts)<110000
  assert abs(S.area(tris).sum()-region.area)<.006
  anchor='Finish • '+name
  self.site.box(anchor,ox,oy,z-.034,.11,.11,.068,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False)
  self.all[anchor]=[kind,pitch,color,theta,round(ox,5),round(oy,5),verts,result]
 def save(self,filename):
  out=['-- Metric surface coordinates. Regenerate from build.py.','return {']
  for key,(kind,pitch,color,theta,ox,oy,verts,tris) in self.all.items():
   v=json.dumps(verts,separators=(',',':')).replace('[','{').replace(']','}')
   f='{'+','.join(map(str,tris))+'}'
   out.append(f' ["{key}"]={{material="{kind}",tile={pitch},tint="{color}",angle={theta},x={ox},y={oy},points={v},triangles={f}}},')
  out.append('}')
  Path(filename).write_text('\n'.join(out)+'\n')
  print('Surface finishes',len(self.all),sum(len(row[-1])//3 for row in self.all.values()),'triangles')

def disc(p,r,n=48):
 return S.Point(p.real,p.imag).buffer(r,quad_segs=n)
