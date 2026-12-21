local b=workspace.Campus.Buildings
local function check(id,name,count)
 local n=0
 for _,v in b[id]:GetDescendants() do if v.Name==name then n+=1 end end
 assert(n==count,name.." "..n)
end
check('a2833561050','Band pier',10)
check('a2833561050','Band store',1)
check('a2833561050','Rehearsal light',15)
check('a542574632','Circular grille',1)
check('a542574628','Lab window',7)
check('a542574634','Roller door',4)
check('a619689180','Kiosk pier',2)
check('a319837326','Portico shaft',6)
return "Six studies checked"
