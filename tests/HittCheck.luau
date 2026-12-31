-- Edit. Numbering, seating capacity, deck continuity, basement water exclusion.
local lib=workspace.Campus.Buildings.a308490548
local guide=require(game.ReplicatedStorage.HittGuide)
local within=require(game.ReplicatedStorage.BuildingAt)
local origin=CFrame.new(-571.2,1.40658,746.13,.8660254,0,-.5,0,1,0,.5,0,.8660254)
local function at(x,y,f) return origin:PointToWorldSpace(Vector3.new(x,(f-2)*3.7+1.07,-y)*3.57) end
local covers=RaycastParams.new()
covers.FilterType=Enum.RaycastFilterType.Include
covers.FilterDescendantsInstances={workspace.Campus.Ground,lib,workspace.Terrain}
covers.RespectCanCollide=true
local faults={}
local seats=0
local doors=0
local lifts=0
local seating={["Reading seat"]=235,["Silent study seat"]=131,["Instruction 175 seat"]=40,["Meeting chair"]=24,["Solarium seat"]=58}
local types={}
local function check(flag,msg) if not flag and #faults<12 then table.insert(faults,msg) end end
for _,p in lib:GetChildren() do
 if seating[p.Name] then
  types[p.Name]=(types[p.Name] or 0)+1
  check(p:IsA('Seat') and p.Anchored,p.Name.." is not a fixed seat")
 end
 if p.Name=="Reading seat" then
  seats+=1
  local r=workspace:Raycast(p.Position-Vector3.yAxis*.41,-Vector3.yAxis*1.61,covers)
  check(r and r.Instance:IsDescendantOf(lib),"seat without floor "..tostring(p.Position))
  check(within(p.Position)==10,"seat outside footprint")
  check(p:IsA('Seat'),"inert seat")
 elseif p.Name=="Sliding entry" then
  doors+=1
  local label=guide(p.Position)
  check(label:find("FLOOR 2") and math.abs(p.Position.Y-6.408)<.2,"floor at "..tostring(p.Position))
 elseif p:FindFirstChild("Lift") then lifts+=1 end
end
local count=0
for f=1,5 do
 for _,v in {{0,34},{.45,39},{1.52,43},{-.35,55},{.3,68},{0,78},{.18,83},{1.474,90},{.014,101},{-.1,107}} do
  if f==5 and v[2]>44 then continue end
  local p=at(v[1],v[2],f)
  local label=guide(p)
  check(label:find("FLOOR "..f),"bad floor "..f)
  local r=workspace:Raycast(p,-Vector3.yAxis*4.6,covers)
  check(r and r.Instance:IsDescendantOf(lib) and math.abs(p.Y-r.Position.Y-3.82)<.33,f.." / "..v[2].." "..(r and r.Instance.Name or "void"))
  count+=1
 end
end
-- Crossing the gallery aisle must not register as entering the exhibit.
for _,stop in {{11.76,85.57,"Study booths"},{11.12,95.42,"Gallery · 403"},
 {14.61,95.42,"Gallery study area"},{19.92,101.09,"Gallery study area"},
 {3,97,"Solarium · 402"},{16.5,124,"Grant Reading Room · 405"}} do
 local _,room=guide(at(stop[1],stop[2],4))
 check(room==stop[3],"expected "..stop[3]..", got "..tostring(room))
end
check(seats==235,"capacity")
for name,num in seating do check(types[name]==num,name.." capacity") end
check(doors==4,"door count")
check(lifts==14,"lift controls")
return {errors=faults,seats=seats,entries=doors,samples=count,lifts=lifts,rooms=types}
