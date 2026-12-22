"""Site-specific Florida trees. The local place includes editable native geometry.
PlantForms stores unit-scale crown studies for optional, reusable game-time meshes.
All measured positions are in site metres. Tree forms and heights are artistic estimates.
"""
from random import Random
from math import pi,sin,cos,sqrt
from pathlib import Path
import json
import grades
from commons_geometry import Site,xy,polar

queue=[]
variants={'Oak':3,'Myrtle':2,'Fan':2,'Date':2,'Magnolia':2,'Cypress':2}

def spec(name):
 family=name[:-1];seed=list(variants).index(family)*100+int(name[-1])
 rng=Random(991+seed)
 parts=[]
 if family=='Cypress':
  # Tall tapering crowns. Keep the trunk visible through the lower shelves.
  for j,n in enumerate((5,6,5,4,3,1)):
   start=rng.uniform(0,2*pi)
   for i in range(n):
    d=polar(start+2*pi*(i+rng.uniform(-.16,.16))/n)
    x,y=xy(d*(.307,.318,.252,.175,.096,0)[j]*rng.uniform(.81,1.04))
    w=rng.uniform(.236,.355) if j<4 else (.257 if j==4 else .18)
    z=-.381+j*.155+rng.uniform(-.034,.034)
    parts.append([x,z,y,w,rng.uniform(.138,.218),w*rng.uniform(.77,1.06),rng.randint(1,6)])
  parts.append([0,.07,0,.372,.724,.389,2])
 elif family in ('Oak','Myrtle','Magnolia'):
  # The crowns are wider below the apex. Separate overlapping masses allow light
  # through interstices while the lower branches are exposed from below.
  for level,n in enumerate([11,9,7,5,2] if family=='Oak' else [8,8,7,5,2]):
   turn=rng.uniform(0,pi*2)
   for i in range(n):
    a=turn+2*pi*(i+rng.uniform(-.23,.23))/n
    r=[.363,.336,.25,.173,.083][level]*rng.uniform(.84,1.05)
    if family=='Magnolia':r*=1-.071*level
    x,y=xy(r*polar(a))
    dx=rng.uniform(.22,.337)
    dy=dx*rng.uniform(.76,1.16)
    dz=rng.uniform(.242,.414) if family=='Oak' else rng.uniform(.285,.423)
    z=[-.243,-.085,.051,.179,.319][level]+rng.uniform(-.079,.073)
    z=max(-.5+dz/2,min(.5-dz/2,z))
    x=max(-.51+dx/2,min(.51-dx/2,x));y=max(-.51+dy/2,min(.51-dy/2,y))
    parts.append([x,z,-y,dx,dz,dy,rng.randrange(1,7)])
  parts.append([0,0,0,.593,.623,.649,1])
 else:
  # Horizontal azimuth, extent, rise above the heart, tip height, width and color.
  for tier,n in enumerate([9,9,7,6,4] if family=='Fan' else [8,9,8,6,4]):
   offset=rng.random()*pi*2
   for i in range(n):
    a=offset+(i+rng.uniform(-.15,.15))*pi*2/n
    length=[.426,.485,.435,.311,.17][tier]*rng.uniform(.88,1.038)
    tip=[-.423,-.198,.118,.337,.468][tier]+rng.uniform(-.043,.043)
    rise=[.06,.174,.309,.458,.571][tier]*rng.uniform(.9,1.05)
    w=rng.uniform(.156,.226) if family=='Fan' else rng.uniform(.095,.155)
    parts.append([a,length,rise,tip,w,rng.randint(1,3)+(0 if tier<1 else 2)])
 return [[round(v,5) for v in p] for p in parts]

forms={f+str(i+1):spec(f+str(i+1)) for f,n in variants.items() for i in range(n)}
forms.update(Rush1=[],Rush2=[])
for variant in range(1,4):
 # Four perimeter foliage groups interrupted by a taller center tuft.
 rng=Random(91343+variant)
 groups=[[0,.115,0,.68,.823,.684,5]]
 for i in range(4):
  a=pi*.5*i+rng.uniform(-.29,.29)
  groups.append([.244*cos(a),rng.uniform(-.128,.059),.244*sin(a),rng.uniform(.422,.581),rng.uniform(.533,.698),rng.uniform(.494,.612),rng.randrange(1,6)])
 forms['Holly'+str(variant)]=groups
