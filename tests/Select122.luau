-- Position near the lobby panel and aim at the seventh floor.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local root=char:WaitForChild("HumanoidRootPart")
local lifting=workspace.Campus.Buildings:WaitForChild('a315870026')
local button
for _,v in lifting:GetChildren() do
 if v.Name=="Select floor 7" and v.Position.Y<10 then button=v end
end
local cf=button.CFrame
char:PivotTo(cf*CFrame.new(0,-1.72,7.6))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(.5)
local cam=workspace.CurrentCamera
cam.CameraType=Enum.CameraType.Custom
cam.CFrame=cf*CFrame.new(0,0,15)
task.wait(.3)
local q=cam:WorldToScreenPoint(button.Position)
return {x=math.round(q.X),y=math.round(q.Y),start=root.Position.Y}
