"""Local metric USGS terrain. Preserve level slabs, parking, fields and ponds."""
import math
import numpy as np
import shapely as s
step=10
x0,y0=-1000,-1760
nx,ny=251,303
def fit(areas,C,dem,proj,toDEM):
 global grid
 x,y=np.meshgrid(x0+step*np.arange(nx),y0+step*np.arange(ny))
 lon,lat=proj.transform(x.ravel(),y.ravel(),direction='INVERSE')
 x1,y1=toDEM.transform(lon,lat)
 raw=np.array([v[0] for v in dem.sample(zip(x1,y1))],dtype=float).reshape(x.shape)
 assert np.all((raw>0)&(raw<90))
 # Smooth DEM noise. Preserve each foundation as one connected group of nodes.
 a=raw.copy()
 for _ in range(3):
  b=np.pad(a,1,mode='edge')
  a=(4*a+b[2:,1:-1]+b[:-2,1:-1]+b[1:-1,2:]+b[1:-1,:-2])/8
 groups=np.arange(a.size).reshape(a.shape)
 cell=s.box(x[:-1,:-1],y[:-1,:-1],x[1:,1:],y[1:,1:])
 tree=s.STRtree(cell.ravel())
 for i,(t,g) in areas.items():
  if not C.intersects(g):continue
  if not ('building' in t or t.get('amenity')=='parking' or t.get('natural')=='water' or t.get('leisure') in ['garden','pitch'] or t.get('highway')=='pedestrian' or i in ('a8237463','a545437624')):continue
  for poly in s.get_parts(g):
   results=tree.query(poly.buffer(.25),predicate='intersects')
   if len(results)==0:continue
   v,u=np.divmod(results,nx-1)
   labels=np.unique([groups[v+j,u+k] for j in [0,1] for k in [0,1]])
   groups[np.isin(groups,labels)]=labels.min()
 labels=groups.ravel()
 counts=np.bincount(labels)
 def level(a):
  sums=np.bincount(labels,weights=a.ravel())
  return (sums[labels]/counts[labels]).reshape(a.shape)
 a=level(a)
 # Bound slopes including all edges that share a level foundation. The upper
 # and lower shortest-distance envelopes are both Lipschitz on the grid.
 from heapq import heapify,heappop,heappush
 links={}
 for v in np.unique(labels):links[int(v)]=set()
 for left,right in ((groups[1:],groups[:-1]),(groups[:,1:],groups[:,:-1])):
  for i,j in zip(left.ravel().tolist(),right.ravel().tolist()):
   if i!=j:links[i].add(j);links[j].add(i)
 def envelope(a):
  costs=a.ravel().tolist()
  q=[(costs[k],k) for k in links];heapify(q)
  while q:
   d,i=heappop(q)
   if costs[i]<d:continue
   for j in links[i]:
    if costs[j]>d+.245:
     costs[j]=d+.245;heappush(q,(d+.245,j))
  return np.asarray(costs)[groups]
 for _ in range(5):
  b=np.pad(a,1,mode='edge')
  a=level((4*a+b[2:,1:-1]+b[:-2,1:-1]+b[1:-1,2:]+b[1:-1,:-2])/8)
 a=(envelope(a)-envelope(-a))*.5
 grid=np.round(a,3)
 base=grid[round((510-y0)/step),round((351-x0)/step)]
 grid=np.round(grid-base,3)
 print('DEM range',raw.min(),raw.max(),'surface',grid.min(),grid.max(),'base',base,'largest pad',counts.max(),'slope',max(abs(np.diff(grid,axis=k)).max() for k in [0,1])/step)
 # Adaptive Delaunay refinement at 10 m DEM samples. Keep protected pads flat.
 pinned=counts[labels].reshape(x.shape)>1
 points=np.column_stack([x.ravel(),y.ravel()])
 active=((x-x0)%80==0)&((y-y0)%80==0)
 active[[0,-1],::6]=True;active[::6,[0,-1]]=True
 active[-1,-1]=True
 active=active.ravel()
 tol=np.where(pinned.ravel(),.003,.057)
 probes=s.points(points)
 for iteration in range(24):
  triangles=s.get_parts(s.delaunay_triangles(s.multipoints(points[active])))
  vertices=s.get_coordinates(triangles).reshape(-1,4,2)[:,:3,:]
  ix=((vertices[:,:,0]-x0)/step).astype(int)
  iy=((vertices[:,:,1]-y0)/step).astype(int)
  elevations=grid[iy,ix]
  coef=np.linalg.solve(np.concatenate((vertices,np.ones((*ix.shape,1))),axis=2),elevations[:,:,None])[:,:,0]
  j,k=s.STRtree(triangles).query(probes,predicate='intersects')
  diff=np.abs((coef[k,:2]*points[j]).sum(axis=1)+coef[k,2]-grid.ravel()[j])
  bad=diff>tol[j]
  if not bad.any():break
  order=np.argsort(diff[bad])
  pick=np.full(len(coef),-1,dtype=int)
  pick[k[bad][order]]=j[bad][order]
  active[pick[pick>=0]]=True
 assert not bad.any() and len(np.unique(j))==len(points)
 print('triangles',len(vertices),'grade',np.linalg.norm(coef[:,:2],axis=1).max(),'deviation',diff.max())
 mesh=np.concatenate((vertices,elevations[:,:,None]),axis=2)
 np.save('cache/ground.npy',mesh)
 setup(mesh)
