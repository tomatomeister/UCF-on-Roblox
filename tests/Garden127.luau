local g=workspace.Campus.CommunityGarden
local totals={['Garden soil']=11,['Arch segment']=64,['Banana stalk']=6,['Garden leaf']=598,['Growing row']=7,['Planter wall']=44}
for _,p in g:GetChildren() do
 if totals[p.Name] then totals[p.Name]-=1 end
end
for name,n in totals do assert(n==0,name..' difference '..n) end
local cf=g:FindFirstChild('Mulch walk').CFrame
local params=RaycastParams.new()
params.RespectCanCollide=true
for _,offset in {-1.5,0,1.5} do
 local start=cf:PointToWorldSpace(Vector3.new(-32,3.9,offset))
 local hit=workspace:Raycast(start,cf.RightVector*63,params)
 assert(not hit,hit and hit.Instance.Name)
end
return '11 raised beds, 2 arches, 7 rows and 3 path checks passed'
