-- Check saved geometry and base collision independently of optional client materials.
local mall=workspace.Campus.MemoryMall
local stops=require(game.ReplicatedStorage.Tour).stops
local site=stops[132]
assert(site.name=="Veterans Commemorative Site" and stops[5].name=="Memory Mall")
local counts={}
local total,anchors=0,0
for _,p in mall:GetChildren() do
 counts[p.Name]=(counts[p.Name] or 0)+1
 if p.Name=="Flagstaff" then total+=p.Size.X end
 if p.Name:sub(1,6)=="Finish" then
  anchors+=1
  assert(not p.CanCollide and not p.CanQuery and p.Transparency==1)
 end
end
for name,n in {["Flagstaff"]=8,["White star"]=50,["Folded cloth"]=195,["Raked marble face"]=5,
 ["Silver dome"]=13,["Compass pavers"]=4,["Charging pedestal"]=6,["Mall seat"]=34,["Memorial seat"]=8,["Mall post"]=31} do
 assert(counts[name]==n,name)
end
assert(anchors==17)
assert(math.abs(total/3.57-24.384)<.001)
local opts=RaycastParams.new()
opts.RespectCanCollide=true
local function at(x,y)
 local h=math.sqrt(.891^2+.454^2)
 return Vector3.new(53+(.891*x+.454*y)/h,.245+1.88,-172+(.454*x-.891*y)/h)*3.57
end
local errors={}
local samples=0
for _,segment in {
 {0,-34,0,28,335},{-40,-36,-38.51,71.1,109},{37.99,-31,37.4,76.66,109},
 {-26.74,97.24,-27.48,204.43,138},{28.14,99.31,26.2,207.53,138},
 {-16.65,226.25,-15.37,326.36,138},{14.5,227.1,16.07,330,138},
 {-31,86.3,32,85.6,84},{-22,214,20,215.6,54}} do
 local a,b=at(segment[1],segment[2]),at(segment[3],segment[4])
 for k=0,segment[5] do
  local v=a:Lerp(b,k/segment[5])
  if segment[5]==335 and (v-at(.68,1.85)).Magnitude<7.9*3.57 then continue end
  local hit=workspace:Raycast(v,-Vector3.yAxis*11,opts)
  samples+=1
  if not hit or hit.Distance<5.75 or hit.Distance>7.42 then
   if #errors<10 then table.insert(errors,{tostring(v),hit and hit.Instance.Name or "gap"}) end
  end
 end
end
return {anchors=anchors,parts=#mall:GetChildren(),seats=counts["Mall seat"]+counts["Memorial seat"],poleMetres=total/3.57,samples=samples,issues=errors}
