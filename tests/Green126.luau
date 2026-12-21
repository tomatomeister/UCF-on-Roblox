local greenhouse=workspace.Campus.Buildings.a2852180376
local counts={['Plant pot']=66,['Vent pane']=36,['Entry post']=2,['Roof rafter']=38,['Glass roof']=2,['Propagation bench']=4}
local floor
for _,v in greenhouse:GetChildren() do
 if counts[v.Name] then counts[v.Name]-=1 end
 if v.Name=='Greenhouse paving' then floor=v end
end
for k,n in counts do assert(n==0,k..' delta '..n) end
local params=RaycastParams.new()
params.RespectCanCollide=true
for _,x in {-2.1,0,2.1} do
 local start=floor.CFrame:PointToWorldSpace(Vector3.new(x,4,30))
 local hit=workspace:Raycast(start,floor.CFrame.LookVector*47,params)
 assert(not hit,hit and hit.Instance.Name)
end
return 'Frame, 66 pots and three entrance rays passed'
