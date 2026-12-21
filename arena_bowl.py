"""Basketball seating geometry and projected section envelopes.

Section order follows the venue map. The 2023-24 ticket chart and UCF
Athletics' description place the new courtside club under sections 101-103.
The published capacities constrain the distribution, not the position of any
particular seat. Gangways, pitches and riser heights remain estimates.
"""
from math import sqrt,pi,floor
from collections import Counter,defaultdict
from dataclasses import dataclass
from commons_geometry import xy,polar
import arena_shell
ft=.3048
floor_z=.149
A=85*ft/2
B=124*ft/2
edge=4.934
slope=sqrt(2)-1
# Fitted using the 112-foot floor, east return and front glass wall corners
# from the 2022-23 courtside visitor diagram. Rotation is from the roof bays.
offset=4.596094545454548+12.146681818181813j
def site(put,parts):
 return arena_shell.site(put,parts).child(*xy(offset))
def perimeter(t):
 x=A-edge+slope*t;y=B-edge+slope*t
 a=A+t;b=B+t
 return [-x-1j*b,x-1j*b,a-1j*y,a+1j*y,x+1j*b,-x+1j*b,-a+1j*y,-a-1j*y]
def face(i,t):
 pts=perimeter(t)
 a,b=pts[i],pts[(i+1)%8]
 return (a+b)*.5,(b-a)/abs(b-a),abs(b-a)
def basis(s,i,t):
 c,u,w=face(i,t)
 return s.child(*xy(c),u),w
lower=[(103,102,101),(118,),(118,117,116,115,114,113),(112,),(111,110,109),(108,),(107,106,105),(104,)]
upper={0:(203,202,201),5:(212,211),6:(210,209,208,207,206),7:(205,204)}
steps=24
depth=.726
height=.28
top=steps*depth
level=floor_z+steps*height
landing=2.591
rim=top+landing
extra=.819
rise=.374
upper_start=level+.28
upper_count=15
portals={0:(-6.818,6.818),6:(-4.822,4.822)}
portal_half=1.386
cut_rows=7
def northwest(t):
 # Limit the back of each course where the diagonal approaches the
 # north facade. Section 212 is a short wedge in the venue diagram.
 c,u,_=face(5,t)
 return (38.371-c.imag)/u.imag
def clearspans(a,b,gaps):
 for x in gaps:
  if a<x-portal_half and x-portal_half<b:yield a,x-portal_half
  if a<x+portal_half and b>x-portal_half:a=x+portal_half
 if b-a>.027:yield a,b
def breaks(i,t,high):
 ids=upper[i] if high else lower[i]
 length=face(i,t)[2]
 if i==2:
  # Sections 114–116 are upholstered. The double-width 115 is at midcourt.
  q=9.146
  e=(length/2-q)/2
  xx=[-length*.5,-q-e,-q,-4.326,4.326,q,length*.5]
 elif i==5 and high:
  a=northwest(t)
  sep=-3.46
  return ([(212,a,sep)] if sep-a>1.983 else [])+[(211,max(a,sep),length/2)]
 elif i==6 and not high:xx=[-length/2,-4.689,4.689,length/2]
 elif i==6:xx=[-length/2,-14.329,-4.822,4.822,14.329,length/2]
 elif i in (0,4):xx=[-length/2,-3.924 if not high else -6.818,3.924 if not high else 6.818,length/2]
 else:xx=[length*(j/len(ids)-.5) for j in range(len(ids)+1)]
 return list(zip(ids,xx,xx[1:]))
@dataclass
class Row:
 i: int
 tier: int
 r: int
 section: int
 kind: str
 a: float
 b: float
 count: int=0
 @property
 def length(self):return self.b-self.a
 @property
 def pitch(self):return self.length/self.count
def rows():
 bands=[]
 for tier,sections in enumerate([range(8),upper]):
  for i in sections:
   start=0 if tier else 14 if i==0 else 0
   stop=upper_count if tier else 18 if i==2 else steps
   for r in range(start,stop):
    t=rim+(r+.5)*extra if tier else (r+.5)*depth
    for sec,a,b in breaks(i,t,tier):
     if not tier and i in (1,7) and r<11:continue
     if not tier and i in (3,5) and r<10:continue
     kind='Upper' if tier else 'Club' if 114<=sec<=116 else 'Bench' if i in (3,4,5) else 'Lower'
     gap=.617 if tier else .603
     # A half-aisle at each end leaves a continuous diagonal escape route.
     gaps=portals.get(i,()) if tier and r<cut_rows else ()
     a+=portal_half+gap if a in gaps else gap
     b-=portal_half+gap if b in gaps else gap
     assert b-a>.4,(r,i,a,b)
     bands.append(Row(i,tier,r,sec,kind,a,b))
 return bands
