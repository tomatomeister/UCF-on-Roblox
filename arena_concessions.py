"""Visitor concessions. The 2024 Gemini Pub photograph establishes the
finish and sign arrangement of the south-east pair. Other stand finishes,
kitchen silhouettes, dimensions and queue furniture are estimates.
"""
from math import pi
from arena_rig import lamp,wash

paper='f7f4e9'
metal='aeafa7'
enamel='332e2b'
slate='202124'

def screen(t,x,y,z,name,w,h,c,txt,ink='f9f5df'):
 t.box('Digital menu',x,y,z,w+.069,.119,h+.064,slate,'Metal')
 t.box('Backlight',x,y-.068,z+.027,w,.033,h,c,'SmoothPlastic')
 p=t.label(name,txt,x,y-.095,z+.032,w-.087,h-.021,ink,face='Back')
 p['Children'][0]['Properties'].update(LightInfluence=.17,MaxDistance=132)
 return p

def station(t,x,kind):
 # Return counter, vented refrigeration and the back of the point of sale.
 q=t.child(x,.869)
 if kind%2:
  q.box('Service cabinet',0,0,.068,.902,.426,1.953,'8b8e88','Metal')
  for a in [-.213,.213]:
   q.box('Cooler door',a,-.223,.179,.378,.056,1.759,'222735','Metal')
   q.box('Door glazing',a,-.251,.248,.322,.019,1.602,'4d5a60','Glass',Transparency=.47)
   q.box('Handle',a*.394,-.298,.698,.019,.043,.619,metal,'Metal')
   for j in range(4):q.box('Shelf',a,-.257,.472+.367*j,.322,.022,.031,'737e83','Metal')
  q.box('Vent',0,-.245,.068,.861,.058,.128,enamel,'Metal')
 else:
  q.box('Work surface',0,0,.972,1.582,.613,.079,metal,'Metal')
  q.box('Kitchen unit',0,.062,.109,1.514,.433,.897,'66676a','Metal')
  for j in [-.362,.362]:
   q.box('Cupboard',j,-.169,.198,.696,.085,.675,'b6b3a6','Metal')
   q.box('Pull',j,-.221,.788,.326,.035,.044,'4e5150','Metal')
  for j in range(3):
   q.cylinder('Nested cups',-.494+j*.136,-.11,1.045,.105,.14+.057*j,paper,'SmoothPlastic')
   q.cylinder('Rim',-.494+j*.136,-.11,1.178+.057*j,.12,.025,'f4e4ce','SmoothPlastic')
  q.box('Warmer',.286,-.067,1.071,.583,.316,.416,'333435','Metal')
  q.box('Glass door',.268,-.229,1.128,.474,.029,.283,'655751','Glass')
  q.box('Steel pull',.257,-.256,1.397,.467,.053,.044,metal,'Metal')

def kiosk(t,x):
 q=t.child(x,-1.609)
 q.cylinder('Payment pedestal',0,0,.016,.427,.068,slate,solid=True)
 q.box('Kiosk stand',0,0,.052,.146,.118,1.134,slate,'Metal',solid=True)
 q.box('Reader',.122,-.083,1.05,.157,.153,.262,slate,'Metal')
 q.box('Card slot',.122,-.171,1.134,.103,.038,.039,metal,'Metal')
 screen(q,0,-.016,1.153,'Order kiosk',.347,.536,'423866','ORDER\nHERE')
 q.box('Touch bar',0,-.121,1.204,.216,.016,.047,'e9c677','Neon')

def framing(q,w,dark,finish):
 for a in [-1,1]:
  q.box('Counter pier',a*w/2,.418,0,.387,2.557,3.628,finish,solid=True)
  q.box('Opening trim',a*(w/2-.214),.002,.954,.089,1.825,1.856,dark,'Metal')
  q.box('Kick',a*w/2,-.872,0,.398,.048,.128,metal,'Metal')
 q.box('Rear tiles',0,1.298,.013,w+.388,.222,3.612,'e2d7bc',solid=True)
 q.box('Slotted rail',0,1.148,2.166,w-.491,.102,.087,metal,'Metal')
 q.box('Counter base',-.518,-.421,0,w-1.026,.813,.991,finish,'Concrete',solid=True)
 q.box('Counter lip',-.518,-.421,.974,w-.956,.948,.082,'827467','Granite',solid=True)
 for j in range(1,6):q.box('Cabinet line',-.518+(j/6-.5)*(w-1.079),-.833,.138,.018,.018,.801,'a6947d','Metal')
 q.box('Toe kick',-.518,-.838,0,w-1.026,.094,.135,'61554a','Metal')
 q.box('Lowered segment',w/2-.576,-.421,0,.938,.842,.752,finish,solid=True)
 q.box('Accessible counter',w/2-.576,-.414,.753,1.061,.986,.062,'827467','Granite',solid=True)
 q.box('Soffit',0,.164,2.711,w+.387,2.54,.883,dark,'Metal')
 for x in [-.318*w,0,.318*w]:
  q.cylinder('Downlight trim',x,-.518,2.686,.316,.042,'b8ac99','Metal')
  e=q.cylinder('Counter downlight',x,-.518,2.672,.254,.027,'ffefd8','Neon')
  lamp(e,.634,12)
  wash(q,x,-.122,1.982,.328,9)

