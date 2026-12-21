"""Tower III, Mensa Lane and courtyard elevations.

Local x runs between the two side wings. Local +y runs from the entrance
back toward East Plaza. The massing keeps the mapped polygon throughout.
Visual proportions, regular floor pitch and color selections are estimates.
"""
from math import pi,ceil,cos,sin
from random import Random
import shapely as S
from shapely.affinity import affine_transform
from commons_geometry import Site,xy,polar
from residence import O,U,location

end_y=-28.394
storey=3.7
high=7*storey
low=5*storey
base='4d4947'
render='cb927c'
ivory='f3eee2'
pale='e5d5a7'
taupe='857b70'
coral='dba07d'
seam='9f7665'
aluminum='393532'
green='469886'
under='357767'
linen='d6d7c6'
def transform(g,out=True):
 v,t=(U,O) if out else (U.conjugate(),-O/U)
 return affine_transform(g,[v.real,-v.imag,v.imag,v.real,t.real,t.imag])
def loc(v):return (v-O)/U
def upper(g):
 # The street retail footprint projects well beyond the upper floors.
 # Let the slight skew of the south wing continue all the way to its tip.
 boundary=S.Polygon([(-44.05,-55),(46,-55),(46,26.60),(-42.60,26.60),(-42.60,9.06),(-44.05,9.06)])
 return g.intersection(transform(boundary))
def floor(g,f):
 if f==1:return g
 h=upper(g)
 if f<5:return h
 return h.difference(transform(S.box(-58,-57,58,end_y)))

def roof(put,parts,fill,g):
 t=Site(put,parts,O,U)
 shape=transform(g,False)
 tips=shape.intersection(S.box(-58,-57,58,end_y))
 main=shape.difference(tips)
 assert len(S.get_parts(tips))==2 and 430<tips.area<538
 fill(transform(main),high,.216,'e3e1db','Concrete',.066)
 fill(transform(tips),low,.216,'dad7d0','Concrete',.045)
 for piece in S.get_parts(tips):
  v=piece.intersection(S.LineString([(-50,end_y),(50,end_y)]))
  # Project the full two-storey shoulder down to the lower roof surface.
  x,y,X,Y=v.bounds
  assert 14.4<X-x<17.15 and abs(Y-y)<.001
  mid=(x+X)*.5
  z=low-.12
  t.box('Wing step',mid,end_y,z,X-x+.16,.329,high-z+.129,'c3b9a6',solid=True)
  for j in (1,2):
   t.box('Step coping',mid,end_y-.04,low+j*storey-.11,X-x+.26,.409,.211,ivory)
  for k in range(1,5):
   t.box('Shoulder reveal',x+(X-x)*k/5,end_y-.178,low,.021,.036,high-low-.096,'af9e89')
  side=1 if mid>0 else -1
  xpost=mid+side*((X-x)*.5-1.93)
  p=t.child(xpost,end_y-.325)
  p.box('Stair projection',0,0,low,3.783,1.067,high-low+1.179,coral)
  p.box('Inset',0,-.545,low,.984,.057,high-low+1.074,ivory)
  p.box('Tall coping',0,0,high+1.037,4.06,1.366,.257,ivory)
  p.box('Stair roof',0,1.731,high,3.783,3.18,1.205,'ccbba6')
  p.box('Stair roof lip',0,1.748,high+1.151,4.111,3.37,.162,'f4f0e5')
  for k in (-1,1):
   p.box('Roof bracket',k*1.661,-1.461,high+.668,.174,2.027,.199,green,'Metal')
  for j in range(7):
   p.box('Stair shade blade',0,-.594-j*.31,high+.861,3.821,.098,.154,green,'Metal')
  for y0 in [-31.6,-35.9,-40.15]:
   t.box('Roof seam',mid,y0,low+.004,X-x-.43,.036,.015,'b3b1a9','Concrete')
  for off in (-3.137,3.078):
   p=t.child(mid+off,-30.351)
   p.cylinder('Vent boot',0,0,low,.436,.203,'777b78')
   p.cylinder('Vent shaft',0,0,low+.19,.193,.418,'cbd0cc')
   p.cylinder('Vent cap',0,0,low+.607,.287,.064,'9d9f99')
 return transform(main)