def seats(bands,count):
 total=sum(v.length for v in bands)
 k=count/total
 for r in bands:r.count=min(floor(k*r.length),floor(r.length/.472))
 candidates=[r for r in bands if r.length/(r.count+1)>=.472]
 for r in sorted(candidates,key=lambda v:v.length*k-v.count,reverse=True)[:count-sum(v.count for v in bands)]:r.count+=1
 assert sum(v.count for v in bands)==count
def layout():
 bands=rows()
 seats([r for r in bands if r.kind=='Upper'],3364)
 seats([r for r in bands if r.kind=='Club'],502)
 seats([r for r in bands if r.kind=='Bench'],1850)
 # 200 locations at court level, 192 suite and 48 loge positions are
 # generated separately. The layout includes the new courtside tables.
 seats([r for r in bands if r.kind=='Lower'],3244)
 return bands
if __name__=='__main__':
 bands=layout()
 for kind in ['Upper','Bench','Club','Lower']:
  sec=[r for r in bands if r.kind==kind]
  count=sum(v.count for v in sec)
  print(kind,len(sec),count,'spacing',round(sum(r.length for r in sec)/count,3),round(min(v.pitch for v in sec),3),round(max(v.pitch for v in sec),3))
 print(Counter(r.section for r in bands for j in range(r.count)))

stone='777471'
dark='202225'
rail='45464b'
gold='c59c52'
palette=['212224','d3ae69','28282a','bb995e','cea760','1d1e20','cfa761','c49d57','b89657','393731','d9b569']
def seat(s,name,x,y,h,pitch,c,upholstered=False,bench=False):
 # Disable touch-to-sit on packed rows. Otherwise jumping up from one seat
 # can weld the player to its neighbour before they get back into the aisle.
 # One local prompt selects a nearby chair. The server handles the weld.
 w=min(.571,pitch-.028)
 if bench:
  s.box(name,x,y,h+.378,w,.403,.064,c,'SmoothPlastic',cls='Seat',solid=True,CanTouch=False,CastShadow=False)
  return
 anchor=s.box(name,x,y,h+.325,w,.406,.104,c,'Fabric' if upholstered else 'SmoothPlastic',cls='Seat',solid=True,CanTouch=False,CastShadow=False)
 shell=s.rod('Upholstery' if upholstered else 'Chair shell',(x,y-.184,h+.373),(x,y-.274,h+.825),.103 if upholstered else .078,c,'Fabric' if upholstered else 'SmoothPlastic',False,width=w,CastShadow=False)
 # A single seat carries its own native back. Local mesh replacement
 # follows this link, including on subsequent stream-in.
 assert s.parts[-1] is shell
 s.parts.pop()
 anchor['Children']=[shell]
 if name in ('Loge seat','Suite seat'):
  s.box('Seat support',x,y-.061,h-.015,.072,.253,.369,rail,'Metal',CastShadow=False)
  for side in [-1,1]:
   s.box('Padded arm',x+side*(w/2-.013),y,h+.548,.061,.388,.069,'52463b','Fabric',CastShadow=False)
   s.box('Arm support',x+side*(w/2-.018),y-.093,h+.323,.043,.069,.263,'5b5650','Metal',CastShadow=False)

def rail_segment(t,x1,x2,y,z,c=rail,solid=True,h=.986):
 n=max(1,round((x2-x1)/1.94))
 for j in range(n+1):
  t.cylinder('Baluster',x1+(x2-x1)*j/n,y,z,.052,h,c)
 for a in [.25,.58,1.0]:
  t.rod('Gallery rail',(x1,y,z+a*h),(x2,y,z+a*h),.071 if a==1 else .04,c,solid=solid and a==1)
 if solid:
  t.box('Railing infill',(x2+x1)*.5,y,z,x2-x1,.042,h-.024,'9fafa9','Glass',Transparency=.889,solid=True,CastShadow=False)

