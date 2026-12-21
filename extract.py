import osmium,json
from shapely import from_wkb
factory=osmium.geom.WKBFactory()
def inside(x,y):return -81.217<x<-81.174 and 28.581<y<28.623
out=[]
class Campus(osmium.SimpleHandler):
 def area(self,a):
  if not any(k in a.tags for k in ('building','amenity','landuse','natural','leisure','water','area','building:part')):return
  try:g=from_wkb(factory.create_multipolygon(a))
  except RuntimeError:print("Invalid area",a.id);return
  if inside(*g.centroid.coords[0]):
   out.append(['a'+str(a.id),dict(a.tags),g.wkt])
 def way(self,w):
  if any(k in w.tags for k in ('highway','waterway','railway','barrier')) and any(inside(n.lon,n.lat) for n in w.nodes):
   out.append(['w'+str(w.id),dict(w.tags),from_wkb(factory.create_linestring(w)).wkt,[n.ref for n in w.nodes]])
 def node(self,n):
  if n.tags and inside(n.location.lon,n.location.lat):
   out.append(['n'+str(n.id),dict(n.tags),f'POINT ({n.location.lon} {n.location.lat})'])
Campus().apply_file('cache/Orlando.osm.pbf',locations=True)
json.dump(out,open('cache/features.json','w'))
print(len(out))
