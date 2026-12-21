"""Exterior rhythms estimated from UCF map photographs. All bays remain closed."""
towers={'a315870008','a315876466','a315876468'}
brick={'a308490434':'996449','a308490428':'976349','a308490446':'a57a60','a309480022':'a35d40','a308490422':'995240','a308490516':'794938'}
def dress(part,i,a,b,count):
 L=abs(b-a);u=(b-a)/L;p=(a+b)/2
 def add(name,q,h,w,d,t,col,m='Concrete'):
  part(name,q,h,(w,d,t),col,m,u,CanCollide=False)
 tower=i in towers
 if tower:
  add('Stone quoins',a,count*1.85,.48,count*3.7,.49,'f6e8d3')
  add('Cornice',p,count*3.7-.47,L,.28,.64,'fff2dc')
  add('Brick plinth',p,.46,L,.92,.39,'975543','Brick')
  # The broad center bay faces the court. Stay inside the existing wall footprint
  # for collision purposes. These are closed exteriors, so there is no prompt.
  core=(i=='a315876466' and abs(p-(168.4+667j))<.6 or
        i=='a315876468' and abs(p-(257.7+843.1j))<.6 or
        i=='a315870008' and abs(p-(413+399j))<1.3)
  if core:
   out=-1j*u
   for side in (-1,1):
    add('Clay fin',p+u*side*3.69+out*.24,13.1,3.56,26.2,.69,'b9664d')
    add('Cream edge',p+u*side*5.38+out*.6,13.1,.22,26.2,.14,'fce7c6')
    add('Reveal',p+u*side*2.01+out*.62,13,.24,26,.11,'fce7c6')
   add('Crown',p+out*.3,26.24,11.54,.46,1.19,'fcebd4')
   add('Parapet',p+out*.28,25.21,4.28,1.66,.52,'b9664d')
   add('Stone accent',p+out*.61,25.21,1.17,.84,.09,'f8e3c6')
   for f in range(7):
    h=1.84+f*3.7
    add('Lobby glass',p+out*.26,h,3.86,2.88 if not f else 2.21,.12,'233f4c','Glass')
    for m in [-1,0,1]:add('Bronze muntin',p+out*.35+m*u*.958,h,.057,2.88 if not f else 2.25,.09,'9c9381','Metal')
    if f<6:add('Ivory spandrel',p+out*.34,h+1.85,3.85,1.51,.16,'f8e7d4')
   for h,w,d in [(3.44,9.6,2.4),(7.06,4.45,1.04)]:
    add('Canopy',p+out*(d/2+.25),h,w,.28,d,'276b65','Metal')
    add('Drip edge',p+out*(d+.24),h-.14,w,.12,.12,'23504c','Metal')
   for side in (-1,1):
    add('Stone pier',p+side*u*3.89+out*2.13,1.67,.54,3.34,.53,'eddbc7')
   if L<15:return
  n=max(1,round(L/3.65))
  for j in range(n):
   q=a+u*L*(j+.5)/n
   if core and abs(q-p)<6.6:continue
   w=min(1.67,L/n*.52)
   if j%4==2 and n>=5:
    add('Clay bay',q,count*1.85,L/n*.96,count*3.7-.22,.37,'bc7960')
   for f in range(count):
    h=f*3.7+1.92
    add('Window reveal',q,h,w+.22,2.05,.435,'efe1cb')
    add('Bronze sash',q,h,w,1.83,.46,'29404a' if (j+f)%5 else '425964','Glass')
    add('Meeting rail',q,h+.22,w,.067,.49,'c6bab0','Metal')
    if f==0 or (j%4==2 and f==count-1):
     add('Patina hood',q,h+1.09,w+.45,.19,1.31,'3b7975','Metal')
  return
 arcade=i in ('a308490434','a308490516','a308490446')
 n=max(1,round(L/(4.1 if arcade else 5.8)))
 for f in range(count):
  h=3.7*f+1.95
  w=L/n*(.74 if arcade else .92)
  add('Cast stone course',p,h+1.37,L,.31 if arcade else .122,.53,'e1d0b4')
  for j in range(n):
   q=a+u*L*(j+.5)/n
   d=2.78 if arcade and f==0 else 1.43
   add('Recessed glazing',q,h,w,d,.35,'304451' if arcade else '486172','Glass')
   for k in (-1,1):add('Vertical sash',q+k*u*w/6,h,.062,d,.408,'9e9787','Metal')
   if arcade and f==0:add('Arcade pier',q-u*L/n/2,1.77,.53,3.54,.79,'eadabe')
