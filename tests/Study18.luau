local b=workspace.Campus.Buildings
local function tally(m,name)
 local n=0
 for _,p in m:GetChildren() do
  if p.Name==name then
   assert(p.Anchored and not p.CanCollide)
   n+=1
  end
 end
 return n
end
local roofs=tally(b.a308490634,"Hipped stair cap")
assert(roofs==20,tostring(roofs))
assert(tally(b.a319837382,"Arcade pier")==7)
assert(tally(b.a319837332,"Library curtain glass")>=20)
return "Four garage roofs, theatre arcade and reading center checked"
