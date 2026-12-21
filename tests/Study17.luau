local b=workspace.Campus.Buildings
local function count(model,name)
 local n=0
 for _,p in model:GetChildren() do if p.Name==name then n+=1 end end
 return n
end
local t=b.a315870026
assert(count(t,"Central glass")==0 and count(t,"Courtyard slot")==6)
assert(count(t,"Canopy stay")==2 and count(t,"Roof rib")==31)
for _,m in {b.a309479642,b.a309479950} do
 assert(count(m,"Attic opening")>0 and count(m,"Standing seam roof")==2*count(m,"Attic opening"))
end
assert(count(b.a1654448016,"Cast roundel")>0)
assert(count(b.a319837340,"Arch shade")>0)
return "Courtyard, Libra, Nike and Garage C checked"
