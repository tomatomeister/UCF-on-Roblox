"""Hitt first-floor north study area. Interpretations of UCF Libraries rooms 171 and 174."""
from shapely.geometry import Polygon
from details import pair,kit
centres=[(1.878,99.365),(7.863,99.365),(20.14,87.464),(8.645,106.64),(14.623,106.64),(20.6,106.64)]
def rooms(put,parts,g,o,u,level):
 p,sign,light,*_=kit(put,parts,o,u,level)
 for index,(x,y) in enumerate(centres):
  envelope=Polygon([pair(o+u*complex(x+a,y+b)) for a,b in [(-2.79,-2.61),(2.79,-2.61),(2.79,2.61),(-2.79,2.61)]])
  assert g.contains(envelope), (index,envelope.difference(g).area)
  def add(name,a,b,z,w,d,h,col,mat='SmoothPlastic',solid=False,**kw):
   p(name,x+a,y+b,z,w,d,h,col,mat,CanCollide=solid,**kw)
  steel='52585c'
  add('Carpet tile',0,0,.154,5.44,5.04,.029,'58585a','Fabric')
  add('Display wall',0,2.51,0,5.48,.132,3.48,'e6e3dc','Concrete',True)
  for side in [-1,1]:
   add('Acoustic panel',side*2.67,0,0,.14,5.05,3.48,'dedbd5','Concrete',True)
   add('Wall base',side*2.58,0,.03,.051,4.97,.142,steel)
   add('LED panel',side*1.25,0,3.31,.46,1.82,.045,'fffef7','Neon')
  add('Glass front',.87,-2.47,.04,3.53,.075,3.06,'9db5bd','Glass',True,Transparency=.72)
  add('Frame header',0,-2.47,3.06,5.43,.155,.39,'dbd9d4','Concrete',True)
  for a in [-2.59,-.92,.87,2.62]:
   add('Aluminium frame',a,-2.47,.02,.096,.13,3.08,steel,'Metal')
  add('Sill',.87,-2.47,.04,3.54,.124,.071,steel,'Metal')
  add('Screen casing',0,2.36,1.27,2.03,.116,1.15,'202226')
  add('Presentation screen',0,2.291,1.306,1.954,.026,1.071,'15191b','Glass')
  add('Power plate',0,2.41,.8,.18,.042,.27,'f7f5f0')
  add('Data port',0,2.382,.85,.093,.023,.054,steel)
  add('Whiteboard',-2.548,.32,.979,.058,2.7,1.326,'faf9f6')
  add('Pen tray',-2.49,.32,.948,.148,2.8,.046,steel,'Metal')
  for j,c in enumerate(['226785','a4433b','272929']):
   add('Marker',-2.466,.08+j*.22,1,.027,.17,.029,c)
  add('Tabletop',.22,-.12,.739,1.19,2.43,.072,'f2f0e9','SmoothPlastic',True)
  for side in [-1,1]:
   for end in [-1,1]:
    add('Table leg',.22+side*.51,-.12+end*1.098,.04,.068,.068,.702,'989d9c','Metal')
    a=.22+side*1.026;b=-.12+end*.61
    colour=('789844' if index%2 else '345690' if side==end else '42736e')
    add('Study chair',a,b,.449,.466,.512,.071,colour,'SmoothPlastic',True)
    add('Mesh back',a+side*.221,b,.496,.064,.514,.487,colour,'Fabric',True)
    for edge in [-1,1]:
     add('Chair rail',a,b+edge*.238,.046,.453,.037,.048,steel,'Metal')
     for leg in [-1,1]:
      add('Chair leg',a+leg*.195,b+edge*.238,.046,.04,.037,.419,steel,'Metal')
  sign('STUDY   /   MODEL',x+.39,y-2.587,1.52,1.92)
  light(x,y+1.54,3.3)

def spines(p,x,y,row):
 # Uneven runs of books on each side of the existing solid bookshelf.
 palette=['455b71','83514d','72785b','b3986e','806879','344d59','ab764e']
 z=.19+row*.38
 for side in [-1,1]:
  for j in range(8):
   code=int(x*10+y+row*3+j*5+side)%7
   p('Bound volumes',x+side*.359,y+(j-3.5)*.603,z,.035,.585,.257+code*.009,palette[code],CanCollide=False)
  p('Shelf lip',x+side*.369,y,z-.033,.036,4.92,.036,'756553','Metal',CanCollide=False)
