-- Run in Edit. Compare generated elevation data with the actual collision surfaces.
local root=workspace.Campus
local params=RaycastParams.new()
params.FilterType=Enum.RaycastFilterType.Include
params.FilterDescendantsInstances={root.Ground,root.Ways,root.Surfaces,root:FindFirstChild("ReflectingPond"),root:FindFirstChild("MemoryMall"),root:FindFirstChild("KnightsPlaza"),root:FindFirstChild("Plaza"),root:FindFirstChild("TowerCourt"),root:FindFirstChild("UnionGrounds")}
local graph={}
for line in require(game.ReplicatedStorage.Network):gmatch("[^\n]+") do
 local f=string.split(line,",")
 local p=Vector3.new(tonumber(f[1]),tonumber(f[3]),tonumber(f[2]))
 table.insert(graph,{p,f})
end
local samples,errors,missing,hi,lo=0,0,0,-999,999
local reports={}
local function check(p)
 samples+=1
 local hit=workspace:Raycast(p+Vector3.yAxis*4,-Vector3.yAxis*9,params)
 if not hit then missing+=1 return end
 local d=hit.Position.Y-p.Y
 hi=math.max(hi,d) lo=math.min(lo,d)
 if d<-.38 or d>.65 then
  errors+=1
  if #reports<4 then table.insert(reports,{tostring(p),hit.Instance.Name,d}) end
 end
end
for i,r in graph do
 check(r[1])
 for j=4,#r[2] do
  local k=tonumber(r[2][j])
  if k>i then check((r[1]+graph[k][1])/2) end
 end
end
return {min=lo,max=hi,missing=missing,errors=errors,samples=samples,examples=reports}
