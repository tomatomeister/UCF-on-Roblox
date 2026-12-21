-- Studio Play client. Walk from the campus sidewalk to the new parking landing.
local player=game.Players.LocalPlayer
local char=player.Character
local root=char.HumanoidRootPart
local humanoid=char.Humanoid
local base
local goal=Vector3.new(241.8*3.57,2,-263.6*3.57)
player:RequestStreamAroundAsync(goal,8)
base=workspace:WaitForChild("Campus"):WaitForChild("Parking"):WaitForChild("Refuge paving",6)
assert(base)
local start=Vector3.new(233.6*3.57,base.Position.Y,-272.5*3.57)
char:PivotTo(CFrame.new(start+Vector3.yAxis*4))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(.8)
for _,point in {Vector3.new(235.7*3.57,base.Position.Y,-270.3*3.57),base.Position} do
 humanoid:MoveTo(point)
 local t=time()
 repeat task.wait(.06) until ((root.Position-point)*Vector3.new(1,0,1)).Magnitude<1.54 or time()-t>10
 assert(time()-t<10 and humanoid.Health>0,tostring(root.Position))
end
return "Crossed to Garage D refuge"
