-- Compare the exact ordered waypoints, independently of vertex renumbering.
local route=require(game.ReplicatedStorage.Route)
local stops=require(game.ReplicatedStorage.Tour).stops
local hash,count=0,0
for i=2,13 do
 local s=stops[i-1]
 local path=route(Vector3.new(s.point[1],s.ground+5,s.point[2]),stops[i].node)
 for _,v in path do
  for _,n in {v.X,v.Y,v.Z} do
   hash=(hash*257+math.round(n*10000))%4294967291
  end
  count+=1
 end
end
return {count=count,hash=hash}
