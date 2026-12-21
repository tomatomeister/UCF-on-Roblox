local buildings=workspace.Campus.Buildings
local function count(model,name)
 local n=0
 for _,item in model:GetChildren() do
  if item.Name==name then
   assert(item.Anchored and not item.CanCollide,name)
   n+=1
  end
 end
 return n
end
local stadium=buildings.a4228005
assert(count(stadium,'Roth deck')==4)
assert(count(stadium,'Tower slit')==14)
assert(count(stadium,'West sun fin')==33)
assert(count(stadium,'Yard plaque')==18)
assert(count(stadium,'Hash')==320)
assert(count(buildings.a2698113458,'Track press cabin')==1)
return 'Tower facade, field markings and track press cabin passed'
