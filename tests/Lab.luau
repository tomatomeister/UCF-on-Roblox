-- Verify that small modeled screen and keyboard details survive the geometry exporter.
local counts={}
for _,item in workspace.Campus.Buildings.a315870026:GetChildren() do
 counts[item.Name]=(counts[item.Name] or 0)+1
end
for name,n in {["Lab desktop"]=2,["App window"]=2,["Key row"]=10,["Lab copier"]=1,["Scanner lid"]=1,["Document line"]=8} do
 assert(counts[name]==n,name)
end
return "Lab fittings passed"
