local root=workspace.Campus.Buildings.a308490448
local st=require(game.ReplicatedStorage.Tour).stops[8]
local doorCount=0
local door,garden
for _,obj in root:GetChildren() do
 if obj.Name=="Sliding entry" then
  doorCount+=1
  if obj.Position.X< -800 then door=obj else garden=obj end
 end
end
assert(doorCount==2 and door and st.entry)
local a=Vector3.new(st.point[1],st.ground+4,st.point[2])
local b=Vector3.new(st.target[1],st.ground+4,st.target[2])
assert(a.X>b.X and math.abs(a.Z-b.Z)<.6 and math.abs(garden.Position.X-b.X)<.1)
local q=RaycastParams.new()
q.FilterType=Enum.RaycastFilterType.Exclude
q.FilterDescendantsInstances={garden,door}
q.RespectCanCollide=true
for _,x in {-1,0,1} do
 local v=workspace:Raycast(a+Vector3.zAxis*x,b-a-Vector3.xAxis*8,q)
 assert(not v,v and v.Instance.Name)
end
return {west=door.Open.ObjectText,garden=garden.Open.ObjectText,approach=(a-b).Magnitude/3.57}
