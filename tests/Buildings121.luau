local b=workspace.Campus.Buildings
local function count(model,name,n)
 for _,p in model:GetChildren() do if p.Name==name then n-=1 end end
 assert(n==0,name)
end
local lab=b.a1113519478
count(lab,'Bay pier',3)
count(lab,'Letter tower',2)
count(lab,'Roof vent',4)
count(lab,'Window',0)
count(b.a613254396,'Standing seam',15)
count(b.a613254396,'Wall lamp',2)
return "Two elevations checked"
