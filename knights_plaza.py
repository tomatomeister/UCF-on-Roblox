"""Knights Plaza and the lawn on West Plaza Drive.

Local x is parallel to the broad paver courses, y increases toward the arena.
Photo estimates are independent of the mapped pedestrian polygon, 32 tree
points, bicycle parking, stage and five open shade roofs.
"""
from math import pi,sin,cos
import numpy as np
import shapely as S
from shapely.affinity import affine_transform
from commons_geometry import Site,xy,polar
from metric_surfaces import Overlay,disc
import plaza_landscape as garden
import plaza_crossings
O=214.57+515.38j
U=(.963-.267j)/abs(.963-.267j)
siteid='a677132960'
stage_radius=6.256
iron='444744'
bright='c9c5bb'
stone='c8bba3'
brick='b7956e'
fabric='ded9ce'
def loc(p):return (p-O)/U
def pos(x,y):return O+U*complex(x,y)
def transform(g,out=True):
 if out:return affine_transform(g,[U.real,-U.imag,U.imag,U.real,O.real,O.imag])
 a=-O/U
 return affine_transform(g,[U.real,U.imag,-U.imag,U.real,a.real,a.imag])
def managed(p):
 q=loc(p)
 return -52.328<q.real<56.781 and -53.631<q.imag<27.25
def bed_shapes():
 # Keep public through traffic clear of standing furniture. Each group
 # contains the inner palm grates, a bench and one long fountain planter.
 places=[]
 for y,Y in [(-19.12,-6.835),(-3.637,8.826),(11.35,24.134)]:
  x=-11.381+.091*(y+14)
  X=-11.381+.091*(Y+14)
  places.append(S.Polygon([(x-13.274,y),(x+.473,y),(X+.473,Y),(X-13.274,Y)]))
  places.append(S.Polygon([(21.293,y-.812),(33.925-.096*(y+18),y-.812),(33.901-.092*(Y+18),Y-.812),(21.293,Y-.812)]))
 return places

def furniture():
 return bed_shapes()+[S.Point(x,y).buffer(1.817) for x,y,_ in garden.spires]

def turf():
 pad=S.Polygon([(-46.2,-15.187),(-24.61,-18.746),(-20.944,22.411),(-39.91,26.771)])
 return pad.difference(S.union_all([S.LineString([(-47,y+5.064),(-19,y-.116)]).buffer(1.317) for y in [-5.62,8.268]]))
def wing():
 # An original simplified inlay with swept bands, a curved neck and one star.
 # Preserve the visible gaps in the stonework. This is not a traced logo.
 g=[]
 def sweep(a,b,c,d,n=26):
  return [a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3 for t in [i/n for i in range(n+1)]]
 for a,b,c,d,w in [(5.12+8.697j,.063+7.011j,2.652+2.021j,9.936-5.167j,.85),
                     (3.236+8.291j,-.585+5.237j,-.712+.163j,6.824-4.872j,1.209),
                     (1.412+7.228j,-4.238+2.96j,-.276-2.75j,4.579-4.207j,1.23),
                     (-1.587+4.672j,-4.166+1.768j,-2.675-3.836j,2.156-5.18j,1.323),
                     (-2.976+.719j,-3.679-3.391j,-1.273-5.451j,1.651-6.669j,1.43),
                     (-2.303-4.44j,-1.774-7.03j,.996-8.627j,3.37-9.074j,1.29)]:
  curve=sweep(a,b,c,d)
  strip=[w*sin(pi*j/(len(curve)-1))**.75 for j in range(len(curve))]
  norm=[(curve[min(j+1,len(curve)-1)]-curve[max(0,j-1)]) for j in range(len(curve))]
  g.append(S.make_valid(S.Polygon([xy(z) for z in curve]+[xy(v-1j*w1*u/abs(u)) for v,u,w1 in zip(reversed(curve),reversed(norm),reversed(strip))])))
 g.append(S.Polygon([xy(p) for p in sweep(10.58-4.44j,5.183-1.91j,1.638+4.676j,9.521+5.023j)]+[(10.656,5.456),(11.551,4.239),(11.489,2.745),(10.448,1.183),(9.48,2.104),(8.389,2.183),(8.044,1.179),(9.642,-1.967)]))
 g.append(S.Polygon([(11.337,-3.859),(10.838,-1.176),(11.885,1.239),(12.678,1.89),(12.315,2.932),(13.017,2.349),(13.278,.355),(12.836,-1.822)]))
 for j in range(3):
  chain=sweep(6.311-4.329j-(1.402+.144j)*j,9.556-7.079j-(1.728+.081j)*j,7.136-8.821j-1.312*j,6.913-11.626j-1.249*j)
  g.append(S.LineString([xy(v) for v in chain]).buffer(.32,quad_segs=5))
 g.append(S.Polygon([(6.134+(1.081 if j%2==0 else .354)*cos(j*pi*.25),7.143+(1.161 if j%2==0 else .354)*sin(j*pi*.25)) for j in range(8)]))
 return S.union_all(g).simplify(.036)
