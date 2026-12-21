-- Client. Start just inside a side door, walk to the opposite door, then reach the rear exit.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild("Humanoid",20)
local root=char:WaitForChild("HumanoidRootPart",20)
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local function at(x,y) return origin:PointToWorldSpace(Vector3.new(x,1.32,-y)*3.57) end
local points={{34.8,-26.36},{34.8,-12},{34.8,0},{34.8,13.24},{20,13.24},{3,13.24},{0,13.24},{0,2},{0,13.24},{-16,13.24},{-34.83,13.24},{-34.83,0},{-34.83,-14},{-34.83,-24.38},{-40.3,-24.38},{-34.84,-24.38},{-34.84,-6},{-34.84,13.22},{-18,13.2},{-4.91,13.24},{-4.91,18.45},{0,18.45},{0,24.65}}
local state=Instance.new("StringValue")
state.Name="SideReport"
state.Parent=player
task.spawn(function()
 player:RequestStreamAroundAsync(at(40.22,-26.36),4)
 char:PivotTo(CFrame.new(at(40.22,-26.36)))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(1)
 local speed=hu.WalkSpeed
 hu.WalkSpeed=24
 for i,pt in points do
  local v=at(pt[1],pt[2])
  hu:MoveTo(v)
  local start=time()
  repeat task.wait(.045) until ((v-root.Position)*Vector3.new(1,0,1)).Magnitude<1.39 or time()-start>6
  if time()-start>6 then state.Value="failed at "..i.." "..tostring(root.Position) break end
  state.Value="passed "..i.." / "..#points
 end
 hu.WalkSpeed=speed
end)
return "started"
