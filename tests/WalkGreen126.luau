local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild('Humanoid')
local root=char:WaitForChild('HumanoidRootPart')
player:RequestStreamAroundAsync(Vector3.new(1024,0,936),7)
local model=workspace.Campus.Buildings:WaitForChild('a2852180376',9)
local cf=model:WaitForChild('Greenhouse paving',9).CFrame
local function at(x,y) return cf:PointToWorldSpace(Vector3.new(x,1.28,-y)*3.57) end
char:PivotTo(CFrame.new(at(0,-8.6)))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(.7)
local speed=hu.WalkSpeed
hu.WalkSpeed=12
local n=0
for _,xy in {{0,-6},{0,-3},{0,2},{0,5.13},{-.89,5.28},{0,3.5},{0,0},{0,-4.5},{0,-8}} do
 local q=at(xy[1],xy[2])
 hu:MoveTo(q)
 local t=time()
 repeat task.wait(.055) until ((q-root.Position)*Vector3.new(1,0,1)).Magnitude<1.13 or time()-t>4
 if time()-t>4 then break end
 n+=1
end
hu.WalkSpeed=speed
return {passed=n,total=9,position=tostring(root.Position)}
