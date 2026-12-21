import csv,zipfile
from pathlib import Path
ids=Path('references/baseline13.txt').read_text().split()
rows={r['area']:r for r in csv.DictReader(open('generated.csv'))}
assert len(set(ids))==len(ids)==122
with zipfile.ZipFile('UCF Source 1.2.zip') as source,open('refinements.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['area','name','current evidence','model differs from 1.2'])
 for key in ids:
  path=f'world/Buildings/{key}.model.json'
  assert Path(path).read_bytes()!=source.read(path),key
  w.writerow([key,rows[key]['name'],rows[key]['status'],'yes'])
