-- Studio Play client. Trigger E each time the status reads "Open".
local player=game.Players.LocalPlayer
local char=player.Character
local hu=char.Humanoid
local root=char.HumanoidRootPart
local st=require(game.ReplicatedStorage.Tour).stops[8]
local state=Instance.new("StringValue")
state.Name="HonorsReport"
state.Parent=player
local function at(x,y) return Vector3.new(x*3.57,st.ground+4,-y*3.57) end
local points={{-232,31.32,"West"},{-227,31.3},{-222,31.3},{-218,29.8},{-216.8,27.73,"Garden"},{-212,27.73},{-207.9,24.6},{-205,22},{-201,20},{-196,19.6},{-191,21.8},{-187,23},{-183,22.5},{-178,20},{-175,20.5},{-173,22.3},{-169,23.6},{-168.2,21.85}}
local speed=hu.WalkSpeed
task.spawn(function()
 local start=Vector3.new(st.point[1],st.ground+5,st.point[2])
 player:RequestStreamAroundAsync(start,5)
 char:PivotTo(CFrame.lookAt(start,start+Vector3.xAxis))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(.8)
 hu.WalkSpeed=15
 for i,pt in points do
  local v=at(pt[1],pt[2])
  hu:MoveTo(v)
  local began=time()
  repeat task.wait(.045) until ((root.Position-v)*Vector3.new(1,0,1)).Magnitude<1.12 or time()-began>6
  if time()-began>6 then state.Value="Stalled "..i.." "..tostring(root.Position) break end
  state.Value="Reached "..i
  if pt[3] then
   workspace.CurrentCamera.CFrame=CFrame.lookAt(root.Position+Vector3.new(-4,2,0),root.Position+Vector3.new(6,1,0))
   local nearest
   for _,part in workspace.Campus.Buildings.a308490448:GetChildren() do
    if part.Name=="Sliding entry" and (part.Position-root.Position).Magnitude<13 then nearest=part end
   end
   if not nearest then state.Value="Entry not streamed" break end
   state.Value="Open "..pt[3]
   local t=time()
   repeat task.wait(.045) until not nearest.CanCollide or time()-t>90
   if nearest.CanCollide then state.Value="Timed out" break end
   task.wait(.41)
  end
 end
 hu.WalkSpeed=speed
end)
return "started"
