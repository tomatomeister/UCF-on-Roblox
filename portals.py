"""Closed public-facing doors from mapped entrances on exterior-only buildings."""
import shapely as s
from details import pair
def add(part,g,edges,doors,site=None):
 lines=[(a,b,s.LineString((pair(a),pair(b)))) for a,b in edges(g.simplify(.18)) if abs(b-a)>1.34]
 if not lines:return
 placed=[]
 for _,point,t in doors:
  if g.boundary.distance(point)>.49:continue
  a,b,line=min(lines,key=lambda it:it[2].distance(point))
  if line.distance(point)>.58:continue
  u=(b-a)/abs(b-a)
  length=line.project(point)
  room=min(length,abs(b-a)-length)
  if room<.56:continue
  q=a+length*u
  if not g.contains(s.Point(*pair(q+u*.35j))):u=-u
  # The three Greek Park east entries already have their own door leaves.
  porch={'a1216307586':-650+242j,'a1216307588':-638+163j,'a1216307590':-650+196j}
  if site in porch and abs(q-porch[site])<4:continue
  if any(abs(q-other)<r+.68 for other,r in placed):continue
  half=min(1.19,room-.026)
  if any(abs(q-other)<r+half+.1 for other,r in placed):half=.54
  placed.append((q,half))
  stepped=site=='a609830006' and u.imag>.95
  rise=.405 if stepped else 0
  def detail(label,x,z,w,h,d,color,y,mat='Metal'):
   part(label,q+u*complex(x,-y),z+rise,(w,h,d),color,mat,u,CanCollide=False)
  detail('Mapped closed entry',0,1.41,half*2,2.82,.45,'393b3c',.274)
  leaves=2 if half>.93 else 1
  w=2*half/leaves
  for j in range(leaves):
   x=-half+w*(j+.5)
   detail('Entry glass',x,1.38,w-.129,2.11,.055,'28424c',.522,'Glass')
   detail('Kick plate',x,.171,w-.125,.281,.044,'6e7375',.52)
   detail('Push rail',x,1.08,w-.116,.105,.078,'898b89',.561)
   detail('Pull handle',x+(.5*w-.138)*(1 if j==0 else -1),1.21,.044,.52,.09,'d4d5d0',.628)
  detail('Headlight',0,2.621,half*2-.16,.22,.049,'527380',.519,'Glass')
  detail('Door flashing',0,2.881,half*2+.12,.118,.73,'a5a49f',.387)

  if stepped:
   # East entrance seen from Gemini. Dimensions estimated from the approach.
   for j in range(3):
    depth=1.72+.345*j
    detail('Entrance tread',0,-rise+.0675*(3-j),3.88,.135*(3-j),depth,'c6c3b9',.36+depth/2,'Concrete')
    detail('Nosing',0,-.135*j-.023,3.88,.045,.042,'938e82',.36+depth)
   for x in (-1.8,1.8):
    for j in range(3):
     detail('Stair post',x,.461-j*.135,.051,.923,.051,'808483',2.02+.345*j)
    for z in (.91,.49):
     detail('Landing rail',x,z,.056,.056,1.47,'979b99',1.29)
     span=(.69**2+.27**2)**.5
     co,si=.69/span,.27/span
     R=[u.real,u.imag*si,u.imag*co,0,co,-si,-u.imag,u.real*si,u.real*co]
     part('Rail slope',q+u*complex(x,-2.365),rise+z-.135,(.056,.056,span+.036),'979b99','Metal',rot=R,CanCollide=False)
    detail('Rail end',x,.46,.051,.926,.051,'808483',.65)
   for k in (-1,1):
    detail('Entry surround',k*(half+.065),1.47,.123,2.94,.197,'e5e2d6',.5)
   detail('Transom casing',0,2.474,2*half,.082,.12,'e5e2d6',.548)