def cap(t):
 # Raised, green hipped crown at the lobby bay. A stepped deck below the
 # four ridges leaves a daylight reveal around the penthouse walls.
 t=t.child(.206,5.213)
 t.box('Cap house',0,0,high-.046,10.73,10.807,1.444,'847765')
 t.box('Green eave',0,0,high+1.31,11.54,11.704,.346,under,'Metal')
 t.box('Roof edge',0,0,high+1.573,11.69,11.754,.153,'7cb7a1','Metal')
 for a in range(4):
  p=t.child(0,0,polar(a*pi/2))
  for j in range(36):
   x=(j-17.5)*.32
   run=5.81-abs(x)
   p.rod('Crown sheet',(x,-5.812,high+1.689),(x,-abs(x),high+1.689+run*.344),
    .114,'5ba493' if j%3 else '58a08f','Metal',round=False,width=.342,overlap=.169)
   if j%2==1:
    p.rod('Standing seam',(x,-5.789,high+1.761),(x,-abs(x),high+1.756+run*.344),.032,'377d71')
  p.rod('Hip ridge',(-5.812,-5.812,high+1.718),(0,0,high+3.725),.214,'4c9380')
 t.cylinder('Ridge pin',0,0,high+3.659,.311,.122,'589d8b')

def shade(q,x,z,w=2.26):
 # A ribbed metal hood projects down and away from each window header.
 p=q.child(x,0,1,z)
 def edge(x1,x2,y1,y2,z1,z2,d,c,w):
  p.rod('Shade profile',(x1,y1,z1),(x2,y2,z2),d,c,'Metal',round=False,width=w)
 edge(0,0,-.323,-1.497,.171,-1.001,.084,green,w)
 for j in range(round(w/.154)+1):
  dx=(j/round(w/.154)-.5)*(w-.099)
  edge(dx,dx,-.334,-1.519,.229,-.942,.027,'69b19e',.026)
 p.box('Awning drip',0,-1.493,-1.067,w+.057,.083,.127,under,'Metal')
 for k in (-1,1):
  dx=(w*.5-.083)*k
  edge(dx,dx,-.335,-1.498,.121,-1.053,.068,under,.071)
  edge(dx,dx,-.351,-1.415,-1.389,-1.023,.068,under,.078)
  p.box('Shade cleat',dx,-.34,-1.408,.106,.119,1.575,under,'Metal')

def guard(t,x,z,w):
 q=t.child(x,0,1,z)
 for h in [.107,.731]:
  q.box('Juliet rail',0,-.553,h,w,.079,.077,green,'Metal')
 n=round(w/.168)
 for i in range(n+1):
  q.box('Juliet baluster',(w-.053)*(i/n-.5),-.55,.132,.045,.051,.655,green,'Metal')
 for k in [-1,1]:
  for h in [.101,.701]:
   q.box('Juliet return',k*(w*.5-.04),-.43,h,.065,.343,.063,under,'Metal')

def window(t,x,h,w,H,split=False,level=0,close=False):
 # Set dark window bars inside the warm white reveal. Upper panels can
 # have drawn blinds. These shell windows do not open onto model suites.
 q=t.child(x,0,1,h)
 q.box('Window gasket',0,-.273,-.084,w+.166,.096,H+.162,'837e73','Metal',CastShadow=False)
 q.box('Recessed sash',0,-.337,-.012,w+.029,.083,H+.046,'383838','Metal',CastShadow=False)
 tint=['474949','394147','333d44','626869','30383c','818689','4e5659','555d5c'][level%8]
 if close:tint=['c5c6b9','afbbb8','a6aaa4','7e8b90'][level%4]
 q.box('Window glass',0,-.392,.043,w-.11,.032,H-.094,tint,'SmoothPlastic',Reflectance=.097,CastShadow=False)
 if split:
  q.box('Window meeting rail',0,-.424,.023,.058,.063,H-.053,'2e3030','Metal',CastShadow=False)
 if close:
  n=round(w/.14)
  for j in range(1,n):
   q.box('Blind fold',(w-.162)*(j/n-.5),-.414,.073,.019,.018,H-.162,'828783','SmoothPlastic',CastShadow=False)
 q.box('Window sill',0,-.385,-.102,w+.129,.215,.08,'c3beb2','Concrete',CastShadow=False)

def pin(t,x,z):
 t.box('Stucco cap',x,-.247,z,.144,.088,.079,'c3aa8e','Concrete',CastShadow=False)
 t.box('Slot',x,-.277,z-.026,.137,.061,.026,'856b5c','Concrete',CastShadow=False)

