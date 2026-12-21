-- Check paint over the parking surface and the continuous landing at Garage D.
local params=RaycastParams.new()
params.RespectCanCollide=true
local paint,curbs,paving=0,0,0
local function below(point)
 local hit=workspace:Raycast(point+Vector3.yAxis*.41,-Vector3.yAxis*.75,params)
 assert(hit,"Missing support near "..tostring(point))
 return hit
end
for _,item in workspace.Campus.Parking:GetChildren() do
 if item.Name=="Access hatch" or item.Name=="Access border" then
  paint+=1
  for _,f in {-.48,0,.48} do
   local p=item.Position+item.CFrame.RightVector*f*item.Size.X
   local hit=below(p)
   assert(hit.Instance.Name=="Section" and math.abs(p.Y-hit.Position.Y)<.14,tostring(p))
  end
 elseif item.Name=="Refuge curb" then
  curbs+=1
  assert(not item.CanCollide)
 elseif item.Name=="Refuge paving" then
  paving+=1
  assert(item.CanCollide)
 end
end
assert(paint==8 and curbs==12 and paving==1)
return {paint=paint,curbs=curbs,paving=paving}
