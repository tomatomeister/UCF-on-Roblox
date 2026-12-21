-- Studio client only. Check contact seating and traveling from the transit bench.
local p=game.Players.LocalPlayer
local char=p.Character
local root=char.HumanoidRootPart
local h=char.Humanoid
local center=Vector3.new(-508,1,151)*3.57
p:RequestStreamAroundAsync(center,6)
local bench=workspace.Campus.Buildings:WaitForChild('a2935779026',8):WaitForChild('Transit seat',8)
local position=bench.Position+Vector3.new(0,4.4,0)
char:PivotTo(CFrame.new(position))
root.AssemblyLinearVelocity=Vector3.zero
local start=time()
repeat task.wait(.06) until h.SeatPart or time()-start>4
local seated=h.SeatPart and h.SeatPart:IsDescendantOf(workspace.Campus.Buildings.a2935779026)
game.ReplicatedStorage.Visit:FireServer(2)
local stop=require(game.ReplicatedStorage.Tour).stops[2]
local goal=Vector3.new(stop.point[1],stop.ground+3,stop.point[2])
local t=time()
repeat task.wait(.1) until (root.Position-goal).Magnitude<5 or time()-t>8
task.wait(1.3)
return {seated=seated==true,released=not h.Sit and h.SeatPart==nil,arrived=(root.Position-goal).Magnitude<4}
