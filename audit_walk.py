"""Verify every link at the exact rounding used by the Luau data."""
import csv,math
from heapq import heappush,heappop
from pathlib import Path
import shapely as s
from clearance import Clearance

def read_graph():
 rows=Path('src/Network.luau').read_text().splitlines()[1:-1]
 graph={};pos={};alt={}
 for i,row in enumerate(rows,1):
  x,z,y,*edges=row.split(',')
  pos[i]=(float(x)/3.57,-float(z)/3.57)
  alt[i]=float(y)/3.57
  graph[i]=list(map(int,edges))
 for a in graph:
  assert all(a in graph[b] for b in graph[a])
 return graph,pos,alt

def lengths(start):
 q=[(0,start)];dist={}
 while q:
  d,n=heappop(q)
  if n in dist:continue
  dist[n]=d
  for m in graph[n]:
   if m not in dist:heappush(q,(d+math.hypot(math.dist(pos[n],pos[m]),alt[n]-alt[m]),m))
 return dist

graph,pos,alt=read_graph()
links=[s.LineString([pos[n],pos[m]]) for n in graph for m in graph[n] if n<m]
bad,names=Clearance().check(links)
assert not bad,names
stops=list(csv.DictReader(open('destinations.csv')))
ids=[int(t.split('}')[0]) for t in Path('src/Tour.luau').read_text().split('node=')[1:]]
assert len(ids)==len(stops)==132 and len(lengths(ids[0]))==len(graph)
with open('walk.csv','w') as f:
 w=csv.writer(f);w.writerow(['origin','destination','meters','minutes_at_5_studs_per_sec','USGS_destination_m'])
 total=0
 for i in range(1,13):
  d=lengths(ids[i-1])[ids[i]]
  total+=d
  w.writerow([stops[i-1]['name'],stops[i]['name'],round(d,1),round(d*3.57/300,1),stops[i]['USGS_m']])
print(len(graph),'vertices',len(links),'clear edges',len(ids),'destinations',round(total,1),'m')
