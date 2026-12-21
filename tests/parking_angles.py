import cmath,json,math,sys
for path in sys.argv[1:] or ['cache/rows06.json']:
 angles=[]
 for k,h,row in json.load(open(path)):
  v=[complex(c-x,d-y) for x,y,c,d in row]
  angles.extend(abs(math.degrees(cmath.phase(x/y))) for x,y in zip(v,v[1:]))
 print(path,len(angles),round(max(angles),3),sum(x>3 for x in angles))