def rowgroup(s,i,high,r,cells):
 d=extra if high else depth
 t=(rim if high else 0)+(r+.5)*d
 z=upper_start if high else floor_z
 up=rise if high else height
 h=z+(r+1)*up
 q,w=basis(s,i,t)
 # The tread projects to the outside mitre. Each aisle makes two equal steps
 # per seating row. Solid only to the underside so the concourse passes below.
 gaps=portals.get(i,()) if high and r<cut_rows else ()
 end=(w+slope*d+.013)/2
 startpoint=max(-end,northwest(t)-.14) if high and i==5 else -end
 for a,b in clearspans(startpoint,end,gaps):
  q.box('Raker',(a+b)*.5,0,h-up-.127,b-a,d+.009,up*.5+.127,stone,solid=True)
  q.box('Back tread',(a+b)*.5,-d/4,h-up*.5-.035,b-a,d/2+.011,up*.5+.035,'85817d',solid=True)
 for x in gaps:
  for side in [-1,1]:
   q.box('Entry sidewall',x+side*portal_half,0,level-.169,.139,d+.008,h-level+.528,'b0a492',solid=True)
   q.box('Entry railing',x+side*portal_half,0,h+.328,.181,d+.054,.096,dark,'Metal')
 def nosing(a,b):
  if b-a<.051:return
  for y,k in [(0,h),(d*.5,h-up*.5)]:
   for x,X in clearspans(a,b,gaps):
    q.box('Step edge',(x+X)*.5,y-.036,k,X-x,.056,.019,'d8ca9f','Metal',CastShadow=False)
 start=max(startpoint,-w/2)
 for cell in cells:
  first=cell.a;last=cell.b
  if first>=start:nosing(start,first)
  start=last
  x=(first+last)*.5
  q.box('Seating tread',x,d*.244,h-up*.5-.017,last-first,d*.511,up*.5+.017,'77736f',solid=True)
  q.box('Seat standard',x,-.075,h,last-first-.11,.167,.346,dark,'Metal',CastShadow=False)
  if r%4==1:
   for v in [first+.064,last-.064]:
    q.box('Aisle marker',v,d*.5,h-.113,.109,.03,.046,'ffdd92','Neon',CastShadow=False)
  for j in range(cell.count):
   x=first+(j+.5)*cell.pitch
   c=palette[(r*71+j*37+i*3+j*j*64+r*j)%len(palette)]
   if high:
    c=['202123','212326','282827','363638','2b2928','353431','b79961'][((r+4)*23+j*17+j*j*3+r*j)%7]
   elif cell.kind=='Club':c='d7b16a' if (r+j*7)%13 else 'c49b55'
   seat(q,'Section '+str(cell.section),x,-.05,h,cell.pitch,c,cell.kind=='Club',cell.kind=='Bench')
 nosing(start,w/2)
 if (not high and r==0) or (not high and i==0 and r==14) or (not high and i in (1,3,5,7) and r==(10 if i in (3,5) else 11)):
  if r>0:
   for cell in cells:rail_segment(q,cell.a,cell.b,d/2,h)
  if i==0:
   q.box('Club backing',0,d*.453,floor_z,w+.15,.244,h-floor_z,'383738','Metal',solid=True)
  elif i in (1,3,5,7):
   # Diagonal entrances are cut through the lower level to the court.
   portal_width=5.533
   side=(w-portal_width)*.5
   for sign in [-1,1]:
    v=(portal_width+side)/2*sign
    q.box('Vomitory cheek',v,d*.35,floor_z,side+.053,.263,h-floor_z,'bda97f',solid=True)
    q.box('Dark skirting',v,d*.453,.165,side+.051,.172,.441,'333231','Metal')
   q.box('Portal head',0,d*.34,h-.678,portal_width,.271,.61,dark,solid=True)
   q.label('Court exit','EXIT',0,d*.58,h-.605,1.02,.37,'ece6c6')
 if high and r==0:
  for cell in cells:
   rail_segment(q,cell.a,cell.b,d*.44,h)
   # The ribbon sits on the face of the upper deck. It stops on either
   # side of an aisle so it cannot cut through the player's line of sight.
   f=q.child((cell.a+cell.b)/2,d*.591)
   f.box('Ribbon bezel',0,0,h-.527,cell.length,.166,.811,'151419','Metal')
   f.box('LED ribbon',0,.094,h-.489,cell.length-.097,.076,.73,'705335' if i%2 else '39373d','SmoothPlastic')
   f.label('Ribbon message','UCF    KNIGHTS',0,.154,h-.421,cell.length-1.561,.565,'ead9b1')
   f.label('Upper section',str(cell.section),-cell.length*.5+.568,.154,h-.32,1.04,.413,'fff9ef')
 if not high and i not in (1,3,5,7) and r<9:
  q.box('Seat skirt',0,0,.129,w,.071,h-.133,stone,solid=True)
 if (high and r==upper_count-1) or (not high and i==2 and r==17):
  rail_segment(q,max(-w/2,startpoint+.471 if i==5 else -w/2),w/2,-d*.432,h)
