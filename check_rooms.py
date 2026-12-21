"""Check all new furnishings against OSM shells independent of the game client."""
from validate import areas
from details import commons,pair
from shapely.geometry import Polygon
for b,k in [('a309479816','88'),('a308490448','95'),('a315876460','50'),('a309480214','1')]:
 g=areas[b][1]
 parts=[]
 bad=[]
 def check(name,x,z,size,col,mat,u,**kw):
  w,h,d=size
  corners=Polygon([pair(x+u*complex(a*w/2,c*d/2)) for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]])
  if not g.contains(corners):bad.append((name,x))
  parts.append({})
 commons(check,parts,lambda *args:None,g,k,'')
 print(k,len(parts),len(bad),bad[:3])
 assert not bad