leaves={'Oak':['304b26','405b31','536a35','39532a','475d29','526235'],
 'Cypress':['324b32','365136','4b653a','516e3c','5f793d','6a8746'],
 'Holly':['384728','57662d','4e622b','687339','547425','618042'],
 'Rush':['545832','647045','7e8243','939054','b29c61','ddc990'],
 'Magnolia':['243f29','344c29','3d5838','3c572a','405d38','445726'],
 'Myrtle':['3d592a','5d6a31','5d7436','556433','698034','455929'],
 'Fan':['646335','55663c','415b32','53693c','708044','788847'],
 'Date':['606134','6b7941','587342','405b3b','45683b','577441']}

def plant(site,x,y,height,span,kind='Oak',seed=1,angle=0):
 assert kind in variants and 1.5<height<31 and 1<span<25
 name=kind+str(1+seed%variants[kind])
 queue.append((site.loc(x,y),site.u*polar(angle+seed*2.39996323),height,span,name,seed))

def tree(s,h,w,name,seed):
 family=name[:-1];rng=Random(671991+seed);foliage=leaves[family]
 palm=family in ('Date','Fan')
 depth=w*rng.uniform(.89,1.084)
 dz=min(h*.59,w*(.62 if family=='Date' else .744)) if palm else h*{'Oak':.58,'Myrtle':.61,'Magnolia':.68,'Cypress':.642}[family]
 lower=h-dz
 center=h-.5*dz
 def point(u,z):return (*xy(u),z)
 if palm:
  r=min(.303,h*.038)*(1.16 if family=='Date' else .87)
  shaft=center-.061*dz
  s.cylinder('Palm trunk',0,0,-.08,r*2,shaft+.092,'80705b','Wood',solid=True)
  s.cylinder('Palm heel',0,0,-.022,r*2.41,.493,'756451','Wood')
  for j in range(round(shaft/.41)):
   s.cylinder('Growth scar',0,0,.28+.41*j,r*2.063,.043,'645845' if j%3 else '9e8968','Wood')
  for j in range(19):
   u=polar(j*2.39996)
   z=shaft-(j/19)*min(.96,h*.161)
   s.rod('Old leaf base',point(u*r*.72,z-.24),point(u*r*(1.47-j*.017),z+.151),.115,'685638' if j%3 else '887351','Wood',False,width=r*.82)
  s.ball('Palm heart',0,0,shaft,r*3.34,r*3.79,r*5.14,'786234','Wood')
 elif family=='Cypress':
  # Fluted base, a mostly straight leader and short ascending limbs.
  bark='716154'
  r=min(.365,h*.0196)
  s.cylinder('Cypress trunk',0,0,-.083,r*2,h*.59,bark,'Wood',solid=True)
  s.cylinder('Cypress leader',0,0,h*.56,r*1.27,h*.366,'827568','Wood')
  for j in range(7):
   v=polar(2*pi*j/7+rng.uniform(-.13,.13))
   level=rng.uniform(1.05,1.83)
   toe=v*r*(2.65+.45*sin(j*4+seed))
   middle=v*r*1.257
   s.rod('Cypress spreading root',point(toe,-.128),point(middle,level*.335),r*.827,'736353','Wood',overlap=.085)
   s.rod('Cypress buttress',point(middle,level*.297),point(v*r*.701,level),r*.571,'7c6b5a','Wood')
   p=v*rng.uniform(.81,1.83)
   if j%2:
    s.ball('Cypress knee',*xy(p),.108,.217,.267,rng.uniform(.46,.78),'68574a','Wood')
  for j in range(10):
   v=polar(2.407*j+seed)
   level=.385+j*.039
   end=v*(.342-j*.013)*w
   elbow=end*.431
   s.rod('Cypress bough',point(0j,h*level),point(elbow,h*(level+.067)),r*.467,bark,'Wood')
   s.rod('Cypress branch',point(elbow,h*(level+.067)),point(end,h*(level+.114)),r*.305,'817466','Wood')
 else:
  m=family=='Myrtle'
  thick=min(.89,h*.075)
  shade='9c8671' if m else '665949'
  offset=polar(seed*.75)*h*rng.uniform(.019,.048)
  base=0j if m else offset*.59
  split=h*(.087 if m else .302)
  s.rod('Trunk',point(0j,-.079),point(base,split+.055),thick,shade,'Wood',solid=True)
  for i in range(6):
   u=polar((i+rng.random()*.24)*pi/3)
   s.rod('Root flare',point(u*thick*rng.uniform(.651,1.04),.053),point(u*.24*thick,.365+rng.random()*.346),thick*.395,shade,'Wood')
  for j in range(6 if not m else 5):
   a=j*2.39996+rng.random()*.47
   u=polar(a)
   k=offset+u*rng.uniform(.075,.139)*w
   end=u*rng.uniform(.265,.36)*w+offset*.62
   z=h*rng.uniform(.372,.484)
   tip=lower+dz*rng.uniform(.29,.527)
   thick1=thick*rng.uniform(.357,.566)
   s.rod('Bark',point(base*.93,split*.834),point(k,z),thick1,shade,'Wood',overlap=thick*.435)
   s.rod('Lateral limb',point(k,z),point(end,tip),thick1*.69,shade,'Wood',overlap=.078)
   branch=(k+end)*.5
   for side in [-1,1]:
    end2=branch+u*complex(.076,side*.099)*w
    high=lower+dz*rng.uniform(.397,.559)
    s.rod('Twig',point(branch,(z+tip)*.5),point(end2,high),max(.044,thick1*.289),shade,'Wood')
    s.rod('Twig',point((end2+branch)*.5,high*.5+(z+tip)*.25),point(end2-u*.128*w,high+.035*h),max(.025,thick1*.16),shade,'Wood')
 anchor=s.box('Crown '+name,0,0,lower,w,depth,dz,'ffffff','SmoothPlastic',Transparency=1,CastShadow=False)
 start=len(s.parts)
 for row in forms[name]:
  if palm:
   a,d,rise,tip,width,idx=row
   u=polar(a)
   end=complex(u.real*w,u.imag*depth)*d
   mid=end*(.58 if family=='Fan' else .51)
   high=center+dz*(.458*rise+.29*tip)
   top=center+dz*tip
   s.rod('Frond stem',(0,0,center-.061*dz),point(mid,high),.063,'6c7239','Wood')
   if family=='Fan':
    for side in (-1,0,1):
     v=end+1j*u*width*w*side*.292
     s.rod('Sabal fan',point(mid,high),point(v,top+.122*side),.084,foliage[idx-1],'LeafyGrass',False,width=width*w*.345)
   else:
    s.rod('Date frond',point(end*.047,center-.043*dz),point(mid,high),.107,foliage[idx-1],'LeafyGrass',False,width=width*w*.677)
    s.rod('Date frond',point(mid,high),point(end,top),.092,foliage[idx-1],'LeafyGrass',False,width=width*w*.714)
  else:
   x,z,y,dx,dh,dy,idx=row
   s.ball('Foliage',x*w,-y*depth,center+z*dz,dx*w,dy*depth,dh*dz,foliage[idx-1],'LeafyGrass')
 # The fallback leaves remain present when the runtime mesh API is unavailable.
 anchor['Children']=s.parts[start:]
 del s.parts[start:]

def emit(put,parts):
 assert not parts
 for pos,axis,h,w,name,seed in queue:
  # Use the grade at the root throughout. Branches may span a terrain tile boundary.
  def fixed(label,q,z,*args,**kw):
   put(label,q,z+grades.z(pos)-grades.z(q),*args,**kw)
  tree(Site(fixed,parts,pos,axis),h,w,name,seed)
 compact=lambda x:json.dumps(x,separators=(',',':')).replace('[','{').replace(']','}')
 text='-- Generated by florida.py. Unit canopy shapes, independent of world coordinates.\nreturn {\n'
 for name,model in forms.items():
  text+=f' {name}={{palette={compact(leaves[name[:-1]])},volumes={compact(model)}}},\n'
 Path('src/PlantForms.luau').write_text(text+'}\n')
 print('Site trees',len(queue))
 queue.clear()