def setup(mesh):
 global faces,buckets
 faces=mesh
 buckets={}
 for tri in mesh:
  a,b,c=tri.tolist()
  u,v=b[0]-a[0],b[1]-a[1];w,t=c[0]-a[0],c[1]-a[1]
  inv=1/(u*t-w*v)
  record=(a[0],a[1],a[2],t*inv,-w*inv,-v*inv,u*inv,b[2]-a[2],c[2]-a[2])
  for i in range(math.floor(min(a[0],b[0],c[0])/20),math.floor(max(a[0],b[0],c[0])/20)+1):
   for j in range(math.floor(min(a[1],b[1],c[1])/20),math.floor(max(a[1],b[1],c[1])/20)+1):
    buckets.setdefault((i,j),[]).append(record)
def load():
 setup(np.load('cache/ground.npy'))
def height(x,y):
 for a,b,h,r,s,t,u,d,e in buckets.get((math.floor(x/20),math.floor(y/20)),()):
  p=(x-a)*r+(y-b)*s;q=(x-a)*t+(y-b)*u
  if p>=-1e-7 and q>=-1e-7 and p+q<=1.0000001:return h+p*d+q*e
 raise ValueError((x,y))
def z(p):return height(p.real,p.imag)
def terrain(put,hole=None,fill=None):
 # A right-triangular prism occupies the local YZ plane of WedgePart.
 # Shift the face below grade so no ridge from the thickness pokes through paving.
 active=faces
 if hole is not None:
  polygons=s.polygons(faces[:,:,:2])
  hit=s.intersects(polygons,hole)
  # Cut only level pad triangles. Keep the DEM topology everywhere else.
  z=faces[hit,:,2]
  assert hit.any() and np.ptp(z)<.0001
  remnant=s.union_all(polygons[hit]).difference(hole)
  fill(remnant,float(z[0,0])-.044,.38,'769451','Grass',.001)
  active=faces[~hit]
 mesh=active[:,:,[0,2,1]].copy()
 mesh[:,:,2]*=-1
 mesh[:,:,1]-=.044
 mags=np.linalg.norm(np.roll(mesh,-1,axis=1)-mesh,axis=2)
 i=np.argmax(mags,axis=1);j=np.arange(len(i))
 a=mesh[j,i];b=mesh[j,(i+1)%3];c=mesh[j,(i+2)%3]
 u=(b-a)/mags[j,i,None]
 feet=a+((c-a)*u).sum(axis=1)[:,None]*u
 H=np.linalg.norm(c-feet,axis=1)
 up=(c-feet)/H[:,None]
 for end in (a,b):
  D=np.linalg.norm(feet-end,axis=1)
  back=(feet-end)/D[:,None]
  right=np.cross(up,back)
  center=(end+c)/2-right*np.sign(right[:,1:2])*.19
  R=np.stack((right,up,back),axis=2).reshape((-1,9))
  for (x,y,z),r,h,d in zip(center.tolist(),R.tolist(),H.tolist(),D.tolist()):
   put('Ground',complex(x,-z),y,(.38,h,d),'769451','Grass',cls='WedgePart',rot=r,CastShadow=False)
def road(put,a,b,w,h,t,c,mat,name,extra=.0,paint=False):
 # Interpolate both grade and crossfall. Split only where a change in slope requires it.
 u=(b-a)/abs(b-a);v=u*1j
 def section(a,b,ha,hb):
  L=abs(b-a);m=(a+b)/2;hm=z(m)
  if L>3 and (abs(hm-(ha+hb)/2)>.012 or L>8 and (max(ha,hb,hm)-min(ha,hb,hm)>.004 or L>30)):
   section(a,m,ha,hm);section(m,b,hm,hb);return
  grade=(hb-ha)/L;cross=(z(m+v*w*.5)-z(m-v*w*.5))/w
  # columns of the orthonormal world rotation
  dx=math.hypot(1,grade);dy=math.sqrt(1+grade**2+cross**2)
  x=[u.real/dx,grade/dx,-u.imag/dx]
  y=[(-grade*u.real+cross*u.imag)/dy,1/dy,(grade*u.imag+cross*u.real)/dy]
  zaxis=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
  R=[k for row in zip(x,y,zaxis) for k in row]
  put(name,m,(ha+hb)/2+h,(L*dx+extra,t,w),c,mat,rot=R,CanCollide=not paint,CastShadow=False)
 section(a,b,z(a),z(b))