def fascia(s,i,t,h,w,hgt=.83):
 q,length=basis(s,i,t)
 q.box('Ribbon bezel',0,0,h,length+.16,.36,hgt+.105,'161819','Metal')
 q.box('LED ribbon',0,.207,h+.046,length,.092,hgt,'655640' if i%2 else '353236','SmoothPlastic')
 n=max(1,round(length/7.431))
 for j in range(n):
  x=length*((j+.5)/n-.5)
  q.label('Ribbon message','UCF    KNIGHTS' if j%2 else 'ORLANDO',x,.273,h+.157,length/n-.515,hgt-.184,'edd9a4' if j%2 else 'faf9f2')
  q.box('Ribbon seam',x-length/n/2,.248,h+.067,.034,.027,hgt-.01,'202225','Metal')
def stands(s):
 bands=layout()
 groups=defaultdict(list)
 for cell in bands:
  groups[(cell.i,cell.tier,cell.r)].append(cell)
 for (i,high,r),cells in groups.items():rowgroup(s,i,high,r,cells)
 for i in range(8):
  if i==2:continue
  q,w=basis(s,i,top+landing/2)
  q.box('Cross aisle',0,0,level-.286,w+landing*slope+.052,landing+.031,.286,'88837c',solid=True)
  for j in [-1,1]:
   q.box('Aisle edging',0,j*(landing/2-.19),level,w+landing*slope-.251,.063,.018,'afa07b')
  if i in upper:
   q,w=basis(s,i,rim-.256)
   for d in range(2):
    for a,b in clearspans(-w/2-.159,w/2+.159,portals.get(i,())):
     q.box('Upper stair',(a+b)*.5,.139-d*.265,level,b-a,.267,.14*(1+d),'84817a',solid=True)
   q,w=basis(s,i,rim+extra*upper_count+.14)
   back=upper_start+upper_count*rise
   cap=15.96
   a=northwest(rim+extra*upper_count+.14)-.322 if i==5 else -w/2-.283
   b=w/2+.283
   q.box('Acoustic wall',(a+b)/2,-.11,back-.22,b-a,.407,cap-back+.382,'282727','Fabric',solid=True)
   for j in range(int((b-a)/2)):
    q.box('Acoustic rib',a+(j+.5)*2,.135,back-.01,.089,.155,cap-back+.102,'494645','Metal')
  elif i==4:
   # North bleacher end has no upper seating.
   q,w=basis(s,i,rim-.14)
   q.box('North acoustic wall',0,-.09,level-.14,w+.459,.237,15.989-level,'302f2f','Fabric',solid=True)
   for j in range(-4,5):
    q.box('North baffle',j*3.412,.14,level+2.495,2.719,.152,6.15,'171919','Fabric')
   q.label('North end','K N I G H T M A R E',0,.298,level+3.495,19.02,2.568,'e5ce98')
  # Plates at the ends of each block, low enough to keep seated views clear.
  q,w=basis(s,i,top-.048)
  for num,a,b in breaks(i,top,False):
   x=(a+b)*.5
   q.box('Section sign',x,0,level+.25,1.46,.087,.541,'2f2e2d','Metal')
   q.label('Section number',str(num),x,-.083,level+.282,1.193,.457,'ffeab5',face='Back')
   for d in [-.51,.51]:q.cylinder('Sign support',x+d,0,level,.051,.271,'1f1f20')
  # Seven ribbon runs per the event diagram. No northern run.
  if i in [1,3]:fascia(s,i,top+.171,level+.107,w,.639)
 for i in [1,3]:
  q,w=basis(s,i,rim+.41)
  width=14.873
  q.box('Loge deck',0,0,level-.169,width,3.66,.283,'9d9380',solid=True)
  q.box('Loge riser',0,-.752,level+.082,width,1.894,.278,'8a8171',solid=True)
  rail_segment(q,-width/2,width/2,1.724,level+.11)
  for side in [-1,1]:
   for r in [0,1]:
    for j in range(6):
     seat(q,'Loge seat',side*(1.116+j*.903),.936-r*1.72,level+.124+r*.256,.741,'382f25',True)
  q.box('Loge back',0,-1.845,level,width,.205,7.873,'262625','Fabric',solid=True)
  q.label('Loge designation','SOUTH LOGE' if i==1 else 'NORTH LOGE',0,-1.71,level+2.594,7.739,.681,'d3af64')
 suites(s)

