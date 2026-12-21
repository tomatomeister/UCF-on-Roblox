"""A geometric study of the 18-foot Student Union terrazzo seal.
The picture is drawn with piecewise cubics, without an uploaded image.
This is a model detail, not a vector reproduction for print or branding.
"""
from union_space import *

def curve(start,*args,n=14):
 pts=[complex(*start)]
 for i in range(0,len(args),3):
  a=pts[-1]
  b,c,d=(complex(*q) for q in args[i:i+3])
  for j in range(1,n+1):
   t=j/n
   pts.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
 return pts

def shapes():
 # The terrazzo strips follow nested S curves, each finishing on the
 # lower edge of the central disc. Edges diverge toward the top.
 r=2.092
 def inlay(p):
  return S.Polygon([xy(r*q) for q in p]).buffer(0).intersection(S.Point(0,0).buffer(r,quad_segs=40))
 def arc(a,b):
  return [polar((a+(b-a)*j/31)*pi/180) for j in range(32)]
 gold=[]
 def feather(a,b):
  gold.append(inlay(a+list(reversed(b))))
 # Two swept boundaries and outer arcs for the wing.
 near=curve((.166,.992),(-.287,.911),(-.469,.354),(-.145,-.006),(.147,-.319),(.281,-.601),(.082,-.845))
 edge=curve((-.174,.988),(-.653,.717),(-.627,.104),(-.193,-.231),(.076,-.441),(.172,-.702),(.002,-.891))
 feather(near,edge)
 near=curve((-.21,.981),(-.716,.73),(-.673,.079),(-.226,-.249),(.06,-.464),(.123,-.712),(-.061,-.922))
 edge=curve((-.708,.708),(-1.033,.116),(-.642,-.286),(-.347,-.385),(-.021,-.489),(.059,-.763),(-.133,-.942))
 feather(near,arc(104,135)+edge)
 near=curve((-.741,.667),(-1.091,.039),(-.615,-.344),(-.377,-.413),(-.045,-.539),(-.009,-.797),(-.19,-.963))
 edge=curve((-.978,-.194),(-.915,-.415),(-.636,-.586),(-.354,-.63),(-.113,-.668),(-.104,-.872),(-.24,-.967))
 feather(near,arc(139,191)+edge)
 near=curve((-.956,-.285),(-.806,-.537),(-.586,-.623),(-.382,-.664),(-.165,-.706),(-.167,-.879),(-.303,-.95))
 feather(near,arc(197,252))
 # Head, mane and neck.
 p=curve((-.165,.258),(-.043,.504),(.241,.587),(.441,.467))
 p+=[.521+.556j,.545+.187j]
 p+=curve((.545,.187),(.495,.115),(.447,.077),(.4,.077),(.374,.211),(.247,.37),(.213,.176),(.177,-.103),(.392,-.179),(.603,.12))[1:]
 p+=[.697+.013j,.607-.573j,.513-.635j,.433-.642j,.493-.483j,.547-.488j,.585-.091j]
 p+=curve((.585,-.091),(.526,-.288),(.363,-.644),(.153,-.793),(.365,-.404),(.102,-.063),(-.165,.258))[1:]
 gold.append(inlay(p))
 # Four-point terrazzo star above the profile.
 gold.append(inlay([.124+.811j+.084*polar(a*pi/4)*(1 if a%2==0 else .309) for a in range(8)]))
 return S.union_all(gold)
def draw(t,fill):
 floor(t,fill,shapes(),.035,.018,'c59744','Marble','Wing inlay',False,.004)
 # The close photograph resolves fine square terrazzo joints across both
 # the black disc and gold motif. Clip them by color to keep them subdued.
 disk=S.Point(0,0).buffer(2.105,quad_segs=48)
 gold=shapes()
 for color,region in [('ab803b',gold),('49423c',disk.difference(gold))]:
  for i in range(-6,7):
   for swap in (False,True):
    xy0=[(i*.315,-2.2),(i*.315,2.2)]
    if swap:xy0=[(y,x) for x,y in xy0]
    for line in S.get_parts(S.LineString(xy0).intersection(region)):
     if line.geom_type!='LineString' or line.length<.025:continue
     a,b=map(lambda p:complex(*p),(line.coords[0],line.coords[-1]))
     t.box('Medallion tile joint',*xy((a+b)/2),.022,abs(b-a),.016,.015,color,'SmoothPlastic',axis=(b-a)/abs(b-a))
 def letters(line,a,b,size,reverse=False):
  for j,l in enumerate(line):
   if l==' ':continue
   v=polar(a+(b-a)*j/(len(line)-1))
   p=t.box('Inlaid capital',*xy(v*2.398),.024,size,.473,.015,'eee4d7',axis=(-1 if reverse else 1)*-1j*v,Transparency=1,CastShadow=False)
   p['Children']=[dict(ClassName='SurfaceGui',Name='Gold leaf',Properties=dict(Face='Top',CanvasSize=[102,120],LightInfluence=.913,MaxDistance=246),Children=[dict(ClassName='TextLabel',Name='Inlay',Properties=dict(Text=l,TextScaled=True,TextColor3=rgb(ink),BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='Bodoni'))])]
 letters('UNIVERSITY OF CENTRAL FLORIDA',pi*1.291,-.291*pi,.421)
 letters('1963',-pi*.602,-pi*.398,.419,True)
 for a in (-.35,-.65):
  p=polar(pi*a)*2.437
  star=S.Polygon([xy(p+polar(i*pi/4)*(.165 if not i%2 else .049)) for i in range(8)])
  floor(t,fill,star,.035,.017,'c59349','Marble','Terrazzo star',False,.002)
