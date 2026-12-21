local tower=workspace.Campus.Buildings.a315870026
local floors={}
local count=0
for _,v in tower:GetChildren() do
 local level=tonumber(v.Name:match("^Select floor (%d)$"))
 if level then
  assert(v.CanQuery and not v.CanCollide and v.Anchored)
  local key=math.floor(v.Position.Y/(3.57*3.7))+1
  floors[key]=floors[key] or {}
  assert(not floors[key][level])
  floors[key][level]=true
  assert((v:FindFirstChild('Destination')~=nil)==(level~=key))
  local start=v.Position+v.CFrame.ZVector*5
  local hit=workspace:Raycast(start,v.Position-start)
  assert(hit and hit.Instance==v,hit and hit.Instance.Name or v.Name)
  count+=1
 end
end
assert(count==49 and #floors==7)
return '49 panel labels and 42 active destinations checked'
