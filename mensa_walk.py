"""Local registration of the sidewalk around Garage E on Mensa Lane.
The OSM walking line runs into the stair tower. Preserve the building footprint.
Position the path on the concrete apron seen in April 2026 Street View.
"""
from residence import O,U
from commons_geometry import xy
from shapely.geometry import LineString
# World-space southwest corner and longitudinal direction.
E=422.8736480213+466.997814394j
A=.999976712856-.006824496006j
def local(p):
 return (E+A*p-O)/U

walk={
 13019259856:-.687+6.341j,
 13019259857:-1.048+1.334j,
 13019259858:-.862-.812j,
 4725148053:6.428-1.111j,
 13019259859:7.068-1.06j,
 13019259860:11.411-.946j,
}
# Insert additional turns between mapped nodes to go around the plinth.
side=[.384+6.521j,walk[13019259856],-.797+4.523j,walk[13019259857],walk[13019259858],.221-1.139j,3.377-1.171j,*list(walk.values())[3:]]
outside={2188618375:-10.153-.942j,2188618373:-8.239-5.37j,2188618327:-4.62-8.547j}
def adjusted(points):
 adj=list(points)
 adj[2:5]=[xy(E+A*z) for z in outside.values()]
 return LineString(adj)
def rel(points):return [xy(local(z)) for z in points]
def register(paths):
 w=paths['w479401356']
 pts=list(w.coords)
 pts[2:5]=rel(outside.values())
 paths['w479401356']=LineString(pts)
 w=paths['w1416775259']
 paths['w1416775259']=LineString([w.coords[0],*rel(side[1:]),*list(w.coords)[7:]])
 w=paths['w479401358']
 paths['w479401358']=LineString([*list(w.coords)[:-1],*rel([walk[4725148053]])])
 return paths

def bend(road):
 pts=list(road.coords)
 assert abs(complex(*pts[9])-(2.48-76.6j))<.09
 # Smooth the mapped corner. The regular road used to run under the stairwell.
 arc=[-4.35+5.78j,-4.853+4.44j,-5.083+3.1j,-5.169+1.249j,-5.14-.034j,-4.927-1.382j,
      -4.474-2.618j,-3.736-3.657j,-2.802-4.365j,-1.634-4.829j,-.274-4.981j,1.04-5.012j,5.29-4.991j,10.56-5.061j]
 return LineString([*pts[:9],*rel(arc),*pts[13:]])

# The last two bends in w1416775261 run through the southeast stairwell.
# Keep a full sidewalk width outside its south face, then rejoin the trace.
east_walk={
 13019259865:484.882+469.837j,
 13019259866:489.996+469.557j,
 13019259867:490.421+466.567j,
 1701655488:503.055+466.593j,
 13019259869:506.54+468.032j,
}
def east_sidewalk(points):
 return LineString([points[0],*map(xy,east_walk.values()),points[-1]])
