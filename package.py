from pathlib import Path
import hashlib,zipfile
root=Path('release/1.31')
def bundle(name,files):
 path=Path(name+'.zip')
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
  for f in sorted(set(files)):
   if f.is_file() and not f.name.startswith('.') and not f.name.endswith('.lock'):z.write(f)
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  print(path,len(z.namelist()),path.stat().st_size)
 return path
game=root/'UCF-Explorer-1.31.rbxl'
assert game.read_bytes().startswith(b'<roblox!')
from review_release import check
check(root)
files=[*Path('.').glob('*.py'),*Path('.').glob('*.sh'),*[p for p in Path('.').glob('*.md') if p.name!='ROBLOX-STUDIO-COMPATIBILITY.md'],*Path('.').glob('*.json'),*Path('.').glob('*.csv'),*Path('.').glob('*.txt'),Path('references/baseline13.txt'),*Path('references').glob('*.json'),*Path('references').glob('*.py'),*root.glob('*.md')]
for folder in ['world','tests','src']:files.extend(Path(folder).rglob('*'))
files.extend([Path('cache/rows06.json'),Path('cache/ground.npy')])
src=bundle('UCF Source 1.31',files)
play=bundle('UCF Campus Explorer 1.31',[game,root/'flags.txt',*root.glob('*.html'),*root.glob('*.md'),*root.glob('*.csv'),*(root/'Views').glob('*.jpg'),*(root/'UnionPlans').glob('*.png')])
Path('SHA256SUMS-1.31').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n' for p in [game,src,play]))
