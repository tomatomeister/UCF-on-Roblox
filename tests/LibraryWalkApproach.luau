-- Studio Play client. One stream request on Library Walk, then continuous
-- movement between the palm beds, through the main doors and into the atrium.
local player = game.Players.LocalPlayer
local character = player.Character or player.CharacterAdded:Wait()
local root = character:WaitForChild("HumanoidRootPart")
local human = character:WaitForChild("Humanoid")
local speed = human.WalkSpeed
local camera = workspace.CurrentCamera
local previous = camera.CameraType
local axis = math.sqrt(.75)
local scale = 3.57
local frame = CFrame.new(-37.95803166*scale,.245*scale,10.83896315*scale,axis,0,-.5,0,1,0,.5,0,axis)
local function at(x,y)
 return frame:PointToWorldSpace(Vector3.new(x,1.07,-y)*scale)
end
local reached = 0
local function walk(x,y)
 local goal = at(x,y)
 human:MoveTo(goal)
 local start = time()
 repeat task.wait(.07) until ((root.Position-goal)*Vector3.new(1,0,1)).Magnitude<1.14 or time()-start>5
 assert(time()-start<5,"blocked at "..x..", "..y)
 assert(math.abs(root.Position.Y-goal.Y)<2.3,"grade at "..y)
 reached+=1
end
local function visit()
 local start = at(-5.91,-51.28)
 player:RequestStreamAroundAsync(start,6)
 character:PivotTo(CFrame.lookAt(start,at(-5.63,-19.44)))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(1)
 human.WalkSpeed=16
 for _,p in {{-5.57,-47},{-5.19,-43},{-4.99,-39},{-4.688,-34.115},{-5.14,-30},{-5.38,-26.555},{-5.6,-21.63}} do
  walk(p[1],p[2])
 end
 local door
 for _,v in workspace.Campus.Buildings.a308490528:GetChildren() do
  if v.Name=="Sliding entry" and (v.Position-root.Position).Magnitude<13 then door=v break end
 end
 assert(door,"missing south entrance")
 camera.CameraType=Enum.CameraType.Scriptable
 camera.CFrame=CFrame.lookAt(at(-5.6,-23.7)+Vector3.yAxis*3,door.Position)
 task.wait(.45)
 if door.CanCollide then
  local prompt=door.Open
  prompt:InputHoldBegin()
  task.wait(prompt.HoldDuration+.41)
  prompt:InputHoldEnd()
  task.wait(.51)
 end
 assert(not door.CanCollide,"door stayed closed")
 walk(-5.624,-17.11)
 walk(-8.8,-7.153)
 walk(-11.54,-3.065)
 local _,room=require(game.ReplicatedStorage.UnionGuide)(root.Position)
 assert(string.find(room,"Atrium"),room)
 return room
end
local ok,result=pcall(visit)
human.WalkSpeed=speed
camera.CameraType=previous
return {passed=ok,checkpoints=reached,result=tostring(result)}
