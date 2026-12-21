from pathlib import Path
import requests, concurrent.futures, json, hashlib
sources={
'roth.html':'https://ucfknights.com/roth-tower-project',
'library.html':'https://library.ucf.edu/21st/phase-ia/',
'uwc.html':'https://cah.ucf.edu/uwc/faq-items/where-are-you-located/',
'survey-response.html':'https://spaceadmin.provost.ucf.edu/documents/reports/2021-Educational-Plant-Survey.pdf',
'map.html':'https://map.ucf.edu/',
'map.js':'https://map.ucf.edu/static/js/map.min.js?1.17.0',
'rojo.zip':'https://github.com/rojo-rbx/rojo/releases/download/v7.7.1/rojo-7.7.1-macos-aarch64.zip',
'gis.json':'https://services.arcgis.com/dVL5xxth19juhrDY/ArcGIS/rest/services/UCF_Study_Space_Labelled_WFL1/FeatureServer/0/query?where=1%3D1&outFields=*&outSR=4326&f=geojson',
'Orlando.osm.pbf':'https://download.bbbike.org/osm/bbbike/Orlando/Orlando.osm.pbf',
'locations.kml':'https://map.ucf.edu/locations.kml?v=1676054291.0',
'elevation.tif':'https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/n29w082/USGS_13_n29w082.tif',
'aerial.jpg':'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/17/54658/35970'}
def get(item):
 name,url=item
 p=Path('cache',name)
 try:
  if not p.exists():
   r=requests.get(url,timeout=120);r.raise_for_status()
   p.write_bytes(r.content)
  print(name,p.stat().st_size,flush=True)
 except Exception as e:print(str(e)[:130])
Path('cache').mkdir(exist_ok=True)
get(("map.html",sources["map.html"]))
import math
points=json.JSONDecoder().raw_decode(Path("cache/map.html").read_text().split("\"points\"")[1].split(":",1)[1].strip())[0] if Path("cache/map.html").exists() else {}
for key in "40 91 2 132 1 135 137 319".split() if points else []:
 y,x=points[key]["gpoint"]; a=int((180+x)/360*262144); b=int((1-math.asinh(math.tan(math.radians(y)))/math.pi)*131072)
 for i in range(a-1,a+2):
  for j in range(b-1,b+2):sources[f"{i}-{j}.jpg"]=f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/18/{j}/{i}"
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,sources.items()))
Path('manifest.json').write_text(json.dumps({n:dict(url=u,sha256=hashlib.sha256(Path('cache',n).read_bytes()).hexdigest() if Path('cache',n).exists() else None) for n,u in sources.items()},indent=2))
