"""Public space studies. Locations inside shells are estimated from public references."""
from residence import *
from details import pair
from shapely.geometry import Point
joint=163.562915-34.782592j
eng_axis=(40.561285+40.530813j)
eng_axis/=abs(eng_axis)
def engineering(put,parts,fill,g,k):
 # Real shared face of Engineering I and II. Opening placement estimated at midpoint.
 o=joint;u=eng_axis
 p,F,frame,door,art,sofa,plant,sign,light=joinery(put,parts,o,u,0)
 _,_,_,table,chair,_=kit(put,parts,o,u,0)
 def inside(x,y,r=3):return g.contains(Point(*pair(o+u*complex(x,y))).buffer(r))
 if k=='91':
  for x in [-23,-16,-8,0,8,16,23]:
   for y in (4,14,24,34,44):
    if not inside(x,y):continue
    light(x,y,12.43 if y<=14 else 3.64)
    if y<14 or abs(x)<3:continue
    for dx in (-1.76,1.76):
     table(x+dx,y,2.96)
     for off in [-.76,.76]:
      p('Lab terminal',x+dx+off,y,.82,.69,.12,.44,graphite)
      F('Display',x+dx+off,y-.074,.865,.62,.024,.35,'44738a')
  for x in (-24,-15,-7,7,15,24):
   if not inside(x,6,2):continue
   p('Atrium pier',x,5,.15,.7,.7,14.48,'dfcfac','Concrete')
   p('Base',x,5,.15,1.02,1.02,.89,'864636','Brick')
   if inside(x,10,3):
    sofa(x,8.5,3,'3c6768')
    table(x,10.95)
    plant(x+2.46,8.7,.16,.392)
  for level in range(1,4):
   p('Gallery fascia',0,16.5,level*3.7,40,.52,.45,'ebddc3')
   for x in range(-18,19,3):
    if inside(x,16.52,1):p('Lab glazing',x,16.59,level*3.7+.53,2.8,.16,2.36,'547884','Glass',Transparency=.24)
  for x in (-16,0,16):
   if inside(x,16,1.5):
    p('Lab wall',x,16.5,.14,10,.29,3.68,ivory)
    sign('TEACHING LABS',x,16.32,2.42,5.2)
  for x in [-19,-9,0,9,19]:
   p('Truss',x,8.1,13.18,.3,16,.6,graphite,'Metal')
   F('Banner',x,8,7.2,2,.11,5.86,'e5b03f' if x else dark)
  sign('ENGINEERING I',0,.46,3.2,6.66,True)
  sign('ENGINEERING II   /   ATRIUM',0,1.9,6.2,10.6)
 else:
  fill(g,4.87,.22,cream,'Concrete',.18)
  for x in range(-28,29,8):
   for y in (-6,-15,-23):
    if inside(x,y,1.2):light(x,y,4.52)
  for x in (-19,-6,7,20):
   if not inside(x,-12,5):continue
   p('Classroom back',x,-17.5,.15,12.9,.18,4.5,ivory)
   p('Teaching board',x,-17.32,1.12,8.5,.12,1.79,'f1f3ea')
   p('Side wall',x-6.43,-12.5,.15,.16,10,4.5,'d4c8a8')
   p('Glass partition',x,-6.9,.15,8,.15,3.47,'82999e','Glass',Transparency=.54)
   sign('CLASSROOM',x,-6.79,2.85,4.7,True)
   for y in (-14.48,-11.58,-8.73):
    for dx in (-3.37,0,3.37):
     p('Writing desk',x+dx,y,.84,2.68,.66,.1,oak,'Wood')
     for end in [-1,1]:
      p('Desk frame',x+dx+end*1.19,y,.16,.086,.55,.68,dark,'Metal')
      chair(x+dx+end*.61,y+.68,1,'4c6979')
  sign('ENGINEERING II',0,-.54,3.18,6.5)
