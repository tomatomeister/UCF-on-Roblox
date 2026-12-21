-- Run on a Studio client. Hold E for each of six ascents, then Q for each of six descents.
local p=game.Players.LocalPlayer
local ch=p.Character
local root=ch.HumanoidRootPart
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local target=origin*CFrame.new(0,4.3,-13.86*3.57)
p:RequestStreamAroundAsync(target.Position,5)
ch:PivotTo(target)
root.AssemblyLinearVelocity=Vector3.zero
task.wait(1)
local state=Instance.new('StringValue')
state.Name='LiftSequence'
state.Parent=p
local identify=require(game.ReplicatedStorage.Indoor)
task.spawn(function()
 local last=nil
 local start=time()
 while time()-start<120 do
  local label=identify(root.Position)
  local n=label and (string.match(label,'FLOOR (%d)') or (string.find(label,'LOBBY') and '1'))
  if n and n~=last then
   state.Value..=n
   last=n
   if #state.Value>=13 then break end
  end
  task.wait(.1)
 end
end)
return "Ready"