def booth(q,name,w,info=False):
 gem=name=='GEMINI PUB'
 fry=name=='ORLANDO FRYER'
 accent='504234' if gem else 'dfd8c8' if fry else '342c2b'
 finish='dad1c1' if fry else 'c4ad81' if gem else 'b2956a' if info else 'bba98b'
 framing(q,w,accent,finish)
 if info:
  screen(q,0,-1.138,2.797,'Service title',w-.396,.618,'232221',name)
  for x in [-1.36,1.36]:
   q.box('Brochure case',x,1.013,1.305,1.151,.301,.745,'74573f','Wood')
   q.label('Brochure notice','UCF',x,.841,1.417,1.011,.497,'e7c579',face='Back')
   for j in range(-2,3):
    q.box('Visitor guide',x+j*.105,-.395,1.052,.099,.126,.251,paper if j%2 else 'dda549','SmoothPlastic')
 else:
  # Gemini Pub's lettering occupies the left of a continuous dark fascia.
  ink='25262a' if fry else 'f0dfbb' if gem else 'faf0db'
  badge=q.label('Concession',name,-.191*w,-1.137,2.808,.515*w,.621,ink,font='Oswald' if gem else 'GothamBold',face='Back')
  badge['Children'][0]['Properties'].update(LightInfluence=.314,CanvasSize=[493,89])
  screen(q,.142*w,-1.154,2.814,'Kiosk direction',.165*w,.609,'e7e5ee','Order at\nthe kiosk\n←' if gem or fry else 'ORDER','393750')
  screen(q,.354*w,-1.152,2.803,'Digital menu heading',.217*w,.637,'3d345d','PICKUP     ›')
  q.box('Menu rule',.354*w,-1.259,2.914,.164*w,.019,.028,'eccd87','SmoothPlastic')
  for i,x in enumerate([-.289*w,.043*w,.278*w]):station(q,x,i)
  if gem or fry:kiosk(q,-w*.287)
 for x in [-.231*w,.103*w]:
  q.box('Terminal base',x,-.474,1.055,.278,.242,.155,slate,'Metal')
  q.box('Register',x,-.506,1.204,.414,.118,.281,'272728','Metal')
  q.box('Payment display',x,-.569,1.263,.35,.029,.174,'5a6267','Glass')
  q.box('Register foot',x,-.411,1.055,.427,.336,.039,'3c3733','Metal')
 wash(q,0,-2.264,2.546,.621,24)

def eastreturn(s):
 # Facing Gemini Pub from the concourse. A shared plaster wall joins the
 # two concession openings, with a dropped ceiling over the public side.
 for a,b in [(-51.778,-44.735),(-38.109,-33.26),(-27.215,-23.477)]:
  q=s.child(39.192,(a+b)*.5,-1j)
  q.box('Concession wall',0,0,0,b-a,.47,5.563,'e1d8c6',solid=True)
  q.box('Base tile',0,-.247,0,b-a,.057,.186,'bdb2a3','Marble')
  for h in [1.073,2.446,3.892]:q.box('Wall seam',0,-.243,h,b-a,.031,.021,'9e988e')
 s.box('Concourse soffit',39.293,-37.597,5.336,7.371,28.715,.229,'dad0bf')
 s.box('White return',39.238,-37.545,3.586,.574,28.895,1.804,'dfd8c8')
 for y in [-45.995,-41.467,-37.069,-32.34,-27.21]:
  t=s.child(37.754,y)
  e=t.cylinder('Recessed light',0,0,5.307,.276,.051,'ffefd4','Neon')
  lamp(e,.965,24)
 for x in [36.34,36.646]:
  s.box('Terrazzo border',x,-36.42,-.007,.158 if x<36.49 else .067,26.92,.016,'55483c','Granite')
 # The queue follows the counter face, leaving the main axis and turn open.
 for y in [-44.163,-42.296,-40.429]:
  s.cylinder('Queue foot',37.772,y,-.004,.322,.062,slate,'Metal')
  s.cylinder('Queue post',37.772,y,.056,.062,.931,slate,'Metal')
  s.cylinder('Retractable head',37.772,y,.963,.094,.134,'28282c','Metal')
  if y< -40.48:s.box('Queue strap',37.772,y+.934,.971,.029,1.859,.068,slate,'Fabric')
