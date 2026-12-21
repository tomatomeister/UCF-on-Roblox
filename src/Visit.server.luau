local rs=game:GetService("ReplicatedStorage")
local stops=require(rs.Tour).stops
local last={}
game.Players.PlayerRemoving:Connect(function(p) last[p]=nil end)
rs.Visit.OnServerEvent:Connect(function(player,id)
 if typeof(id)~="number" or id%1~=0 or not stops[id] or not player.Character then return end
 if os.clock()-(last[player] or -10)<1 then return end
 local stamp=os.clock()
 last[player]=stamp
 local st=stops[id]
 local dest=Vector3.new(st.point[1],st.ground+6,st.point[2])
 local look=Vector3.new(st.target[1],st.ground+6,st.target[2])
 local char=player.Character
 player:RequestStreamAroundAsync(dest,4)
 if player.Character~=char or last[player]~=stamp then return end
 local human=char:FindFirstChildOfClass("Humanoid")
 local root=char:FindFirstChild("HumanoidRootPart")
 local held=false
 if human and (human.SeatPart or human.Sit) then
  local chair=human.SeatPart
  local weld=chair and chair:FindFirstChild("SeatWeld")
  human.Sit=false
  if weld and weld:IsA("Weld") and weld.Part1 and weld.Part1:IsDescendantOf(char) then
   weld:Destroy()
  end
  -- Let the seat release replicate before handing physics back to the client.
  if root and root.Parent and not root.Anchored then
   root.Anchored=true
   held=true
   task.wait(.25)
  end
  if player.Character~=char or not char.Parent or last[player]~=stamp then
   if held and root.Parent then root.Anchored=false end
   return
  end
 end
 char:PivotTo((dest-look).Magnitude>.1 and CFrame.lookAt(dest,look) or CFrame.new(dest))
 if root then
  root.AssemblyLinearVelocity=Vector3.zero
  root.AssemblyAngularVelocity=Vector3.zero
  if held then
   task.wait(.25)
   if root.Parent then root.Anchored=false end
  end
 end
 -- Align the visitor's view only after the server has completed a visit.
 if last[player]==stamp and player.Character==char then
  rs.Visit:FireClient(player,id,char)
 end
end)
