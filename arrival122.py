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
 f('Recessed call plate',1.89,-.267,1.024,.266,.066,.558,'aaa79c','Metal')
 f('Call legend',1.89,-.309,1.401,.176,.022,.128,'e3e7de','Glass')
 for z in (1.154,1.206,1.258,1.31):
  f('Speaker slot',1.89,-.311,z,.123,.021,.017,'5d605b','Metal')
 f('Call button',1.89,-.322,1.056,.071,.042,.068,'dedfd9','Metal')
 f('Entry notice',-1.866,-.258,1.289,.514,.045,.625,'443e39','Metal')
 for z in (1.332,1.612):
  f('Notice sheet',-1.866,-.289,z,.414,.017,.242,'f3f1e4')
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
