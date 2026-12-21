local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild('Humanoid')
local root=char:WaitForChild('HumanoidRootPart')
player:RequestStreamAroundAsync(Vector3.new(1157,0,1060),7)
local model=workspace.Campus:WaitForChild('CommunityGarden',9)
local cf=model:WaitForChild('Mulch walk',9).CFrame
local function at(x,y) return cf:PointToWorldSpace(Vector3.new(x,1.28,-y)*3.57) end
char:PivotTo(CFrame.new(at(-8,0)))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(.7)
local speed=hu.WalkSpeed
hu.WalkSpeed=12
local n=0
for _,xy in {{-6,0},{-3.48,0},{0,0},{5,0},{7,0},{8.6,0},{8.6,1.6},{8.6,-1.6},{8.6,0},{5,0},{0,0},{-3.48,0},{-8,0}} do
 local q=at(xy[1],xy[2])
 hu:MoveTo(q)
 local t=time()
 repeat task.wait(.055) until ((q-root.Position)*Vector3.new(1,0,1)).Magnitude<1.13 or time()-t>4
 if time()-t>4 then break end
 n+=1
end
hu.WalkSpeed=speed
return {passed=n,total=13,position=tostring(root.Position)}
