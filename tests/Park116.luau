local b=workspace.Campus.Buildings
local function verify(model,targets)
 for _,part in model:GetChildren() do
  if targets[part.Name] then
   assert(part.Anchored,part.Name)
   if part.Name=="Club deck" or part.Name=="Lower terrace" then assert(part.CanCollide) end
   targets[part.Name]-=1
  end
 end
 for key,n in pairs(targets) do assert(n==0,key.." difference "..n) end
end
verify(b.a315876490,{['Lower terrace']=55,['Club deck']=4,['Press canopy']=3,['Aisle rail']=10,['Dugout canopy']=2})
verify(b.a1839585488,{['Lobby door']=1,['Brick pier']=15,['Arrival walk']=11})
verify(b.a315870026,{['Wood arm cap']=24,['Striped pillow']=84,['Corner table']=12,['Living blind']=216})
verify(workspace.Campus.Surfaces,{['Base bag']=3,['Foul pole']=2,['Home plate']=1})
return 'Ballpark, hotel and apartment checks passed'
