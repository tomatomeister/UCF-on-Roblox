"""Check all new furnishings against OSM shells independent of the game client."""
from validate import areas
# Arena geometry has its own generator and Studio checks since 1.30.
from details import commons,pair
from shapely.geometry import Polygon,MultiPoint
import honors_rooms
for b,k in [('a309479816','88'),('a308490448','95'),('a309480214','1')]:
 g=areas[b][1]
 parts=[]
 bad=[]
 def check(name,x,z,size,col,mat,u,**kw):
  w,h,d=size
  corners=Polygon([pair(x+u*complex(a*w/2,c*d/2)) for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]])
  if k=='95' and 'rot' in kw:
   r=kw['rot']
   if r==[0,-1,0,1,0,0,0,0,1]:
    corners=MultiPoint([pair(x+complex(a*h/2,c*d/2)) for a in (-1,1) for c in (-1,1)]).convex_hull
   else:
    corners=MultiPoint([pair(x+sum(complex(r[j],-r[j+6])*v/2 for j,v in enumerate((a*w,b*h,c*d)))) for a in (-1,1) for b in (-1,1) for c in (-1,1)]).convex_hull
  if not g.contains(corners):bad.append((name,x))
  parts.append({})
 if k=='95':honors_rooms.build(check,parts,lambda *args:None,g)
 else:commons(check,parts,lambda *args:None,g,k,'')
 print(k,len(parts),len(bad),bad[:3])
 assert not bad
