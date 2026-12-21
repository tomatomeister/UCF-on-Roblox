local t=workspace.Campus.Buildings.a315870026
local required={['Botanical frame']=12,['Linen print']=12,Petal=168,['Pillow crown']=24,['Bedroom rocker']=12,['Throw fringe']=56,['Door strike']=12,['Red wall box']=12}
local walls={}
local art={}
for _,v in t:GetChildren() do
 if required[v.Name] and (v.Name~='Throw fringe' or v.Material~=Enum.Material.Fabric) then
  assert(v.Anchored and not v.CanCollide and not v.CanQuery,v.Name)
  required[v.Name]-=1
 end
 if v.Name=='Party wall' then table.insert(walls,v) end
 if v.Name=='Botanical frame' then table.insert(art,v) end
end
for key,n in required do assert(n==0,key..' delta '..n) end
for _,v in art do
 local hit=false
 for _,wall in walls do
  local q=wall.CFrame:PointToObjectSpace(v.Position)
  local gap=math.abs(q.X)-(v.Size.X+wall.Size.X)*.5
  if math.abs(q.Y)<wall.Size.Y/2 and math.abs(q.Z)<wall.Size.Z/2 and math.abs(gap)<.03 then hit=true end
 end
 assert(hit,'print detached')
end
return '12 Bedroom A wall sets and 24 pillow covers passed'
