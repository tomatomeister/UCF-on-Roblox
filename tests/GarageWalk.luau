-- Check the outside of the southwest Garage E stair tower. These routes
-- previously shared asphalt or hit the facade. The crosswalks are separate.
local campus=workspace.Campus
local floor=RaycastParams.new()
floor.FilterType=Enum.RaycastFilterType.Include
floor.FilterDescendantsInstances={campus.TowerCourt}
floor.RespectCanCollide=true
local clearance=RaycastParams.new()
clearance.FilterType=Enum.RaycastFilterType.Include
clearance.FilterDescendantsInstances={campus.TowerCourt,campus.Buildings,campus.Botanical}
clearance.RespectCanCollide=true
local u=Vector3.new(.509,0,-.861).Unit
local base=CFrame.fromMatrix(Vector3.new(351.3566835,0,-509.6536464)*3.57,u,Vector3.yAxis)
local result={points=0,obstacles=0,unpaved=0,examples={}}
local function example(p,n)
 if #result.examples<5 then table.insert(result.examples,{p.X,p.Z,n}) end
end
for _,points in {
 {{-3.46,-71.79},{-6.246,-74.97},{-9.11,-78.852},{-10.035,-83.577},{-9.01,-89.69},{-8.74,-91.71},{-5.55,-90.94}},
 {{1.949,-89.386},{.362,-86.779},{-1.198,-84.035},{-1.46,-82.935},{.301,-81.694},{3.184,-80.307},{4.82,-79.48},{5.5,-80.317}}
} do
 local prev
 for _,pt in points do
  local target=base:PointToWorldSpace(Vector3.new(pt[1],1.33,-pt[2])*3.57)
  if prev then
   for _,h in {-1.4,0,1.4} do
    local hit=workspace:Spherecast(prev+h*Vector3.yAxis,1.27,target-prev,clearance)
    if hit then result.obstacles+=1 example(hit.Position,hit.Instance.Name) end
   end
   local steps=math.ceil((target-prev).Magnitude/.51)
   for i=0,steps do
    local p=prev:Lerp(target,i/steps)
    local hit=workspace:Raycast(p,-Vector3.yAxis*6,floor)
    if not hit or hit.Material==Enum.Material.Asphalt or hit.Position.Y<.33 then
     result.unpaved+=1 example(p,if hit then hit.Material.Name else "gap")
    end
    result.points+=1
   end
  end
  prev=target
 end
end
return result
