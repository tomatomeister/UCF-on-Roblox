-- Studio client walk along the MMAE approach to the exterior landing.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild("Humanoid",20)
local root=char:WaitForChild("HumanoidRootPart",20)
player:RequestStreamAroundAsync(Vector3.new(1145,-3,1122)*3.57,6)
local slab=workspace.Campus.Buildings:WaitForChild('a1113519478',8):WaitForChild("Entrance slab",8)
local function at(x,y) return Vector3.new(x*3.57,slab.Position.Y+4.1,-y*3.57) end
local points={{1144.75,-1131},{1145.37,-1122.48},{1144.59,-1116.93},{1145.37,-1122.48},{1144.75,-1131}}
local start=at(1144.35,-1138)
char:PivotTo(CFrame.new(start))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(1)
local speed=hu.WalkSpeed
hu.WalkSpeed=13
local n=0
for i,xy in points do
 local target=at(xy[1],xy[2])
 hu:MoveTo(target)
 local clock=time()
 repeat task.wait(.07) until ((target-root.Position)*Vector3.new(1,0,1)).Magnitude<1.05 or time()-clock>4
 if time()-clock>4 then break end
 n+=1
end
hu.WalkSpeed=speed
return {passed=n,total=#points}
