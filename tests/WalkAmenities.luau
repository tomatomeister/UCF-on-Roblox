-- Studio client only. Begin at the second-floor lift. No resets between points.
local player=game.Players.LocalPlayer
local char=player.Character
local hu=char.Humanoid
local root=char.HumanoidRootPart
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local function at(x,y) return origin:PointToWorldSpace(Vector3.new(x,4.88,-y)*3.57) end
local points={{0,13},{-22,13},{-22,18},{-22,19.6},{-22,13},{0,13},{12,13},{12,18},{12,20.1},{12,13},{0,13}}
local state=Instance.new("StringValue")
state.Name="RoomReport"
state.Parent=player
task.spawn(function()
 player:RequestStreamAroundAsync(at(0,14),5)
 char:PivotTo(CFrame.new(at(0,14)))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(1)
 local speed=hu.WalkSpeed
 hu.WalkSpeed=18
 local seen={}
 for i,pt in points do
  local v=at(pt[1],pt[2])
  hu:MoveTo(v)
  local start=time()
  repeat task.wait(.045) until ((v-root.Position)*Vector3.new(1,0,1)).Magnitude<1.32 or time()-start>6
  if time()-start>6 then state.Value="failed at "..i.." "..tostring(root.Position) break end
  local tag,room=require(game.ReplicatedStorage.Indoor)(root.Position)
  table.insert(seen,room or "?")
  state.Value=table.concat(seen,", ")
 end
 hu.WalkSpeed=speed
end)
return "started"
