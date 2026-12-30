"""Illustrative residential corridors. No private unit numbering or occupancy data."""
from residence import O,U,location,joinery,oak,ivory,bronze,teal,white,graphite
from details import kit

def plaza_hall(put,parts):
 # The circulation spine opens onto w1416775264. These directions describe
 # the walkable model. Sign finishes and floor trim follow the main lobby.
 from commons_geometry import Site
 s=Site(put,parts,O,U)
 def panel(t,title,subtitle):
  t.box('Tower wayfinding',0,0,1.289,1.881,.062,.602,'343836','Metal')
  t.box('Brass edge',-.862,-.038,1.321,.036,.021,.538,'cfac60','Metal')
  t.label('Walk direction',title,.058,-.046,1.581,1.574,.207,'f9f6ec',face='Back')
  t.label('Walk detail',subtitle,.058,-.047,1.383,1.574,.129,'e4c286',face='Back')
 panel(s.child(-4.814,20.028),'EAST PLAZA   ›','ARENA   /   CAMPUS WALK')
 panel(s.child(2.881,18.793,-1j),'‹   EAST PLAZA','EXIT TO KNIGHTS PLAZA')
 panel(s.child(-6.351,18.659,1j),'‹   MAIN LOBBY','ELEVATORS   /   MENSA LANE')
 # Short links around the lift core, with the finish kept below the
 # existing door track and clear of the side hall and stair enclosure.
 for x,y,w,d in [(-4.935,16.566,1.68,2.49),(-2.467,18.65,6.612,1.674),(0,22.113,1.68,5.25)]:
  s.box('Plaza hall stone',x,y,.149,w,d,.028,'e4d9c8','Marble')
 for side in (-1,1):
  # Carry each edge around the two inside and outside corners.
  y=18.65-side*.818
  s.box('Hall inlay',side*.823,(24.73+y)/2,.173,.057,24.73-y,.019,'ba9250','Metal')
  s.box('Hall inlay',-4.935+side*.824,(15.32+y)/2,.173,.057,y-15.32,.019,'ba9250','Metal')
  s.box('Hall inlay',-2.467-side*.824,18.65+side*.818,.173,4.935,.056,.019,'ba9250','Metal')
  # Two places on each existing upholstered bench. Avoid auto-sitting
  # a player moving down the central aisle or opening the sliding door.
  t=s.child(side*1.47,23.26,side*1j)
  for k in (-1,1):
   t.box('Plaza lobby seat',k*.481,0,.559,.832,.595,.066,teal,'Fabric',
         solid=True,cls='Seat',CanTouch=False,Transparency=1)
  t.box('Bench welt',0,.347,.505,1.938,.022,.027,'629989','Fabric')
  t.box('Cushion seam',0,0,.609,.021,.697,.018,'2f6861','Fabric')
  for j in (-.758,0,.758):
   t.box('Bench stile',j,.341,.17,.047,.023,.277,'896948','Wood')
  t.box('Wall base',0,-1.434,.151,6.244,.065,.123,'625948','Wood')
 s.box('Plaza entry mat',.076,25.573,.15,2.883,1.645,.036,'393e3d','Fabric')
 for j in range(11):
  s.box('Mat rib',.076,24.873+.138*j,.177,2.812,.044,.016,'535551','Fabric')

