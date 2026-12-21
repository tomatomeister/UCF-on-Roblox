"""Bedroom A detailing guided by UCF Housing's furnished Towers photo.
The raised botanical print is an original interpretation of the pale wall art.
"""
from math import tau,cos,sin

def bedroom(put,parts,detail,rich):
 # Door trim, floor transition and the fittings visible against the head wall.
 for x in (1.695,2.985):
  detail('Taupe casing',x,2.126,.06,.076,.042,2.296,'928471','Wood')
 detail('Casing head',2.34,2.129,2.356,1.374,.046,.087,'928471','Wood')
 detail('Floor transition',2.34,2.049,.085,1.211,.089,.019,'a39b8c','Metal')
 detail('Bedroom rocker plate',1.533,2.095,1.157,.094,.036,.148,'f7f4e9')
 detail('Bedroom rocker',1.533,2.121,1.197,.042,.02,.069,'dad6c9')
 detail('Red wall box',1.223,2.108,2.067,.139,.074,.167,'ab3028')
 detail('Indicator lens',1.223,2.154,2.116,.073,.031,.089,'eee3d3','Glass')
 detail('Bedside skirting',.087,3.14,.062,.037,2.119,.13,'827561')
 detail('Door strike',1.732,2.122,1.043,.024,.064,.149,'a39988','Metal')
 # Large neutral canvas on the side wall, facing the bed.
 detail('Botanical frame',.097,3.096,1.283,.05,1.23,.963,'c9bfae','Wood')
 detail('Linen print',.133,3.096,1.307,.024,1.185,.911,'e8e2d7')
 for k,(y,z,r) in enumerate(((2.853,1.735,.273),(3.374,1.948,.184))):
  for j in range(7):
   a=j*tau/7+.29*k
   detail('Petal',.152+.002*j,y+r*.73*cos(a),z+r*.73*sin(a)-r*.505,.018,r*1.07,r*1.01,('fbf6e8','e2ddcc','f6eedb','f2ebdf')[j%4])
   parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
  detail('Flower center',.182,y,z-r*.265,.023,r*.53,r*.53,'b69969')
  parts[-1]['Children']=[dict(ClassName='SpecialMesh',Properties=dict(MeshType='Sphere'))]
  if rich:
   for j in range(7):
    a=j*tau/7
    detail('Stamen',.198,y+.32*r*cos(a),z+.32*r*sin(a)-.01,.016,.021,.021,'846e50')
 # Match the brushed nickel lever on the opposite face of the open leaf.
 detail('Outer lever rose',2.953,3.164,1.06,.025,.119,.119,'a39988','Metal')
 for z in (.275,1.173,2.122):
  detail('Hinge',2.887,2.122,z,.036,.039,.098,'b1a997','Metal')

def bedding(det,rich):
 # White pillow covers with softer edges above the wooden head rail.
 for sign in (-1,1):
  x=sign*.324
  det('Pillow crown',x,-.816,1.039,.637,.162,.053,'fcf8ee')
  det('Pillow seam',x,-.723,1.038,.612,.018,.02,'ede9de')
  det('Sham welt',x,-.524,.76,.621,.024,.023,'f4f2eb')
 if rich:
  # A dark throw with paired light tassels over the headboard.
  for side in (-1,1):
   x=side*.438
   det('Knitted throw',x,-.943,1.131,.259,.152,.049,'6d6661','Fabric')
   for j in range(7):
    length=.064+.021*((j*3+1)%4)
    det('Throw fringe',x+(j-3)*.034,-.857,1.153-length,.021,.021,length,'e3dece' if j%2 else '888076')
