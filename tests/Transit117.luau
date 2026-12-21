local b=workspace.Campus.Buildings
local function verify(model,targets)
 for _,part in model:GetChildren() do
  if targets[part.Name] then
   assert(part.Anchored)
   if part.Name=='Transit seat' then assert(part:IsA("Seat") and part.CanCollide) end
   targets[part.Name]-=1
  end
 end
 for key,n in pairs(targets) do assert(n==0,key.." difference "..n) end
end
for n=24,30,2 do
 verify(b["a29357790"..n],{["Barrel roof"]=14,["Arch rib"]=28,["Transit seat"]=6,["Transit masonry"]=n==30 and 0 or 4})
end
verify(b.a309480096,{['Red bay door']=2,['Bay window']=2,['Yellow bollard']=4,['Station roof slope']=2})
return '4 shelters, 24 seats and two apparatus bays checked'
