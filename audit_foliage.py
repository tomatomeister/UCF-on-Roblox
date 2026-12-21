"""Verify the generated palm skeletons in metres before terrain draping."""
from details import palm
from math import dist
for origin,count,n in [(233+519j,13,5),(0j,13,5),(850j,8,3)]:
 leaves=[]
 def record(label,p,h,size,*args,**kw):
  if label!='Frond':return
  assert kw['CanCollide'] is False
  r=kw['rot']
  delta=[r[i]*(size[0]-.035)/2 for i in (0,3,6)]
  xyz=(p.real,h,-p.imag)
  leaves.append([[v+t*d for v,d in zip(xyz,delta)] for t in (-1,1)])
 palm(record,origin,8)
 assert len(leaves)==n*count
 for i in range(0,len(leaves),n):
  last=(origin.real,7.91,-origin.imag)
  for start,end in leaves[i:i+n]:
   assert dist(start,last)<1e-8
   last=end
print('Palm joints verified')
