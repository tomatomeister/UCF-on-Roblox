"""Tower III covered approach. Finishes from move-in imagery, layout inferred."""
from residence import O,U,joinery

def glass(put,parts,door,q,u):
 _,fine,*_=joinery(put,parts,q,u,0)
 start=len(parts)
 # Hardware is parented to the moving panel. The server moves it with the glass.
 for x in (-1.178,0,1.178):
  fine('Door stile',x,0,.134,.068,.164,2.873,'363b3c','Metal')
 for z,t in ((.132,.169),(.985,.087),(2.483,.091),(2.963,.076)):
  fine('Door rail',0,0,z,2.416,.17,t,'414749','Metal')
 for side in (-1,1):
  for z in (.856,1.372):
   fine('Pull fixing',-.999,.115*side,z,.045,.095,.042,'a6a7a5','Metal')
  fine('Door pull',-.999,.163*side,.856,.044,.042,.558,'b6b7b2','Metal')
  for j in range(6):
   fine('Glass marker',-.845+j*.338,side*.079,1.42,.105,.016,.049,'dfdfd3')
 door['Children'].extend(parts[start:])
 del parts[start:]

def court(put,parts):
 _,f,*_=joinery(put,parts,O,U,0)
 taupe='887763';shade='594f43';trim='b1a393'
 for side in (-1,1):
  for x,w in ((1.978,1.246),(3.724,2.204)):
   for z,h in ((.154,.378),(.557,2.075),(2.654,.539)):
    f('Lobby render',x*side,-.193,z,w,.091,h,taupe,'Concrete')
  for z in (.536,2.636):
   f('Shadow joint',3.083*side,-.166,z,3.494,.044,.019,shade)
  f('Wall reveal',2.612*side,-.177,.147,.019,.043,3.053,shade)
  f('Portal casing',side*1.348,-.217,.146,.109,.145,3.056,'4d4842','Metal')
  f('Pier wrap',side*4.62,-2.92,.624,.649,.645,2.716,'776550','Concrete')
  f('Pier collar',side*4.62,-2.92,3.136,.715,.706,.184,trim,'Concrete')
  f('Return sill',side*4.623,-1.421,.143,.38,2.371,.443,taupe,'Concrete')
  f('Return cap',side*4.623,-1.421,.586,.422,2.394,.062,'c9c0af','Concrete')
  for k in range(3):
   f('Paving joint',side*2.63,-.984-k*1.004,.133,4.95,.018,.016,'988c78','Concrete')
  for j in range(3):
   f('Paving cut',side*(1.49+j*1.537),-2,.133,.018,3.923,.016,'988c78','Concrete')
 f('Door track',0,-.218,3.054,2.753,.162,.155,'373d3d','Metal')
 # TowerMove2 shows a separate round access reader beside the tall
 # stainless intercom. Keep the hardware clear of the door travel.
 from commons_geometry import Site
 entry=Site(put,parts,O,U)
 f('Intercom surround',1.962,-.284,.902,.326,.079,.774,'66645b','Metal')
 f('Intercom plate',1.962,-.329,.917,.296,.064,.74,'bdbeb3','Metal')
 f('Intercom screen',1.962,-.368,1.395,.188,.028,.192,'47514a','Glass')
 f('Intercom display',1.962,-.384,1.419,.154,.015,.144,'ced9bd','SmoothPlastic')
 for i in range(5):
  f('Speaker slot',1.962,-.375,1.31+i*.016,.175,.019,.015,'6a6b64','Metal')
 for row in range(4):
  for col in range(3):
   f('Intercom key',1.962+(col-1)*.059,-.393,1.044+row*.06,.047,.034,.043,'e3e1d6','SmoothPlastic')
 f('Call button',1.962,-.385,.954,.154,.036,.056,'4b6454','Metal')
 f('Reader mount',1.561,-.275,1.235,.217,.108,.307,'303332','Metal')
 for y,r,col in [(-.34,.119,'2e302b'),(-.379,.104,'646961'),(-.415,.094,'dad9c9')]:
  entry.rod('Access reader',(1.561,y,1.388),(1.561,y-.042,1.388),r*2,col)
 f('Reader light',1.561,-.467,1.409,.079,.019,.021,'a7cb86','Neon')
 f('Entry notice',-1.866,-.281,1.289,.514,.025,.625,'b2aa9c','Metal')
 for z in (1.332,1.612):
  f('Notice sheet',-1.866,-.289,z,.414,.017,.242,'f3f1e4')
  for dx in (-.193,.193):
   for dz in (.012,.231):
    entry.rod('Blue tape',(-1.866+dx-.042,-.322,z+dz-.034),
              (-1.866+dx+.042,-.322,z+dz+.034),.023,'2567ad','SmoothPlastic',False,.038)
  for j in range(4):
   f('Print line',-1.876,-.305,z+.033+j*.048,.301 if j<3 else .216,.017,.015,'93908a')

 porch(put,parts)

