"""An original, repeatable fine aggregate surface for weathered campus paving.
The procedural source is local. Channel modules are read by OutdoorFinishes.
Rebuild only to change the grain pattern or compression.
"""
from pathlib import Path
from base64 import b64encode
from subprocess import run,PIPE
import numpy as np

root=Path('src/SurfaceMaps')

def encode(series,channel,values):
 n=values.shape[0]
 buf=np.full((n,n,4),255,dtype=np.uint8)
 buf[:,:,:3]=np.round(np.clip(values,0,255)).astype(np.uint8)
 raw=buf.tobytes()
 packed=run(['zstd','-q','-15','-c','--stream-size='+str(len(raw))],input=raw,check=True,stdout=PIPE).stdout
 assert run(['zstd','-qdc'],input=packed,stdout=PIPE,check=True).stdout==raw
 enc=b64encode(packed).decode('ascii')
 for j,k in enumerate(range(0,len(enc),110000),1):
  (root/f'{series}{channel}{j}.luau').write_text('-- Generated local material, see bitumen.py\nreturn "'+enc[k:k+110000]+'"\n')
 return f'{channel}={{{n},{j}}}'

def texture():
 size=384
 rng=np.random.default_rng(1310216)
 v,u=np.mgrid[:size,:size]/size
 def noise(n):
  # Four wrapped samples at cubic interpolation weights.
  lattice=rng.normal(0,1,(n,n))
  x=np.floor(u*n).astype(int);y=np.floor(v*n).astype(int)
  a=u*n-x;b=v*n-y
  a=a*a*(3-2*a);b=b*b*(3-2*b)
  return (lattice[y,x]*(1-a)+lattice[y,(x+1)%n]*a)*(1-b)+(lattice[(y+1)%n,x]*(1-a)+lattice[(y+1)%n,(x+1)%n]*a)*b
 film=noise(6)*1.6+noise(12)*2.34+noise(29)*1.68
 sand=noise(123)*8.51+noise(65)*3.816
 pebble=noise(size)*9.746
 quartz=np.maximum(0,noise(211)-.97)*49.455
 gap=np.maximum(0,-sand*.142-1)*21.361
 light=171.32+film+sand+pebble+quartz-gap
 albedo=np.stack((light+1.23+film*.296,light-.4,light-3.66-quartz*.181),axis=2)
 relief=.616*pebble+sand*.583+quartz*.286-gap*.25
 nx=np.roll(relief,1,axis=1)-np.roll(relief,-1,axis=1)
 ny=np.roll(relief,-1,axis=0)-np.roll(relief,1,axis=0)
 norm=np.stack((nx,ny,np.full_like(nx,72)),axis=2)
 norm/=np.linalg.norm(norm,axis=2,keepdims=True)
 rough=198.61+film*2.032-sand*.583-quartz*.355
 rough=rough.reshape(192,2,192,2).mean(axis=(1,3))[:,:,None]
 notes=[encode('Aggregate',channel,d) for channel,d in [('ColorMap',albedo),('NormalMap',(norm+1)*127.5),('RoughnessMap',rough)]]
 (root/'Aggregate.luau').write_text('return {'+','.join(notes)+'}\n')
 print(notes)
if __name__=='__main__':texture()
