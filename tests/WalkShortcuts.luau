-- Client regression for legs changed by the two plaza corrections.
-- Use with Traverse.luau for a full circuit. A live test's report stays under LocalPlayer.
local stop=require(game.ReplicatedStorage.Tour).stops
local solve=require(game.ReplicatedStorage.Route)
local sum=0
for i=2,4 do
 local a,b=stop[i],stop[i+1]
 local path,distance=solve(Vector3.new(a.point[1],a.ground+4,a.point[2]),b.node)
 assert(#path>0 and distance<math.huge)
 sum+=distance/3.57
end
assert(math.abs(sum-1618.0)<1)
return sum
