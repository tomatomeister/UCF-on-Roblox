"""Verify inventory, object dimensions and transforms in the generated Rojo scene."""
from collections import Counter
import csv,json
from pathlib import Path
import numpy as np

def objects(model):
 for part in model.get('Children',[]):
  yield part
  yield from objects(part)

def inspect():
 inventory={r['area']:r for r in csv.DictReader(open('generated.csv'))}
 models={p.name.split('.')[0]:p for p in Path('world/Buildings').glob('*.model.json')}
 assert inventory.keys()==models.keys(),inventory.keys()^models.keys()
 counts=Counter()
 for path in sorted(Path('world').rglob('*.model.json')):
  model=json.loads(path.read_bytes())
  if path.parent.name=='Buildings':
   row=inventory[path.name.split('.')[0]]
   assert int(row['parts'])==len(model['Children']),path
  frames=[]
  sizes=[]
  names=[]
  for obj in objects(model):
   prop=obj.get('Properties',{})
   if 'CFrame' not in prop:continue
   assert prop.get('Anchored'),(path,obj['Name'])
   frames.append(prop['CFrame'])
   sizes.append(prop['Size'])
   names.append(obj['Name'])
  if not frames:continue
  cf=np.asarray(frames)
  dims=np.asarray(sizes)
  rotations=cf[:,3:].reshape(-1,3,3)
  err=np.max(np.abs(rotations@rotations.transpose(0,2,1)-np.eye(3)),axis=(1,2))
  bad=(~np.isfinite(cf).all(axis=1))|(~np.isfinite(dims).all(axis=1))|(dims.min(axis=1)<=0)|(dims.max(axis=1)>2048)|(err>.001)|(np.abs(np.linalg.det(rotations)-1)>.001)
  counts['parts']+=len(names)
  counts['invalid']+=int(bad.sum())
  if bad.any():
   i=np.flatnonzero(bad)[0]
   print(path,int(bad.sum()),names[i],dims[i],err[i],np.linalg.det(rotations[i]))
 print(len(models),'models',dict(counts))
 assert counts['invalid']==0
if __name__=='__main__':inspect()
