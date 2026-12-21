-- Fresh Studio client. Visit all indexed stops over the actual RemoteEvent.
local player=game.Players.LocalPlayer
local root=player.Character.HumanoidRootPart
local rs=game.ReplicatedStorage
local stops=require(rs.Tour).stops
local buildingAt=require(rs.BuildingAt)
local state=Instance.new("StringValue")
state.Name="AllTravelReport"
state.Parent=player
local function walk()
 local errors={}
 local results={}
 local worst=1
 local cameraErrors={}
 for j=1,#stops do
  local i=j%#stops+1
  local st=stops[i]
  local v=Vector3.new(st.point[1],st.ground+3,st.point[2])
  local t=time()
  rs.Visit:FireServer(i)
  repeat task.wait(.05) until (root.Position-v).Magnitude<6 or time()-t>9
  local delay=math.round(1000*(time()-t))
  task.wait(.9)
  local gap=(root.Position-v).Magnitude
  local dir=Vector3.new(st.target[1]-st.point[1],0,st.target[2]-st.point[2]).Unit
  local heading=workspace.CurrentCamera.CFrame.LookVector
  local aligned=dir:Dot(Vector3.new(heading.X,0,heading.Z).Unit)
  if aligned<.985 then table.insert(cameraErrors,{i,st.name,aligned}) end
  worst=math.min(worst,aligned)
  if gap>=4 or buildingAt(root.Position) or player.Character.Humanoid.Health<=0 then
   table.insert(errors,{i,st.name,gap,tostring(buildingAt(root.Position))})
  end
  table.insert(results,delay)
  state.Value=game.HttpService:JSONEncode({count=#results,errors=errors,maximumMs=math.max(table.unpack(results)),worstAlignment=worst,cameraErrors=cameraErrors})
  task.wait(.35)
 end
end
task.spawn(function()
 local ok,err=pcall(walk)
 if not ok then state.Value=tostring(err) end
end)
return "started"
