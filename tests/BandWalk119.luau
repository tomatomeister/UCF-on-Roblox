-- Studio playtest client. Start inside the north model on Floor 2 and walk all four bedrooms.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild("Humanoid",20)
local root=char:WaitForChild("HumanoidRootPart",20)
player:RequestStreamAroundAsync(Vector3.new(-7,0,1180)*3.57,6)
local slab=workspace.Campus.Buildings:WaitForChild('a2833561050',8):WaitForChild("Rehearsal slab",8)
local function at(x,y) return Vector3.new(x*3.57,slab.Position.Y+4.1,-y*3.57) end
local points={{4,-1182},{-8,-1182},{-18,-1182},{-9,-1188},{-9,-1198}}
local start=at(11,-1182)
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