def passage(put,parts):
 p,F,frame,_,art,sofa,plant,sign,light=joinery(put,parts,O,U,0)
 def wall(x,y,w,d):
  p('Partition',x,y,.145,w,d,3.335,ivory)
  F('Rubber base',x,y,.155,w+.028,d+.028,.154,'58514b')
 def sidepanel(x,y,face):
  # Closed flat panels mark unmodeled residential space. Keep doorways off public routes.
  v=U*1j*face
  _,det,*_=joinery(put,parts,location(x,y),v,0)
  det('Walnut casing',0,0,.15,1.37,.142,2.51,'604936','Wood')
  det('Private panel',0,-.077,.17,1.228,.056,2.396,'a3774f','Wood')
  det('Kick plate',0,-.124,.193,1.212,.031,.255,'998b76','Metal')
  det('Strike',.415,-.122,1.042,.117,.068,.3,'656865','Metal')
  det('Lever',.342,-.191,1.15,.203,.065,.05,'c4c1b9','Metal')
  det('Room light',-.785,-.12,1.63,.139,.119,.4,'ffedce','Neon')
 def label(x,y,turn,title,width):
  _,s,*_=kit(put,parts,location(x,y),U*turn)
  s(title,0,0,2.62,width)
 # Bound the service side of the core, with an open route to the rear exit.
 wall(-3,16.34,.15,1.55)
 wall(3,16.31,.15,1.48)
 wall(4.56,17.09,3.2,.18)
 wall(6.09,16.36,.16,1.57)
 wall(-4.72,20.16,3.62,.173)
 for y in (19.2,22.3,25.32): light(0,y,3.15)
 for s in (-1,1):
  x=s*34.82
  dy=-26.37 if s>0 else -24.38
  # Gallery between side entrance and main corridor.
  wall(s*32.76,-10.36,.177,43.11)
  wall(s*36.88,(dy+2.11+15.6)/2,.177,15.6-dy-2.11)
  wall(s*36.88,(dy-2.11-31.92)/2,.177,dy-2.11+31.92)
  wall(x,-31.94,4.3,.18)
  for k in (-1,1):wall(s*39.62,dy+2.09*k,5.55,.163)
  wall(s*26.55,11.15,12.43,.161)
  if s>0:
   wall(31.92,15.59,10,.174)
   wall(22.58,15.59,1.08,.174)
   wall(23.14,18.32,.17,5.55)
   wall(26.96,18.32,.17,5.55)
  else:wall(-29.43,15.59,14.98,.174)
  p('Gallery carpet',x,-10.39,.151,3.968,42.96,.029,'695f54' if s>0 else '55625e','Fabric')
  for k in (-1,1):
   F('Inlaid edge',x+k*1.76,-10.39,.181,.075,42.96,.019,'c2aa7c')
  for j in range(8):
   y=9.16-5.44*j
   light(x,y,3.12)
   F('Light housing',x,y,3.18,1.69,.53,.29,white)
   for k in (-1,1):
    if k>0 and abs(y-dy)<3.3:continue
    sidepanel(x+s*k*1.929,y,-s*k)
   F('Joint',x,y-.96,.181,3.64,.026,.018,'4c4842')
  for j in (-30,-20,-10,0,10):
   if abs(j-dy)>4:plant(x+s*1.61,j,.18,.21)
  for j in [21,27,33]:light(s*j,13.31,3.31)
  for j in (24,30):art(s*j,11.26,1.22,1.85,1,['3b5968','bf8652','dcb678','607f6d'])
  # Hang directions perpendicular to the line of sight.
  label(x,dy+2.25,1,'LOBBY   ↑',2.55)
  label(x,8.73,-1,'SIDE EXIT   ↑',2.5)
  label(s*36.7,13.3,1j*(-s),'LOBBY   •   ELEVATOR',3.66)
  label(s*27.95,13.3,-1j*s,'SIDE EXIT',2.53)
  label(s*38.38,dy,-1j*s,'EXIT',1.46)
  light(s*39.3,dy,3.14)
  p('Entry mat',s*40.59,dy,.153,2.11,2.53,.043,graphite,'Fabric')
  art(x,-31.81,1.07,2.32,1,['a77150','d7a975','668682','445f59'])
 # Rear exit bypass through an opening in the ground-floor hall only.
 plaza_hall(put,parts)
 sign('EAST PLAZA EXIT',-4.94,15.51,2.6,2.581)
 sign('LOBBY',-4.94,15.86,2.6,2.2,True)
 light(-4.94,17.29,3.1)
 # Final return stops the hall on the unbuilt side of the circulation spine.
 wall(-6.47,17.86,.15,4.68)
 for y in (16.35,17.04):
  F('Wall return',-3.02,y,.14,.17,.72,3.28,ivory)
 # Ground floor lounge notice board and study banquette.
 p('Notice board',8.98,11.01,1.01,2.45,.099,1.31,'69462e','Wood')
 for j in range(4):
  F('Flyer',8.17+j*.53,10.947,1.24+(j%2)*.17,.424,.029,.619,[teal,ivory,'c38d4d','e8d9bc'][j])
  for n in range(4):F('Rule',8.17+j*.53,10.923,1.35+(j%2)*.17+n*.069,.283,.019,.016,graphite)
 for j in [-1,1]:
  F('Seat cushion',j*1.47,23.26,.47,.7,1.96,.149,teal,'Fabric')
  p('Bench base',j*1.47,23.26,.15,.68,1.93,.32,oak,'Wood')
 for floor in range(1,7):
  h=floor*3.7
  a,d,_,_,picture,_,pot,way,_=joinery(put,parts,O,U,h)
  a('End return',-25.13,15.47,0,3.55,.16,3.47,ivory)
  for s in [-1,1]:
   a('Elevator reveal',s*1.57,15.69,0,.21,.57,3.47,bronze,'Metal')
   d('LED strip',s*1.57,15.38,.21,.052,.042,2.84,'ffe4b7','Neon')
   d('Carpet stripe',s*13.53,11.45,.061,26.62,.078,.027,'b1a17b')
   d('Carpet stripe',s*13.53,14.62,.061,26.62,.078,.027,'b1a17b')
   for x in [4,10,16,22]:
    d('Fixture box',s*x,13,3.29,1.62,.55,.173,white)
   pot(s*26.32,11.8,.06,.25)
  way('FLOOR '+str(floor+1),-25.23,15.33,1.48,2.49)
