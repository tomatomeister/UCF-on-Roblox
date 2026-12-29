-- Studio playtest client. Start inside the north model on Floor 2 and walk all four bedrooms.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild("Humanoid",20)
local root=char:WaitForChild("HumanoidRootPart",20)
local a=CFrame.new(1246.944738,13.209,-1882.251371,-.487595,0,-.87307,0,1,0,.87307,0,-.487595)
local function at(x,y) return a:PointToWorldSpace(Vector3.new(x-10.23,1.2,-y)*3.57) end
local points={{10.23,1.39},{8.62,1.39},{6,1.39},{2.49,1.39},{2.49,3.52},{2.46,1.38},{1.65,1.38},{3.63,1.4},{3.65,2.71},{3.65,1.4},{9.425,1.41},{9.425,3.29},{9.425,1.35},{12.28,1.37},{12.28,2.66},{12.28,1.38},{14.34,1.34},{13.52,1.4},{13.55,3.08}}
local start=at(10.23,.8)
game.Players.LocalPlayer:RequestStreamAroundAsync(start,5)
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
