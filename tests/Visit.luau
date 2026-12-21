-- Fresh Studio client. Visit each guided stop over the actual RemoteEvent.
local player=game.Players.LocalPlayer
local root=player.Character.HumanoidRootPart
local rs=game.ReplicatedStorage
local stops=require(rs.Tour).stops
local buildingAt=require(rs.BuildingAt)
local state=Instance.new("StringValue")
state.Name="TravelReport"
state.Parent=player
local function walk()
 local results={}
 for _,i in {2,3,4,5,6,7,8,9,10,11,12,13,1} do
  local st=stops[i]
  local v=Vector3.new(st.point[1],st.ground+3,st.point[2])
  local t=time()
  rs.Visit:FireServer(i)
  repeat task.wait(.05) until (root.Position-v).Magnitude<6 or time()-t>9
  local delay=math.round(1000*(time()-t))
  task.wait(.9)
  local gap=(root.Position-v).Magnitude
  assert(gap<4 and not buildingAt(root.Position) and player.Character.Humanoid.Health>0,st.name.." gap "..gap)
  table.insert(results,delay)
  state.Value=game.HttpService:JSONEncode(results)
  task.wait(.6)
 end
end
task.spawn(function()
 local ok,err=pcall(walk)
 if not ok then state.Value=tostring(err) end
end)
return "started"
