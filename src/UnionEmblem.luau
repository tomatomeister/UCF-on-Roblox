-- Merge the small relief pieces into one local mesh. Roblox can cull tiny
-- individual parts across the ballroom; the mesh preserves their silhouette.
-- The generated pieces remain available when editable meshes are unavailable.
local asset=game:GetService("AssetService")
local pieceName="Pegasus feature emblem"
local meshName="Pegasus relief"
local faces={{1,3,2,4},{5,6,7,8},{1,2,5,6},{3,7,4,8},{1,5,3,7},{2,4,6,8}}

local function makeMesh(bars,anchor)
 local allocated,mesh=pcall(asset.CreateEditableMesh,asset)
 if not allocated or not mesh then return end
 local ok,part=pcall(function()
  local origin=anchor.CFrame
  for _,bar in bars do
   local center=origin:PointToObjectSpace(bar.Position)
   local half=bar.Size/2
   local ids={}
   for z=-1,1,2 do
    for y=-1,1,2 do
     for x=-1,1,2 do
      table.insert(ids,mesh:AddVertex(center+Vector3.new(x*half.X,y*half.Y,z*half.Z)))
     end
    end
   end
   for _,f in faces do
    mesh:AddTriangle(ids[f[1]],ids[f[2]],ids[f[3]])
    mesh:AddTriangle(ids[f[2]],ids[f[4]],ids[f[3]])
   end
  end
  local center,size=mesh:GetCenter(),mesh:GetSize()
  for _,id in mesh:GetVertices() do mesh:SetPosition(id,mesh:GetPosition(id)-center) end
  local result,content=asset:CreateDataModelContentAsync(Content.fromObject(mesh))
  if result~=Enum.CreateContentResult.Success then return end
  local relief=asset:CreateMeshPartAsync(content,{CollisionFidelity=Enum.CollisionFidelity.Box,RenderFidelity=Enum.RenderFidelity.Precise})
  relief.Name=meshName
  relief.CFrame=origin*CFrame.new(center)
  relief.Size=size
  relief.Color=anchor.Color
  relief.Material=Enum.Material.SmoothPlastic
  relief.Anchored=true
  relief.CanCollide=false
  relief.CanQuery=false
  relief.CanTouch=false
  relief.CastShadow=false
  return relief
 end)
 mesh:Destroy()
 if ok then return part end
end

return function(building,preview)
 local pending,working=false,false
 local state={installed=false,pieces=0}
 local function refresh()
  if working or not building.Parent then return end
  local anchor,bars=nil,{}
  for _,bar in building:GetChildren() do
   if bar.Name==pieceName and bar:IsA("BasePart") then
    table.insert(bars,bar)
    if bar:FindFirstChild("EmblemPieceCount") then anchor=bar end
   end
  end
  state.pieces=#bars
  if not anchor or #bars~=anchor.EmblemPieceCount.Value then return end
  local relief=anchor:FindFirstChild(meshName)
  if not relief then
   working=true
   relief=makeMesh(bars,anchor)
   working=false
   if not relief then return end
   if anchor.Parent~=building then relief:Destroy() return end
   for _,bar in bars do
    if bar.Parent~=building then relief:Destroy() return end
   end
   relief.Parent=anchor
  end
  for _,bar in bars do
   if preview then bar.Transparency=1 else bar.LocalTransparencyModifier=1 end
  end
  state.installed=true
 end
 local function schedule(bar)
  if bar.Name~=pieceName or pending then return end
  pending=true
  task.delay(.25,function()
   pending=false
   refresh()
  end)
 end
 if not preview then
  building.ChildAdded:Connect(schedule)
  building.ChildRemoved:Connect(function(bar)
   if bar.Name~=pieceName or not bar:FindFirstChild("EmblemPieceCount") then return end
   for _,remaining in building:GetChildren() do
    if remaining.Name==pieceName and remaining:IsA("BasePart") then remaining.LocalTransparencyModifier=0 end
   end
   state.installed=false
  end)
  building.DescendantAdded:Connect(function(item)
   if item.Name=="EmblemPieceCount" and item.Parent then schedule(item.Parent) end
  end)
 end
 refresh()
 return state
end
