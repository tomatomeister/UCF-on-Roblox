local tower=workspace.Campus.Buildings.a315870026
local wanted={['Troffer lens']=4,['Cushion roll']=4,['Leather cushion']=4,['Wall lettering']=2,['Back crown']=4,['Air return']=2,['Acoustic ceiling']=1}
for _,v in tower:GetChildren() do
 if wanted[v.Name] then
  assert(v.Anchored,v.Name)
  if v.Name=='Leather cushion' then
   assert(v:IsA('Seat') and v.CanCollide and not v.Disabled)
  else
   assert(not v.CanCollide,v.Name)
  end
  wanted[v.Name]-=1
 end
end
for k,v in pairs(wanted) do assert(v==0,k..' delta '..v) end
return 'Room 233 ceiling, seating and wall lettering passed'
