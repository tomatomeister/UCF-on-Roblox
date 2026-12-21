from validate import *
from PIL import Image,ImageDraw
import math
def tile(x,y):return (180+x)/360*262144,(1-math.asinh(math.tan(math.radians(y)))/math.pi)*131072
for k in ['40','91','2','132','1','135','137','319']:
 y,x=points[k]['gpoint'];a,b=map(int,tile(x,y))
 im=Image.new('RGB',(768,768))
 for i in range(a-1,a+2):
  for j in range(b-1,b+2):im.paste(Image.open(f'cache/{i}-{j}.jpg'),((i-a+1)*256,(j-b+1)*256))
 d=ImageDraw.Draw(im)
 def draw(g,color):
  for poly in s.get_parts(g):
   for ring in s.get_rings(poly):
    d.line([((u-a+1)*256,(v-b+1)*256) for u,v in [tile(*p) for p in ring.coords]],fill=color,width=2)
 for i,t,g,*_ in data:
  if i in B and B[i][1].distance(local(Point(x,y)))<150:draw(s.from_wkt(g),'cyan')
 for f in json.load(open('cache/gis.json'))['features']:
  if f['geometry']:draw(shape(f['geometry']),'yellow')
 u,v=tile(x,y);u=(u-a+1)*256;v=(v-b+1)*256
 d.ellipse((u-4,v-4,u+4,v+4),fill='red')
 if k in ['135','137','319']:
  for w in paths:
   if local(s.from_wkt(w[2])).distance(local(Point(x,y)))<210:d.line([((u1-a+1)*256,(v1-b+1)*256) for u1,v1 in [tile(*p) for p in s.from_wkt(w[2]).coords]],fill='magenta',width=2)
  im.resize((480,480)).save(f'cache/access{k}.png')
 im.crop((u-200,v-200,u+200,v+200)).save(f'cache/check{k}.png')