def suites(s):
 # Two banks of eight on the east side. Glazing stands behind the balcony.
 f=s.child(A+depth*18+1.24,0,1j)
 h=floor_z+18*height
 f.box('Club terrace',0,.012,h-.237,38.634,2.54,.237,'968877',solid=True)
 f.box('Club wall',0,-1.357,h,38.63,.302,1.834,'c7b895',solid=True)
 fascia(s,2,18*depth+.03,h+1.054,40,.787)
 f.box('Suite rear wall',0,-6.449,h,38.836,.272,11.863,'3d3833',solid=True)
 for level_no,z in enumerate([h+1.911,h+6.315]):
  f.box('Suite deck',0,-2.608,z-.214,38.595,7.191,.214,'c1b39a',solid=True)
  f.box('Suite face',0,1.019,z-.733,38.595,.292,.773,'d2c5a9')
  f.box('Recess',0,1.061,z+.038,38.595,.171,.269,'373638','Metal')
  rail_segment(f,-19.29,19.29,1.061,z+.039,h=1.049)
  for j in range(8):
   x=4.813*(j-3.5)
   # Keep the double suite opening and mark its position without a false tenant.
   q=f.child(x,0)
   q.box('Suite riser',0,-1.508,z,4.749,1.164,.472,'937f65',solid=True)
   for d in [-1,1]:
    q.box('Suite step',d*2.154,-.788,z,.437,.314,.236,'ac9876',solid=True)
   q.box('Suite divider',-2.369,-4.312,z,.114,4.298,3.566,'b6a68b',solid=True)
   q.box('Side sill',-2.369,-1.128,z,.11,2.049,.512,'685946',solid=True)
   q.box('Balcony divider',-2.369,-1.128,z+.484,.052,2.049,.712,'adbbc3','Glass',Transparency=.851,solid=True)
   q.box('Suite window',0,-2.154,z+.114,4.702,.098,2.95,'546069','Glass',Transparency=.57,solid=True)
   for k in [-2,-1,0,1,2]:q.box('Slider',k*.933,-2.156,z,.074,.133,3.133,'a29377','Metal')
   for r in range(2):
    for n in range(6):seat(q,'Suite seat',(n-2.5)*.69,-.163-r*1.162,z+.472*r,.672,'292827',True)
   q.box('Suite soffit',0,-4.247,z+3.49,4.829,4.783,.122,'c2b29e')
   q.box('Suite pendant',0,-3.131,z+3.414,2.572,.259,.076,'ffefcb','Neon')
   q.box('Suite cabinet',0,-4.611,z,3.131,.774,1.081,'544439','Wood')
   for k in [-1,0,1]:
    q.box('Suite panel',k*1.025,-4.211,z+.138,.99,.041,.882,'876a51','Wood')
    q.box('Cupboard pull',k*1.025,-4.181,z+.906,.321,.036,.039,'cac1ae','Metal')
   q.box('Suite worktop',0,-4.58,z+1.071,3.303,.864,.138,'c19661')
   q.label('Suite signs',str(j+1+level_no*8),0,1.227,z-.713,1.436,.504,'40372a')
 f.box('Suite header',0,-2.457,h+9.851,38.841,7.256,1.524,'c8bda4')