def paving(s,fill,area,layer):
 floor=transform(area,False)
 plaza=S.Polygon([(-48,-16.83),(-26,-21.42),(-8,-25.77),(28,-25.61),(46,-22.71),(43,24.86),(-22,29.65),(-41,28.636)])
 light='d4cdbd'
 fill(transform(floor.intersection(plaza)),.124,.063,light,'Pavement',.044)
 roads=[]
 for j in range(8):
  y=-20.146+j*6.021
  # Course centres shift slightly at the two outside rows of palms.
  left=-47.208+.201*(y+16)
  right=48.902-.119*y
  p=S.LineString([(left,y+4.52),(-11.604,y),(21.245,y-.138),(right,y-6.946)])
  roads.append(p.buffer(1.494,cap_style=2,join_style=2))
 dark=S.union_all(roads).intersection(floor).intersection(plaza)
 # Pale paving also crosses the palm rows. Turf takes the place of
 # the dark course between the inner palm and the plaza boundary.
 green=turf().union(S.union_all(bed_shapes()).intersection(dark)).intersection(floor)
 fill(transform(dark),.131,.069,'79776e','Pavement',.045)
 fill(transform(green),.141,.083,'69904c','Grass',.042)
 emblem=wing()
 for p in S.get_parts(emblem):
  if p.geom_type=='Polygon':fill(transform(p),.144,.048,'474946','Pavement',.046)
 # Keep one continuous UV origin on each surface including all disjoint bands.
 skin=plaza.intersection(floor).difference(green)
 layer.add('Plaza ashlar',skin.difference(dark).difference(emblem),.134,'Pavers',2.25,'f1e8d8')
 layer.add('Plaza bands',dark.difference(green).difference(emblem),.142,'Pavers',2.25,'919087')
 layer.add('Plaza inlay',emblem,.154,'Pavers',1.949,'545652')
 layer.add('Plaza lawns',green,.152,'Turf',2.02,'acbf96')
 for j in range(16):
  a=j/15
  t=s.child(-11.26+32.117*a,-25.638)
  t.cylinder('Bollard footing',0,0,.131,.281,.066,'918a82','Concrete')
  t.cylinder('Plaza bollard',0,0,.159,.154,.871,'494b47','Metal',solid=True)
  for z in [.863,.932]:t.cylinder('Turned groove',0,0,z,.167,.034,'6e706e')
  t.ball('Brushed cap',0,0,1.016,.16,.16,.094,'666862','Metal')
def plants(s,data,local):
 trees={int(i[1:]):loc(complex(*local(S.from_wkt(w)).coords[0])) for i,t,w,*_ in data if i.startswith('n') and t.get('natural')=='tree' and (3456757100<=int(i[1:])<=3456757111 or 8402788917<=int(i[1:])<=8402788936)}
 garden.plants(s,trees)
 for i,(x,y,a) in enumerate(garden.spires):
  garden.event_spire(s.child(x,y,polar(a)),1 if i else -1)
def basket(t):
 t.cylinder('Waste receptacle',0,0,.131,.551,.807,'3d3e3d',solid=True)
 for j in range(12):
  q=polar(j*pi/6)
  t.cylinder('Rib',*xy(.269*q),.21,.043,.68,'57564c')
 t.cylinder('Flared lid',0,0,.927,.631,.056,'343430')
 t.cylinder('Insert',0,0,.964,.308,.025,'161716')
def lawn(s,areas,fill):
 # Circular open-air platform and concentric curved back wall.
 g=transform(areas['a2852261288'][1],False)
 c=complex(*g.centroid.coords[0])
 t=s.child(*xy(c))
 t.cylinder('Stage rim',0,0,.115,11.554,.265,'96897b','Concrete',solid=True)
 t.cylinder('Bandstand deck',0,0,.356,11.347,.051,'bdad97','Concrete',solid=True)
 t.cylinder('Low step',0,0,.134,2*stage_radius,.109,'ac9e8b','Concrete',solid=True)
 for i in range(33):
  a=.225+2.678*i/33
  b=.225+2.678*(i+1)/33
  r=5.711
  t.ring('Stage wall',0,0,.153,r,.307,2.422,'9c8468','Brick',n=1,start=a,end=b,solid=True)
  t.ring('Crown',0,0,2.558,r,.395,.128,'d3cabc',n=1,start=a,end=b)
  t.ring('Hedge',0,0,.159,r+.785,1.125,1.451,'466137','Grass',n=1,start=a,end=b)
 # Moveable seats and low tables as seen in the west-lawn photos.
 for i,(x,y) in enumerate([(-36,-11.871),(-31.19,-9.853),(-39.12,-6.961),(-34.235,-3.094),(-31.557,1.619),(-35.67,5.612),(-29.735,8.271),(-36.664,11.478),(-32.64,15.816),(-34.451,19.282)]):
  t=s.child(x,y,polar(i*1.95+.44))
  garden.lounger(t,i%3==1)
  if i%2==0:
   t.cylinder('Occasional table',1.224,.137,.183,.644,.436,'746d62','Metal',solid=True)
   t.cylinder('Table rim',1.224,.137,.601,.735,.069,'b9b3a8','Metal')
   t.cylinder('Table top',1.224,.137,.665,.66,.021,'888480','Metal')
 for x,y in [(-43.596,1.434),(-36.41,-15.901),(20.741,-20.927),(32.371,-21.153),(35.511,2.461)]:basket(s.child(x,y))
def build(put,parts,fill,areas,data,local):
 s=Site(put,parts,O,U)
 layer=Overlay(s)
 paving(s,fill,areas[siteid][1],layer)
 plants(s,data,local)
 lawn(s,areas,fill)
 plaza_crossings.build(s,transform,data,local)
 layer.save('src/PlazaGround.luau')
 print('Knights Plaza',len(parts),'parts')
