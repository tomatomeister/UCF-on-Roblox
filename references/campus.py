"""Public references for campus features. Images stay in the local reference cache."""
from pathlib import Path
import requests,json,re,concurrent.futures
root=Path('references')
sources={
'bhc-garden.jpg':'https://honors.ucf.edu/wp-content/uploads/sites/6/2024/10/Garden-767x500.jpg',
'union.pdf':'https://studentunion.ucf.edu/wp-content/uploads/sites/39/2025/12/SU-MAP-2.pdf',
'rwc.html':'https://rwc.sdes.ucf.edu/facilities/weight-floor/',
'honors.html':'https://honors.ucf.edu/resources/learning-lab/',
'garden.html':'https://honors.ucf.edu/about/meditation-garden/',
'arena.html':'https://www.additionfiarena.com/events/seating',
'engineering.pdf':'https://fp.ucf.edu/wp-content/uploads/planning/UCF%20CIP%20FY24-25.pdf'}
def fetch(item):
 name,url=item
 f=root/name
 if not f.exists():
  r=requests.get(url,timeout=25)
  if not r.ok or (name.endswith('.pdf') and not r.content.startswith(b'%PDF')):print('Unavailable',name);return
  f.write_bytes(r.content)
with concurrent.futures.ThreadPoolExecutor(5) as ex:list(ex.map(fetch,sources.items()))
(root/'campus.json').write_text(json.dumps(sources,indent=2))
