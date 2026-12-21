local b=workspace.Campus.Buildings
local function tally(m,name)
 local n=0
 for _,p in m:GetChildren() do
  if p.Name==name then
   assert(p.Anchored and not p.CanCollide,name)
   n+=1
  end
 end
 return n
end
local tower=b.a315870026
assert(tally(tower,"Bedroom door leaf")==12)
assert(tally(tower,"Sham band")==96)
assert(tally(tower,"Wing light")==132)
assert(tally(b.a309479674,"Preschool entry")==1)
assert(tally(b.a922992000,"Industrial transom")>0)
assert(tally(b.a542581700,"Pool shade")>0)
return "Door clearance, bedding, wing glazing and exterior counts passed"
