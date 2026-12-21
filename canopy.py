"""Fit decorative tree crowns to clearance at nearby building walls. Coordinates are metres."""
import shapely as s
from shapely.ops import nearest_points
from math import hypot
names={'Crown','Oak foliage','Oak','Woodland','Canopy','Low planting'}
def fit(parts,buildings,boundary):
 solids=[shape for tags,shape in buildings.values() if boundary.covers(shape.centroid) and tags.get('building')!='roof']
 index=s.STRtree(solids)
 changed=0
 def room(x,y):
  pt=s.Point(x,y)
  hit=solids[index.nearest(pt)]
  return pt.distance(hit),hit
 for obj in parts:
  prop=obj['Properties']
  if obj['Name'] not in names or prop.get('Shape')!='Ball' or prop.get('CanCollide',True):continue
  cf=prop['CFrame']
  x,y=cf[0]/3.57,-cf[2]/3.57
  size=prop['Size']
  r=max(size[0],size[2])/7.14
  dist,hit=room(x,y)
  if dist>=r+.2:continue
  changed+=1
  if dist>0:
   q=nearest_points(hit,s.Point(x,y))[0]
   dx,dy=(x-q.x)/dist,(y-q.y)/dist
  else:
   q=nearest_points(hit.boundary,s.Point(x,y))[0]
   d=max(hypot(q.x-x,q.y-y),.00001)
   dx,dy=(q.x-x)/d,(q.y-y)/d
   x,y=q.x,q.y
  # Bias the canopy away from the wall while retaining contact with its trunk.
  shift=min(.46*r,max(0,r+.24-dist))
  x+=dx*shift;y+=dy*shift
  available=room(x,y)[0]-.16
  if available<.13:
   obj['_omit']=True
   continue
  scale=min(1,available/r)
  cf[0]=round(x*3.57,6);cf[2]=round(-y*3.57,6)
  size[0]=round(size[0]*scale,4);size[2]=round(size[2]*scale,4)
  size[1]=round(size[1]*(.72+.28*scale),4)
  assert room(cf[0]/3.57,-cf[2]/3.57)[0]>=max(size[0],size[2])/7.14+.15
 parts[:]=[o for o in parts if not o.get('_omit')]
 # A Ball part renders round even when the exported bounds are elliptical.
 for obj in parts:
  if obj['Name'] in names and obj['Properties'].get('Shape')=='Ball' and not obj['Properties'].get('CanCollide',True):
   obj['Children']=[dict(ClassName='SpecialMesh',Name='Leaf mass',Properties=dict(MeshType='Sphere'))]
 return changed

