local models=workspace.Campus.Buildings
local function check(model,expected)
 for _,obj in model:GetChildren() do
  if expected[obj.Name] then
   expected[obj.Name]-=1
   if model==models.a609830006 then assert(not obj.CanCollide and not obj.CanQuery) end
  end
 end
 for name,n in expected do assert(n==0,name.." incorrect by "..n) end
end
check(models.a315870026,{["Leather cushion"]=4,["Lab carpet"]=80,["Lab canvas"]=1,["Task chair"]=2,["Lab bench"]=1})
check(models.a609830006,{["Entrance tread"]=3,["Stair post"]=6,["Rail slope"]=4,["Transom casing"]=1})
return 'Lab and east approach passed'
