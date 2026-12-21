local b=workspace.Campus.Buildings
local function verify(model,targets)
 for _,v in model:GetChildren() do
  if targets[v.Name] then
   assert(v.Anchored and not v.CanCollide,v.Name)
   targets[v.Name]-=1
  end
 end
 for label,n in pairs(targets) do assert(n==0,label) end
end
verify(b.a1216307586,{['Porch column']=8,Cupola=1,['Cupola louver']=7})
verify(b.a1216307588,{['Porch column']=4,Gable=22})
verify(b.a1216307590,{['Entry leaf']=2,['Porch column']=4})
verify(b.a315870026,{Fruit=60,['Flush ceiling light']=48,['Arm spindle']=120})
return 'Three frontages and 12 living rooms passed'
