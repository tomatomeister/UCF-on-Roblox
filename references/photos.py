import re,requests,json,concurrent.futures as cf
from pathlib import Path
urls={}
for block in Path("cache/locations.kml").read_text().split("<Placemark"):
 m=re.search(r'show=(\d+)',block)
 img=re.search('img src="([^"]+)"',block)
 if m and img and m[1] in '132 50 1 2 40 91 95 52 137 135 360 88 129 130 133 26 123 54 98 94 12 45 79'.split():urls[m[1]]=img[1]
def download(k):
 p=Path('references',k+'.jpg')
 if not p.exists():
  r=requests.get(urls[k],timeout=15)
  if r.ok and 'image' in r.headers.get('Content-Type',''):p.write_bytes(r.content)
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(download,urls))
Path('references/photos.json').write_text(json.dumps(urls,indent=2))
