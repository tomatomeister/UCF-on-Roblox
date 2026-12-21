-- Studio Edit. Check components near each range in the 12 model kitchens.
local tower=workspace.Campus.Buildings.a315870026
local expected={['Kitchen drawer']=4,['Shaker door']=4,['Upper door']=6,['Bridge door']=1,['Burner ring']=20,['Drain flange']=2,['Sink bowl']=2,['Tap arch']=10}
local ovens,parts={},{}
for _,item in tower:GetChildren() do
 if item.Name=='Oven' then table.insert(ovens,item) end
 if expected[item.Name] then table.insert(parts,item) end
end
assert(#ovens==12)
for _,oven in ovens do
 local counts={}
 for _,p in parts do
  local pos=oven.CFrame:PointToObjectSpace(p.Position)/3.57
  if pos.Y>-.5 and pos.Y<2.1 and math.abs(pos.X)<2.6 and math.abs(pos.Z)<.6 then
   counts[p.Name]=(counts[p.Name] or 0)+1
   if p.Name=='Sink bowl' then assert(pos.Y<.3) end
   if p.Name=='Burner ring' then assert(p.CFrame.RightVector.Y>.999 and pos.Y>.49 and pos.Y<.53) end
  end
 end
 for name,n in expected do assert(counts[name]==n,name..' '..tostring(counts[name])) end
end
return '12 kitchen checks passed'
