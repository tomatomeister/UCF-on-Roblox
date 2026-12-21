-- Edit mode. Verify the compiled place, including support directly underneath the paint.
local root=workspace.Campus
local paint,cars,curbs=0,0,0
local bad={}
local p=RaycastParams.new()
p.RespectCanCollide=true
for _,part in root:GetDescendants() do
 if part.Name=="Stall" and part:IsA("Part") then
  paint+=1
  assert(not part.CanCollide and not part.CastShadow)
  for _,side in {-.47,0,.47} do
   local pt=part.Position+part.CFrame.LookVector*part.Size.Z*side
   local hit=workspace:Raycast(pt+Vector3.yAxis*.35,-Vector3.yAxis*.55,p)
   if not hit or hit.Instance.Name~="Section" or math.abs(hit.Position.Y-pt.Y)>.095 then
    if #bad<12 then table.insert(bad,{tostring(pt),hit and hit.Instance.Name or "gap"}) end
    break
   end
  end
 elseif part.Parent==root.Parking then
  if part.Name=="Body" then assert(part.CanCollide) cars+=1 end
  if part.Name=="Island curb" then curbs+=1 end
 end
end
return {paint=paint,cars=cars,curbs=curbs,bad=bad}