def baseband(t,w,joints=True):
 t.box('Graphite plinth',0,-.157,.048,w+.006,.079,3.592,base)
 t.box('Plinth joint',0,-.213,3.584,w+.008,.037,.084,'423c39')
 t.box('Horizontal cut',0,-.202,2.742,w,.021,.027,'342e2d')
 if joints:
  n=round(w/2.452)
  for i in range(1,n):
   t.box('Panel joint',(i/n-.5)*w,-.203,.151,.021,.022,2.573,'352e2e')
def bands(t,w,floors):
 z=floors*storey
 t.box('Crown ledge',0,-.091,z-.153,w+.284,.661,.316,ivory)
 t.box('Drip trim',0,-.132,z+.127,w+.347,.695,.082,'d8d0bf')
 t.box('Shadow course',0,-.147,z-.224,w+.25,.424,.062,'907d68')
 t.box('Through band',0,-.237,z-storey+.093,w+.171,.357,.171,ivory)
 t.box('Horizontal reveal',0,-.224,z-storey+.008,w+.134,.229,.086,'b7a48c')
def seal(t):
 # The placard and numerals mark the Mensa Lane frontage of building 132.
 t.box('Address backing',0,-.321,4.239,.971,.089,.411,'212426','Metal')
 t.label('Residence street number','4167',0,-.38,4.293,.847,.28,'faf5e5','GothamBold','Back')
 for tag,h,w in [('TOWER',3.986,.898),('III',3.718,.482),('132',3.398,.68)]:
  t.label('Wing ID',tag,-6.979,-.317,h,w,.289 if tag!='TOWER' else .23,'292728' if tag!='132' else ivory,'GothamBold','Back')

def endcap(t,w,north):
 # Only the outer two vertical bands have windows. The center of the north
 # end is a solid ornamental panel, including behind the middle guard.
 baseband(t,w)
 t.box('Five storey end',0,-.153,3.636,w,.071,low-3.636,render)
 for k in [-1,1]:
  x=w*.29*k
  window(t,x,1.206,1.237,1.469,level=k+8,close=True)
  t.box('Ground sash relief',x,-.218,.385,1.498,.044,.723,'483f39')
  t.box('Cast square',x*.5,-.218,15.887,.928,.061,1.193,ivory)
  t.box('Bay joint',x*.5,-.196,3.684,.021,.021,12.162,'b47c68')
  for j in range(4):pin(t,x*.5,6.268+j*3.685)
 for j in range(4):
  z=(j+1)*storey
  t.box('Cast joint',0,-.194,z+.623,w,.024,.019,'bd876e',CastShadow=False)
 for k in [-1,0,1]:
  x=w*.29*k
  t.box('White vertical',x,-.243,3.636,1.932,.077,13.921,ivory)
  for j in [1,2,3,4]:
   z=j*storey
   t.box('Recess field',x,-.293,z+.163,1.386,.032,1.071,'c88a71' if j<4 else 'c08a72')
   if k:
    window(t,x,z+1.358,1.29,1.726,level=(j+k)%3,close=True)
   else:
    t.box('Blind recess',x,-.302,z+1.28,1.369,.042,1.872,'e8e2d6')
  shade(t,x,10.251,2.132)
  guard(t,x,15.841,1.682)
 bands(t,w,5)
 if north:seal(t)

def crown_motif(p,x,w,z,shape):
 # Taper three warm inset diamonds under the parapet on the Mensa facade.
 if shape:
  for k in range(13):
   u=(k+.5)/13
   h=.053+.402*(1-abs(u-.5)*2)
   for sign in (-1,1):
    v=(u-.5)*(w-.76)
    p.box('Gable relief',x+v,-.312,z+(.579-h if sign<0 else .592),(w-.76)/13+.004,.042,h,'e7c48b' if (u<.5)==(sign<0) else 'bf815e')
 else:
  p.box('Head panel',x,-.286,z+.329,w-.93,.052,.583,ivory)

