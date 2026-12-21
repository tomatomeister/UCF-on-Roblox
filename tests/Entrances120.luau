local b=workspace.Campus.Buildings
local function check(m,name,n)
 for _,v in m:GetChildren() do if v.Name==name then n-=1 end end
 assert(n==0,name)
end
check(b.a1373670860,"Vestibule pull",4)
check(b.a1373670860,"Crown backing",13)
check(b.a2732683656,"Vent slat",8)
check(b.a2732683656,"Entry pier",2)
return "Entrance checks passed"
