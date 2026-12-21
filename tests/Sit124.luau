local player=game.Players.LocalPlayer
local ch=player.Character or player.CharacterAdded:Wait()
local root=ch:WaitForChild('HumanoidRootPart')
local h=ch:WaitForChild('Humanoid')
local tower=workspace.Campus.Buildings:WaitForChild('a315870026')
local n=0
local failed={}
local function stand()
 h.Sit=false
 h.Jump=true
 task.wait(.35)
 ch:PivotTo(CFrame.new(1214.3,18,-1892.4))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(3.35)
end
stand()
for _,seat in tower:GetChildren() do
 if seat.Name=='Leather cushion' then
  ch:PivotTo(seat.CFrame*CFrame.new(0,5.5,0))
  root.AssemblyLinearVelocity=Vector3.zero
  local start=time()
  repeat task.wait(.05) until h.SeatPart or time()-start>3
  if h.SeatPart==seat then n+=1 else table.insert(failed,tostring(seat.Position).." got "..tostring(h.SeatPart and h.SeatPart.Position).." root "..tostring(root.Position)) end
  stand()
 end
end
return {seated=n,failed=failed,released=not h.Sit}
