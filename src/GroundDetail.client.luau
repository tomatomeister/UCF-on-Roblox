local storage=game:GetService("ReplicatedStorage")
local grounds=workspace:WaitForChild("Campus"):WaitForChild("MemoryMall")
local bind=require(storage:WaitForChild("OutdoorFinishes"))
bind(workspace.Campus:WaitForChild("TowerCourt"),require(storage:WaitForChild("TowerGround")),false)
bind(workspace.Campus:WaitForChild("UnionGrounds"),require(storage:WaitForChild("UnionGround")),false)
bind(grounds,require(storage:WaitForChild("MallGround")),false)
bind(workspace.Campus:WaitForChild("KnightsPlaza"),require(storage:WaitForChild("PlazaGround")),false)
-- Building models can stream out and back in. Attach only when the saved
-- floor marker is present, even when the player visits from another district.
local buildings=workspace.Campus:WaitForChild("Buildings")
local courts=require(storage:WaitForChild("ArenaGround"))
local chairs=require(storage:WaitForChild("ArenaChairs"))
local emblem=require(storage:WaitForChild("UnionEmblem"))
local seen=setmetatable({}, {__mode="k"})
local function buildingDetails(obj)
 if obj and obj.Name=="a308490528" and not seen[obj] then
  seen[obj]=true
  task.defer(emblem,obj,false)
  return
 end
 if obj and obj.Name=="a315876460" and not seen[obj] then
  seen[obj]=true
  bind(obj,courts,false)
  task.defer(chairs,obj,false)
 end
end
buildings.ChildAdded:Connect(buildingDetails)
buildingDetails(buildings:FindFirstChild("a315876460"))
buildingDetails(buildings:FindFirstChild("a308490528"))