def pair_bay(t,x,w,kind,rows,seed,ground=True):
 # Vertical white stucco trim is continuous through the intermediate floors.
 # The opening rhythm alternates paired singles and wider divided windows.
 rng=Random(3197+seed)
 theme=kind in ('peach','cream','end')
 field={'peach':taupe,'cream':pale,'end':render,'brown':'846f64','stair':'736a61','apricot':'d2a280'}[kind]
 sub={'peach':coral,'cream':pale,'end':render,'apricot':'e6d7bb'}.get(kind,'e2dbd2')
 t.box('Stucco field',x,-.164,3.636,w+.003,.062,storey*(rows-1)+.064,field)
 dark=kind in ('brown','stair')
 pair=theme and seed%3!=1
 span=min(3.086 if pair else 2.511,w-.622)
 pane=(span-.742)*.5 if pair else span-.487
 if theme:
  t.box('Full height reveal',x,-.224,3.646,span,.051,storey*(rows-1)-.252,ivory)
 elif kind=='apricot':
  t.box('Full height reveal',x,-.23,3.647,span,.073,storey*(rows-1)-.409,ivory)
 for f in range(rows):
  h=f*storey
  if not f and not ground:continue
  if f:
   t.box('Cast joint',x,-.198,h+.676,w,.021,.021,'c4b7a0' if kind=='cream' else '9d8274',CastShadow=False)
   if dark:
    t.box('Stair apron',x,-.244,h+.023,span+.007,.077,1.302,'eee9df')
   if kind=='peach' and f==rows-1:
    crown_motif(t,x,span,h+.074,True)
   if not dark and f<rows-1:
    t.box('Spandrel',x,-.264,h+3.113,span-.413,.027,1.471,sub)
   if kind=='peach' and f==1:
    t.box('Apron field',x,-.27,h+.098,span-.425,.025,.864,sub)
   if f>1 and seed%3==0:pin(t,x-w*.5+.266,h+2.93)
  if pair:
   for side in [-1,1]:
    window(t,x+side*(.13+pane*.5),h+1.111,pane,1.671,False,rng.randrange(8),f in (0,2,3) and seed%4==0)
  else:
   window(t,x,h+1.114,span if dark else pane,1.649,True,rng.randrange(4),False)
 if kind=='end' and seed%3!=0:
  guard(t,x,(rows-1)*storey+.871,span-.042)
 if kind=='end' and seed%3!=2:shade(t,x,9.989,min(2.739,span+.134))

def inner_side(t,w,rows,side):
 baseband(t,w)
 n=max(3,round(w/4.37))
 step=w/n
 for j in range(n):
  rank=j if side>0 else n-1-j
  # The tower returns are oriented in opposite directions. Rank zero is
  # always the end nearest the entrance gallery.
  kind='end' if rows==5 else 'cream' if rank<3 else 'brown' if rank==3 else 'peach' if rank<6 else 'apricot'
  x=(j+.5-n/2)*step
  pair_bay(t,x,step,kind,rows,rank+12*side)
  if kind=='peach' and rank==4:
   t.box('Raised bay',x,-.093,high,step+.055,.308,.95,taupe)
   t.box('Raised band',x,-.114,high+.873,step+.542,.722,.177,ivory)
   guard(t,x,22.98,2.881)
  if rows==7 and rank<3:shade(t,x,6.831,min(2.933,step-.788))
 bands(t,w,rows)

def mensa(t,w):
 assert 43.4<w<46.4,w
 baseband(t,w)
 # Two groups of three, a stair-window strip and a tall narrow end strip.
 widths=[.119,.107,.122,.119,.112,.124,.109,.188]
 start=-w*.5
 for i,delta in enumerate(widths):
  width=w*delta
  x=start+.5*width
  if i<=5:
   pair_bay(t,x,width,'peach' if i<3 else 'cream',7,i)
  elif i==6:
   pair_bay(t,x,width,'stair',7,16,False)
   t.box('High stair bay',x,-.171,high,width,.331,1.268,'837b73')
   t.box('Stair coping',x,-.279,high+1.11,width+.333,.658,.228,'eae6d9')
   for v in [-1,1]:
    t.box('Service panel',x+.713*v,-.239,.162,1.414,.227,2.686,'373432','Metal')
    t.box('Panel handle',x+.29*v,-.423,1.116,.054,.125,.237,'9d968d','Metal')
  else:
   t.box('End field',x,-.178,3.635,width,.046,22.266,render)
   t.box('End trim',x-.622,-.226,3.659,1.519,.058,22.131,ivory)
   for k in range(1,7):
    window(t,x-.622,k*storey+1.114,1.131,1.676,level=k,close=True)
    t.box('Apron infill',x-.622,-.267,k*storey+.066,1.174,.029,.855,render)
    pin(t,x-2.28,k*storey+2.642)
  start+=width
 bands(t,w,7)
 t.box('Bay crown',-w*.326,-.278,high+.144,w*.348,.412,.457,taupe)
 t.box('Crown ledge',-w*.326,-.197,high+.551,w*.348+.214,.584,.169,ivory)

