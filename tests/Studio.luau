-- Run in Studio Edit command bar. Uses the compiled navigation data.
local rs=game.ReplicatedStorage
local solve=require(rs.Route)
local stops=require(rs.Tour).stops
local root=workspace.Campus
local buildings=root.Buildings
local high={}
local clearance={}
local itinerary=0
local prev=Vector3.new(1271,0,-1810)
local overlaps=OverlapParams.new()
overlaps.RespectCanCollide=true
for i,s in stops do
 local path,d=solve(prev,s.node)
 assert(#path>0 and d<math.huge,s.name)
 local pt=Vector3.new(s.point[1],s.ground+6,s.point[2])
 assert((path[1]-pt).Magnitude<6,s.name)
 local hit=workspace:Raycast(pt+Vector3.yAxis*120,-Vector3.yAxis*135)
 if not hit or math.abs(hit.Position.Y-s.ground)>1 then table.insert(high,{i,s.name,hit and hit.Instance.Name}) end
 local box=workspace:GetPartBoundsInBox(CFrame.new(pt),Vector3.new(3,8,3),overlaps)
 for _,v in box do
  if v:IsA('Part') then table.insert(clearance,{i,v.Name}) break end
 end
 if i<=13 then itinerary+=d end
 prev=pt
end
local count={Open=0,Lift=0}
for _,obj in buildings:GetDescendants() do
 if obj:IsA("ProximityPrompt") then count[obj.Name]+=1 end
end
return {stops=#stops,buildings=#buildings:GetChildren(),meters=math.round(itinerary/3.57),overhead=high,obstacles=clearance,prompts=count,instances=#root:GetDescendants()}
