"""Procedural varnished sports maple, an optional local player material.

The grain runs parallel to the long sides of the floor. This generates a
repeatable procedural material without packing external photography. Nothing
here contacts the network or Roblox's asset store. Run only to change the
material. The regular geometry generator consumes the prepacked files.
"""
from pathlib import Path
import numpy as np
from base64 import b64encode
from subprocess import run,PIPE
root=Path('src/SurfaceMaps')
def module(raw,channel):
 z=run(['zstd','-q','-15','-c','--stream-size='+str(len(raw))],input=raw,stdout=PIPE,check=True).stdout
 assert run(['zstd','-qdc'],input=z,stdout=PIPE,check=True).stdout==raw
 v=b64encode(z).decode()
 n=0
 for n,k in enumerate(range(0,len(v),110000),1):
  (root/('Maple'+channel+str(n)+'.luau')).write_text('-- Procedural court finish from maple_finish.py\nreturn "'+v[k:k+110000]+'"\n')
 return n
def generate():
 rng=np.random.default_rng(407130)
 size=512
 y,x=np.mgrid[:size,:size]
 board=x//16
 u=(x%16)/16
 v=y*np.pi*2/size
 # Continuous grain follows a gently varying annual-ring curve.
 turn=rng.uniform(-np.pi,np.pi,32)[board]
 a=u+.119*np.sin(v+turn)+.055*np.sin(v*2-turn)+.013*np.cos(5*v+turn*7)
 rings=np.sin(a*27+turn*9+np.sin(v*2-turn)*.71)
 filament=np.sin(a*51+turn*11+v*2)
 cut=((y+rng.integers(0,512,32)[board])%size)
 index=2*board+(cut>=213)
 cast=rng.normal(0,6.1,64)[index]
 seam=(x%16==0)|(cut==0)|(cut==213)
 grain=cast+1.659*rings+1.116*filament+rng.normal(0,1.791,x.shape)-seam*11.75
 diffuse=np.stack([221+grain,184+grain*1.107,132+grain*1.194],axis=2)
 def rgba(color):
  t=np.full((size,size,4),255,dtype=np.uint8)
  t[:,:,:3]=np.clip(color,0,255).round().astype(np.uint8)
  return t.tobytes()
 rough=(85.4+cast*.411+rings*1.167+seam*39)[:,:,None]
 relief=seam.astype(float)*6.95+rings*.193
 normal=np.stack([128+np.roll(relief,1,axis=1)-np.roll(relief,-1,axis=1),128+np.roll(relief,-1,axis=0)-np.roll(relief,1,axis=0),np.full_like(x,255)],axis=2)
 args=[]
 for name,data in [('ColorMap',diffuse),('NormalMap',normal),('RoughnessMap',rough)]:
  chunks=module(rgba(data),name)
  args.append(f'{name}={{{size},{chunks}}}')
 (root/'Maple.luau').write_text('return {'+','.join(args)+'}\n')
 print('maple',args)
if __name__=='__main__':generate()