def side_portal(t,x):
 # The two mapped entrances lead to the side halls. Hardware stays clear of
 # the wall opening and the two-and-a-half-metre sliding leaf.
 q=t.child(x,0)
 for k in (-1,1):
  q.box('Wall return trim',k*1.338,-.183,.133,.154,.212,2.896,'b8aba0')
  q.box('Side light',k*1.571,-.31,2.281,.122,.178,.483,'f2e5c0','SmoothPlastic')
  for h in [2.242,2.751]:
   q.box('End cap',k*1.571,-.31,h,.147,.204,.037,'443c39','Metal')
  q.rod('Cantilever',(k*1.626,-.175,4.232),(k*1.626,-1.914,3.268),.046,under)
 q.box('Shade canopy',0,-1.131,3.165,3.817,2.137,.094,green,'Metal')
 for i in range(15):
  q.box('Standing seam',(i-7)*.253,-1.166,3.249,.022,2.079,.039,'77b49d','Metal')
 q.box('Awning drip',0,-2.151,3.073,3.871,.138,.176,under,'Metal')
 q.box('Door head',0,-.211,3.027,2.753,.166,.098,'463e39','Metal')

def outside(t,w,rows,north,door):
 # The outside elevations are less visible in the courtyard reference.
 # Set out the windows on the entire uninterrupted length of each facade.
 n=max(3,round(w/4.59))
 pitch=w/n
 for i in range(n):
  x=(i+.5-n*.5)*pitch
  rank=i if north else n-1-i
  stair=door is not None and abs(x-door)<=pitch*.5
  kind='end' if rows==5 else 'stair' if stair else 'peach' if rank in (3,4,5) else 'cream' if rank<=2 else 'apricot'
  pair_bay(t,x,pitch,kind,rows,rank+67,door is None or abs(x-door)>3.25)
  if stair:
   t.box('Wing crown',x,-.147,high,pitch,.329,1.213,taupe)
   t.box('Crown edge',x,-.215,high+1.107,pitch+.421,.677,.236,ivory)
  if rows==7 and kind=='cream':
   guard(t,x,23.044,2.445)
   shade(t,x,10.176,2.823)
 bands(t,w,rows)

def edge(put,parts,a,b,g,holes):
 mid=loc((a+b)*.5)
 if not (25<abs(mid.real)<44 and mid.imag<21.87):return False
 A,B=loc(a),loc(b)
 if min(A.imag,B.imag)<end_y-.04 and max(A.imag,B.imag)>end_y+.04:
  m=a+(b-a)*(end_y-A.imag)/(B.imag-A.imag)
  left=edge(put,parts,a,m,g,holes)
  right=edge(put,parts,m,b,g,holes)
  assert left and right
  return True
 w=abs(a-b);p=(a+b)*.5
 u=(b-a)/w
 if not g.covers(S.Point(*xy(p+u*.52j))):u=-u
 assert g.covers(S.Point(*xy(p+u*.24j))),mid
 t=Site(put,parts,p,u)
 north=mid.real>0
 rows=5 if mid.imag<end_y else 7
 line=S.LineString([xy(a),xy(b)])
 cut=holes.intersection(line)
 entry=not cut.is_empty
 z0=3.03 if entry else 0
 t.box('Wing exterior',0,0,z0,w+.054,.28,storey*rows-z0,'d8bd99',solid=True)
 door=None
 if entry:
  assert cut.length>2.32 and cut.length<2.51,(mid,cut.length)
  door=((complex(*cut.centroid.coords[0])-p)/u).real
  for part in S.get_parts(line.difference(holes)):
   width=part.length
   if width<.03:continue
   ct=((complex(*part.centroid.coords[0])-p)/u).real
   t.box('Entry wall',ct,0,0,width,.28,z0,'685b50',solid=True)
   baseband(t.child(ct,0),width)
  t.box('Plinth head',door,-.158,3.03,cut.length+.013,.081,.617,base)
  side_portal(t,door)
 if mid.imag< -42.4 and w>13:
  assert not entry and rows==5
  endcap(t,w,north)
 elif abs(mid.real)<30:
  assert not entry
  inner_side(t,w,rows,1 if north else -1)
 elif north and w>43.4:
  assert not entry
  mensa(t,w)
 elif w>7:
  if not entry:baseband(t,w)
  outside(t,w,rows,north,door)
 else:
  if not entry:baseband(t,w,False)
  if w>3.5:
   pair_bay(t,0,w,'stair',7,39,False)
   t.box('Stair crown',0,-.114,high,w,.377,1.201,render)
   t.box('Stair coping',0,-.184,high+1.115,w+.361,.609,.204,ivory)
  else:t.box('Stair return',0,-.151,3.634,w+.093,.093,high-3.565,coral)
  bands(t,w,rows)
 return True

