-- Studio client only. Check contact seating and traveling from the sofa in the lobby.
local p=game.Players.LocalPlayer
local char=p.Character
local root=char.HumanoidRootPart
local h=char.Humanoid
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local position=origin:PointToWorldSpace(Vector3.new(7.71,1.8,-7.52)*3.57)
p:RequestStreamAroundAsync(position,5)
char:PivotTo(CFrame.new(position))
root.AssemblyLinearVelocity=Vector3.zero
local start=time()
repeat task.wait(.06) until h.SeatPart or time()-start>4
local seated=h.SeatPart and h.SeatPart:IsDescendantOf(workspace.Campus.Buildings.a315870026)
game.ReplicatedStorage.Visit:FireServer(2)
local stop=require(game.ReplicatedStorage.Tour).stops[2]
local goal=Vector3.new(stop.point[1],stop.ground+3,stop.point[2])
local t=time()
repeat task.wait(.1) until (root.Position-goal).Magnitude<5 or time()-t>8
task.wait(1.3)
return {seated=seated==true,released=not h.Sit and h.SeatPart==nil,arrived=(root.Position-goal).Magnitude<4}
