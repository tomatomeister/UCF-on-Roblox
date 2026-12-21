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