def court_field(put,parts,a,b):
 # A warm cream render changes to apricot on floors two and three.
 # Follow each of the five *open* model-suite windows exactly so the
 # outside treatment never blanks an actual opening from inside.
 p=(a+b)*.5;w=abs(a-b);u=(b-a)/w
 if (u/U).real<0:u=-u
 t=Site(put,parts,p,u)
 adj=-1 if loc(p).real>0 else 1
 t.box('Lobby wall',0,0,0,w+.041,.26,3.7,base,solid=True)
 baseband(t,w)
 for x in [-7.44,-4.522,-1.169,1.561,5.691,7.541]:
  window(t,x,1.112,1.183 if x>0 else 1.248,1.583,False,round(x*8),True)
 windows=[(-6.21,1.33),(-2.82,1.043),(0,2.21),(2.82,1.043),(6.21,1.33)]
 for f in range(1,7):
  z=f*storey
  paint='dd9e72' if f<3 else 'e9d6a5'
  t.box('Warm lower field',0,-.129,z-.05,16.105,.033,.869,paint)
  t.box('Warm upper field',0,-.129,z+2.681,16.105,.033,.987,paint)
  prev=-8.056
  for x,span in windows:
   a0=x-span*.5-.048
   t.box('Suite pier',(a0+prev)*.5,-.13,z+.81,a0-prev,.04,1.88,paint)
   prev=x+span*.5+.048
   for d in (-1,1):
    t.box('Window return',x+d*(.5*span+.044),-.154,z+.829,.066,.078,1.801,'bc9f7e' if f<3 else 'c7b896')
   t.box('Head shadow',x,-.151,z+2.596,span+.141,.041,.053,'716353','Metal')
  t.box('Suite pier',(prev+8.062)*.5,-.13,z+.81,8.062-prev,.04,1.88,paint)
  for x in [-4.611,4.611]:
   t.box('Vertical joint',x,-.151,z+.26,.019,.021,3.255,'c08a64' if f<3 else 'd8c795')
   pin(t,x,z+2.618)
  for side in (-1,1):
   end=w*.5-8;xc=side*(8+end*.5)
   t.box('Return',xc,0,z-.058,end+.035,.265,storey+.058,paint,solid=True)
   if side!=adj:
    window(t,xc,z+1.04,1.112,1.642,False,f-1)
   else:
    t.box('Tower cheek',xc,-.18,z-.052,end,.128,storey+.057,taupe)
    t.box('White vertical',xc,-.255,z-.051,end-.279,.074,storey+.054,ivory)
    t.box('Apron',xc,-.302,z+.087,end-.584,.047,.821,'c28669' if f!=6 else taupe)
    for k in [-1,1]:window(t,xc+k*(end-.385)*.246,z+1.09,(end-.766)*.5,1.698,False,f+k)
    if f==1:shade(t,xc,z+2.986,end+.08)
    if f==6:guard(t,xc,z+.832,end-.371)
 bands(t,w,7)
 t.box('Field shelf',0,-.144,11.091,w,.198,.077,'d3c19f')

def shifted_equipment(g):
 # Keep air handlers outside the lobby penthouse and the two stair towers.
 clear=S.union_all([S.box(-6.08,-1.024,6.18,11.364),
     S.box(-44.256,-30.81,-37.73,-24.493),S.box(36.837,-30.81,43.231,-24.493)])
 return g.difference(transform(clear))
