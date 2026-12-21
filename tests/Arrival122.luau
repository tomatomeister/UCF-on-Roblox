-- Client. Press E after the test reports ready.
local player=game.Players.LocalPlayer
local ch=player.Character or player.CharacterAdded:Wait()
local h=ch:WaitForChild('Humanoid')
local root=ch:WaitForChild('HumanoidRootPart')
local model=workspace.Campus.Buildings:WaitForChild('a315870026',10)
local door
for _,v in model:GetChildren() do
 if v.Name=='Sliding entry' and v:FindFirstChild('Door stile') then door=v end
end
assert(door,'No sliding panel near spawn')
local cf=door.CFrame
local fittings={}
for _,v in door:GetChildren() do
 if v:IsA('BasePart') then
  assert(v.Anchored and not v.CanCollide)
  fittings[v]=cf:ToObjectSpace(v.CFrame)
 end
end
assert(#door:GetChildren()==26,#door:GetChildren())
local report=Instance.new('StringValue')
report.Name='ArrivalReport'
report.Parent=player
local function check()
 for v,offset in fittings do
  assert(((door.CFrame*offset).Position-v.Position).Magnitude<.035,v.Name)
 end
end
local function move(z)
 local q=cf:PointToWorldSpace(Vector3.new(0,-1.5,z))
 h:MoveTo(q)
 local t=time()
 repeat task.wait(.05) until ((root.Position-q)*Vector3.new(1,0,1)).Magnitude<1.4 or time()-t>6
 assert(time()-t<6,'Walk failed '..z)
end
move(9)
workspace.CurrentCamera.CFrame=CFrame.lookAt(cf:PointToWorldSpace(Vector3.new(0,2,15)),door.Position)
report.Value='Ready'
task.spawn(function()
 local ok,msg=pcall(function()
  local t=time()
  repeat task.wait(.04) until not door.CanCollide or time()-t>50
  assert(not door.CanCollide,'Prompt timeout')
  task.wait(.74)
  check()
  assert((door.Position-cf.Position).Magnitude>8)
  move(0)
  task.wait(3.3)
  assert(not door.CanCollide,'Door closed on avatar')
  move(-10)
  task.wait(1.45)
  assert(door.CanCollide and door.Open.Enabled,'Door did not close')
  check()
  assert((door.Position-cf.Position).Magnitude<.02)
 end)
 report.Value=ok and 'Crossed, held and reclosed with 25 fittings' or tostring(msg)
end)
return report.Value
