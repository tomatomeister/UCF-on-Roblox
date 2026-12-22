-- Fresh Studio client. Visit all indexed stops over the actual RemoteEvent.
-- Run as one client command. An MCP command that polls the camera while
-- the guide holds it for one frame can restore Scriptable on completion.
local player=game.Players.LocalPlayer
local root=player.Character.HumanoidRootPart
local rs=game.ReplicatedStorage
local stops=require(rs.Tour).stops
local buildingAt=require(rs.BuildingAt)
local initial=workspace.CurrentCamera.CameraType
assert(initial~=Enum.CameraType.Scriptable,"Start with the normal player camera")
local state=player:FindFirstChild("AllTravelReport") or Instance.new("StringValue")
state.Name="AllTravelReport"
state.Parent=player
state.Value="{}"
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
  local horizontal=Vector3.new(heading.X,0,heading.Z)
  local aligned=if horizontal.Magnitude>.001 then dir:Dot(horizontal.Unit) else -1
  local mode=workspace.CurrentCamera.CameraType
  if aligned<.985 or mode~=initial then table.insert(cameraErrors,{i,st.name,aligned,mode.Name}) end
  worst=math.min(worst,aligned)
  if gap>=4 or buildingAt(root.Position) or player.Character.Humanoid.Health<=0 then
   table.insert(errors,{i,st.name,gap,tostring(buildingAt(root.Position))})
  end
  table.insert(results,delay)
  state.Value=game.HttpService:JSONEncode({count=#results,errors=errors,maximumMs=math.max(table.unpack(results)),worstAlignment=worst,cameraErrors=cameraErrors})
  task.wait(.35)
 end
end
walk()
return state.Value
