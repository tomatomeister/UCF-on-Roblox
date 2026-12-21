from pathlib import Path
import requests,json
root=Path('references')
urls={'housing.html':'https://www.housing.ucf.edu/choices/towers/','tower.jpg':'https://www.housing.ucf.edu/wp-content/uploads/sites/97/2025/10/Tower1600x600-991x500.jpg','viewbook.pdf':'https://www.housing.ucf.edu/wp-content/uploads/sites/34/2025/10/Housing-Viewbook-Redesign-Print.pdf','study.html':'https://library.ucf.edu/services/study-rooms/'}
urls.update({"42.png":"https://www.housing.ucf.edu/wp-content/uploads/sites/97/2025/10/towers42-furniture-01-1-scaled.png","maps.html":"https://library.ucf.edu/maps/"})
import re
if not (root/"maps.html").exists():
 r=requests.get(urls['maps.html'],timeout=30)
 r.raise_for_status()
 (root/"maps.html").write_bytes(r.content)
for num,url in enumerate(re.findall(r'href="([^"]+jch-[^"]+-floor.png)"',(root/"maps.html").read_text()),1):urls[f"lib{num}.png"]=url
for file,url in urls.items():
 if not (root/file).exists():
  r=requests.get(url,timeout=25);print(file,r.status_code)
  if r.ok:(root/file).write_bytes(r.content)
(root/'manifest.json').write_text(json.dumps(urls,indent=2))