def porch(put,parts):
 # TowerMove2 and TowerMove3: warm rendered returns, deep joints, dark
 # metal trim and low clipped hedges. Spacing estimated from the pier bay.
 from commons_geometry import Site,xy
 from tower_court import shrub
 from plaza_landscape import tuft
 from random import Random
 s=Site(put,parts,O,U)
 rng=Random(13271)
 dark='3d3732'
 # Carry the sign on a recessed fascia and wrap it onto the two returns.
 s.box('Sign backing',0,-3.462,3.104,6.746,.094,.743,'364547','Metal')
 for z in (3.105,3.802):
  s.box('Sign frame',0,-3.559,z,6.735,.105,.044,'a99a7d','Metal')
 s.box('Canopy fascia',0,-3.486,3.263,10.947,.044,.333,'39726a','Metal')
 s.box('Drip trim',0,-3.519,3.578,10.994,.082,.053,'90b2a3','Metal')
 for side in (-1,1):
  s.box('Sign frame',side*3.333,-3.549,3.121,.066,.081,.709,'a99a7d','Metal')
  s.box('Soffit return',side*5.437,-1.727,3.263,.083,3.54,.35,'39726a','Metal')
  for z in (.517,2.613):
   s.box('Recess',side*3.119,-.248,z,3.412,.034,.036,'453d33')
   s.box('Reveal lip',side*3.119,-.271,z+.036,3.412,.081,.025,'b8a591')
  for x in (2.611,3.623):
   s.box('Render joint',side*x,-.244,.56,.026,.026,2.056,'605244')
  s.box('Lower reveal',side*3.068,-.256,.154,3.32,.068,.125,'584c3d')
  for x in (3.884,4.116):
   s.box('Lantern stile',side*x,-.583,2.302,.031,.036,.713,dark,'Metal')
  for z in (2.369,2.939):
   s.box('Lantern rail',side*4,-.582,z,.339,.046,.038,dark,'Metal')
  x=side*4.62
  for z,w,h,col in [(.608,1.015,.092,'caba9f'),(.698,.763,.049,'5d5143'),(3.06,.696,.057,'514638')]:
   s.box('Cut stone course',x,-2.92,z,w,w,h,col)
  for z in (1.473,2.265):
   s.box('Pier shadow line',x,-2.92,z,.657,.657,.024,'4c443b')
  # The planted return is visible through the open bay behind the pier.
  s.box('Sill shadow',side*4.618,-1.398,.558,.443,2.391,.037,'645748')
  s.box('Pale sill edge',side*4.617,-1.398,.635,.432,2.39,.031,'dfd3bd')
  for j in range(3):
   s.box('Stone joint',side*4.617,-.829-j*.571,.637,.436,.021,.032,'8f8270')
  # Layered foreground behind the low courtyard wall.
  for i in range(10):
   shrub(s,side*(5.24+.526*(i%2)),-.54-.487*(i//2),rng,rng.uniform(.81,1.17))
  for i in range(15):
   q=complex(side*(6.21+i*.239),-2.29+.41*i/14)
   shrub(s,*xy(q),rng,.82+rng.uniform(-.09,.06))
   if i%2==0:tuft(s,q.real,q.imag-.45,.1,rng,rng.uniform(.39,.71))
  # Paired recessed fins and deeper returns around the six dark bands.
  s.box('Bay shadow',side*2.325,-.503,3.69,.135,.189,20.658,'534537')
  s.box('Bay return',side*2.51,-.516,3.69,.257,.294,20.678,'a49179')
  s.box('Bay edge',side*2.412,-.653,3.68,.073,.068,20.71,'ddd1b8')
  for i in range(6):
   z=4.75+3.7*i
   s.box('Panel joint',side*3.52,-.329,z-.258,1.772,.056,.028,'594c3d')
   s.box('Canopy seam',side*(.21+i*.59),-1.891,7.264,.032,3.026,.022,'244e47','Metal')
  s.box('Canopy side trim',side*4.773,-1.839,7.182,.124,3.281,.312,'285c52','Metal')
  s.box('Lower clevis',side*3.3,-3.106,7.492,.182,.214,.226,'8c9385','Metal')
 for i in range(6):
  z=4.75+3.7*i
  s.box('Shadow head',0,-.494,z+(1.293 if i==5 else 1.72),4.5,.17,.084,'534f44','Metal')
  s.box('Sill flashing',0,-.586,z-.079,4.56,.095,.054,'b9b6a7','Metal')
 # Ribbed entry mat sits above the existing pavers, outside the sliding track.
 s.box('Threshold border',0,-1.003,.149,2.692,1.369,.021,'55554c','Metal')
 s.box('Recessed mat',0,-1.003,.167,2.622,1.304,.019,'373a37','Fabric')
 for i in range(17):
  s.box('Mat rib',0,-.402-.075*i,.182,2.581,.019,.016,'52544c','Fabric')

def selector(put,parts,h,f):
 # Functional destination controls are illustrative. No floor-specific residents.
 from details import kit
 p,*_=kit(put,parts,O,U,h)
 def trim(name,x,z,w,t,col,depth=15.15,d=.068):
  p(name,x,depth,z,w,d,t,col,'Metal',CanCollide=False)
 def label(txt,col):
  parts[-1]['Children']=[dict(ClassName='SurfaceGui',Name='Legend',Properties={'Face':'Back','CanvasSize':[max(96,len(txt)*38),96]},Children=[dict(ClassName='TextLabel',Name='Floor',Properties=dict(Text=txt,TextScaled=True,TextColor3=col,BackgroundTransparency=1,Size={'UDim2':[[1,0],[1,0]]},Font='GothamBold'))])]
 for side in (-1,1):
  trim('Lift channel',side*1.078,.15,.063,2.39,'b0afa9',15.325)
  trim('Lift strike',side*.036,.15,.029,2.378,'545859',15.33,.031)
  trim('Lift sill',side*.522,.151,1.028,.032,'393f40',15.284,.213)
  trim('Call bezel',side*1.27,1.163,.303,.435,'575b5c',15.38,.093)
 trim('Lift lintel',0,2.469,2.224,.081,'c2c1b8',15.322)
 # Left-side wall panel, forward of the landing battens.
 trim('Floor console',-2.207,.895,1.185,1.382,'b0aca5',15.275,.157)
 trim('Floor inset',-2.207,.932,1.104,1.297,'292e32',15.183)
 trim('Floor title',-2.207,1.956,.972,.208,'252a2e',15.135,.032)
 label('SELECT FLOOR',[.99,.82,.42])
 for level,(col,row) in enumerate(((1,0),(0,1),(1,1),(2,1),(0,2),(1,2),(2,2)),1):
  here=level==f+1
  p('Select floor '+str(level),-2.207+(col-1)*.342,15.094,.989+.319*row,.295,.112,.276,'edc357' if here else '535b5e','Metal',CanCollide=False,CanQuery=True)
  label('L' if level==1 else str(level),[.1,.12,.14] if here else [.97,.97,.93])
  if not here:
   parts[-1]['Children'].append(dict(ClassName='ClickDetector',Name='Destination',Properties=dict(MaxActivationDistance=13)))

def lake_print(s,evening):
 # Original paired landscapes. View from positive Y, silhouettes sit off the mat.
 import random
 rng=random.Random(122+int(evening))
 b=s.box
 b('Shadow frame',0,0,1.013,2.966,.079,1.641,'513b31','Wood')
 b('Cotton mat',0,.042,1.053,2.882,.027,1.557,'faeed4')
 sky,water,grass,sun=('e2a174','956657','453f40','ffe2aa') if evening else ('a6c7c8','62838b','284849','fff4ce')
 b('Sky',0,.059,1.717,2.65,.017,.781,sky)
 b('Lake',0,.06,1.174,2.65,.017,.55,water)
 x=.58 if evening else -.52
 s.rod('Sun',(x,.068,2.021),(x,.088,2.021),.401,sun,'SmoothPlastic')
 for j in range(7):
  b('Reflection',x+rng.uniform(-.055,.055),.081,1.645-.064*j,rng.uniform(.117,.39),.018,.021,sun)
 for j in range(18):
  a=-1.251+j*.147
  h=rng.uniform(.041,.207)*(.473+abs(a-x)*.51)
  s.ball('Distant shore',a,.107,1.726,.181,.031,h*1.9,grass,'SmoothPlastic')
 for pos,h,lean in [(-1.053,.685,.065),(-.812,.481,.151),(1.068,.362,-.049)]:
  if not evening:pos,lean=-pos,-lean
  a=pos+lean
  z=1.663+h
  s.rod('Palm silhouette',(pos,.123,1.659),(a,.123,z),.037,grass,'SmoothPlastic')
  for j in (-3,-2,-1,1,2,3):
   p=(a+j*.043,.124,z+.132-.038*abs(j))
   s.rod('Fan',(a,.124,z),p,.032,grass,'SmoothPlastic')
   s.rod('Fan',p,(a+.071*j,.124,z+.138-.072*abs(j)),.035,grass,'SmoothPlastic')

def lobby_finish(s):
 from commons_geometry import polar
 from union_space import broadleaf
 b=s.box
 walnut='815537';bronze='504337';brass='ba955b';cream='f8eacf'
 for side in (-1,1):
  lake_print(s.child(side*10.274,7.55,side*1j),side==1)
  for i,(x,y,r,h) in enumerate([(3.02,2.16,.357,1.569),(9.727,10.428,.316,1.84),(9.817,5.121,.29,1.396)]):
   broadleaf(s,x*side,y,.15,r,h,'ada38e',i+side*7)
  for y in (5.75,8.78):
   x=4.7*side
   for z,d,col in ((.369,.067,brass),(3.214,.079,bronze),(3.28,.139,walnut)):
    b('Pier collar',x,y,z,.673,.673,d,col,'Metal')
   for t in (-1,1):
    b('Pier joint',x+t*.224,y-.299,.436,.024,.024,2.791,'62462f','Wood')
   b('Sconce plate',x,y-.308,1.531,.21,.046,.614,bronze,'Metal')
   b('Opal sconce',x,y-.366,1.592,.124,.106,.482,'ffebbb','Neon')
   for z in (1.557,2.06):b('Brass shade',x,y-.37,z,.182,.154,.047,brass,'Metal')
  # Stone joints stop at the recessed entrance runner.
  for j in range(8):
   b('Floor joint',side*6.18,1.177+j*1.483,.15,8.215,.018,.015,'bfb7a8')
  for j in range(5):
   b('Floor joint',side*(3.492+j*1.483),6.631,.149,.018,10.905,.015,'bfb7a8')
  for y in (3.043,6.33,9.617,12.904):
   b('Border key',side*1.952,y,.176,.151,.151,.016,bronze,'Marble',axis=polar(.7854))
 for j in range(9):b('Runner joint',0,2.46+j*1.347,.168,3.89,.021,.015,'c5b7a6','Marble')
 for j in range(14):b('Mat rib',0,.478+j*.121,.203,3.16,.03,.015,'50514d','Fabric')
 # Light washed reception alcove, desk and brass reveals.
 for side in (-1,1):
  for i in range(5):
   b('Wall slat',-6.86+side*(1.32+.107*i),10.459,1.128,.061,.078,2.24,walnut,'Wood')
  x=-6.86+side*1.163
  s.cylinder('Suspension',x,9.318,2.596,.023,.853,bronze)
  s.cylinder('Lampholder',x,9.318,2.502,.082,.112,brass)
  s.ball('Milk glass',x,9.318,2.37,.316,.316,.316,'ffe9b9','Neon')
  s.cylinder('Cap',x,9.318,2.455,.273,.078,brass)
 b('Stone upstand',-6.86,8.877,.157,4.467,.12,.123,'554e48','Marble')
 b('Desk inlay',-6.86,8.842,1.109,4.464,.103,.052,brass,'Metal')
 b('Concealed strip',-6.86,8.856,1.154,4.466,.047,.031,'ffe2a5','Neon')
 b('Pen cup',-6.21,9.454,1.279,.11,.11,.129,bronze,'Metal')
 for j in range(3):s.rod('Pen',(-6.241+.032*j,9.455,1.369),(-6.26+.047*j,9.457,1.491+.019*j),.016,'b89459')
 broadleaf(s,-5.144,9.229,1.277,.154,.58,'786147')
 # Pattern woven in fields, not overlaid decals. Elevations stay below seating.
 b('Wool rug',7.45,8.71,.15,4.76,4.11,.029,'46595a','Fabric')
 for j in range(15):
  for k in range(4):
   c=('777f76','647270','556c6e','817e6f','536467','8e9181')[(j*7+k*2+j*k)%6]
   b('Weave',5.353+j*.299,7.309+k*.934,.172,.295,.927,.016,c,'Fabric')
 for side in (-1,1):
  for off,w,col in [(0,.045,'b69263'),(.081,.02,cream)]:
   b('Selvedge',7.45+side*(2.25-off),8.71,.178,w,3.859,.017,col,'Fabric')
   b('Selvedge',7.45,8.71+side*(1.908-off),.178,4.511,w,.017,col,'Fabric')
  # Sofa and paired lounge chairs face each other across the low table.
  x=7.71+side*.771
  b('Throw pillow',x,7.551,.559,.356,.193,.342,'cba668' if side==1 else 'b0b7a4','Fabric',axis=polar(-side*.293))
  b('Arm cap',7.71+side*1.016,7.46,.756,.144,.84,.037,walnut,'Wood')
  t=s.child(7.599+side*.839,10.095,-polar(-side*.239))
  for u in (-1,1):
   for v in (-1,1):
    t.rod('Tapered leg',(u*.381,v*.344,.186),(u*.308,v*.302,.476),.051,walnut,'Wood',False)
   t.box('Chair arm',u*.363,0,.45,.112,.764,.293,'ab714d','Fabric')
   t.box('Arm top',u*.363,0,.733,.116,.772,.045,walnut,'Wood')
  t.box('Seat cushion',0,.027,.438,.62,.674,.159,'b98059','Fabric',cls='Seat',solid=True)
  t.rod('Inclined back',(0,-.271,.421),(0,-.423,1.144),.145,'ae734f','Fabric',False,.725)
  t.box('Cushion welt',0,.366,.529,.617,.026,.022,'dcad7a','Fabric')
  for y in (8.571,9.109):b('Steel foot',7.636+side*.633,y,.182,.042,.044,.381,bronze,'Metal')
  b('Sled rail',7.636+side*.633,8.84,.189,.042,.589,.032,bronze,'Metal')
 b('Magazine shelf',7.636,8.84,.304,1.257,.53,.042,walnut,'Wood')
 b('Walnut top',7.636,8.84,.551,1.463,.752,.066,'9b6742','Wood',solid=True)
 for j,c in enumerate(('345159','f4e6c7','a95d41')):
  b('Book',7.336,8.871,.618+.036*j,.317,.261,.035,c,axis=polar(.1*j))
 broadleaf(s,7.981,8.838,.619,.132,.401,'ded0ba')
 x,y=9.224,7.556
 s.cylinder('Lamp base',x,y,.188,.441,.056,bronze)
 s.cylinder('Floor standard',x,y,.237,.038,1.371,brass)
 lamp=s.cylinder('Fabric shade',x,y,1.49,.514,.397,'ffedc9','Neon')
 lamp['Children']=[dict(ClassName='PointLight',Name='Reading light',Properties=dict(Brightness=.61,Range=12,Color=[1,.861,.704]))]
 for z in (1.487,1.874):s.cylinder('Shade binding',x,y,z,.522,.022,brass)
