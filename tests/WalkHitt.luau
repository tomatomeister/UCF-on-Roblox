-- Play client. Stream once, walk the legacy approach, try both entrances, use
-- normal lift prompts and approach an actual seat in the fourth-floor reading room.
local player=game.Players.LocalPlayer
local c=player.Character or player.CharacterAdded:Wait()
local hu=c:WaitForChild("Humanoid")
local root=c:WaitForChild("HumanoidRootPart")
local speed=hu.WalkSpeed
local cam=workspace.CurrentCamera
local mode=cam.CameraType
local origin=CFrame.new(-571.2,1.40658,746.13,.8660254,0,-.5,0,1,0,.5,0,.8660254)
local report=player:FindFirstChild('HittReport') or Instance.new('StringValue')
report.Name="HittReport"
report.Parent=player
local f=2
local function at(x,y)
 return origin:PointToWorldSpace(Vector3.new(x,(f-2)*3.7+.95,-y)*3.57)
end
local function loc()
 local v=origin:PointToObjectSpace(root.Position)/3.57
 return string.format('%.2f, %.2f @%.2f',v.X,-v.Z,v.Y)
end
local total=0
local operations=''
local function go(x,y)
 local p=at(x,y)
 hu:MoveTo(p)
 local start=time()
 repeat task.wait(.055) until ((root.Position-p)*Vector3.new(1,0,1)).Magnitude<1.02 or time()-start>5
 assert(time()-start<5,'blocked going to '..x..','..y)
 assert(math.abs(root.Position.Y-p.Y)<2.32,'wrong floor')
 total+=1
 report.Value=string.format('%s %d %s',operations,total,loc())
end
local function activate(name,action)
 local target
 local distance=15
 for _,obj in workspace.Campus.Buildings.a308490548:GetChildren() do
  local prompt=obj:FindFirstChild(name)
  if not prompt or not prompt.Enabled or (action and prompt.ActionText~=action) then continue end
  local d=(obj.Position-root.Position).Magnitude
  if d<distance and d<prompt.MaxActivationDistance then target=prompt distance=d end
 end
 assert(target,'no prompt '..name..' '..tostring(action))
 cam.CameraType=Enum.CameraType.Scriptable
 local delta=target.Parent.Position-root.Position
 cam.CFrame=CFrame.lookAt(root.Position-2*delta.Unit+Vector3.new(0,1.8,0),target.Parent.Position)
 task.wait(.46)
 target:InputHoldBegin()
 task.wait(target.HoldDuration+.39)
 target:InputHoldEnd()
 task.wait(.55)
 cam.CameraType=mode
 if name=='Open' then
  assert(not target.Parent.CanCollide,'door ignored input')
 else
  f+=1
  assert(math.abs(root.Position.Y-at(0,0).Y)<2.2,'missed lift to '..f)
 end
 operations..=name..' '
end
local function walk()
 local p=at(-.235,-10.51)
 player:RequestStreamAroundAsync(p,6)
 c:PivotTo(CFrame.new(p))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(1.1)
 hu.WalkSpeed=18
 go(-.23,-1.4)
 activate('Open')
 for _,v in {{-.19,2.85},{.13,14.58},{11.64,14.64},{0,14.61},{-13.73,14.41},{0,14.55},{0,31},{0,44},{0,55},{0,73},{0,84},{0,92},{.42,98},{.47,105},{-1,108.92}} do go(v[1],v[2]) end
 activate('Open')
 go(-1,112.8)
 go(-1,108.1)
 go(.35,104.45)
 go(.49,94.32)
 go(0,83.8)
 go(-4.16,83.778)
 activate('Lift','Floor 3')
 activate('Lift','Floor 4')
 go(.11,83.804)
 go(.35,88.94)
 go(13.24,88.94)
 go(15.47,106.65)
 local function room(x,y) go(17.1+.9702957*x-.2419219*y,130.4+.2419219*x+.9702957*y) end
 room(-1.65,-15)
 room(-1.65,-9.4)
 room(-1.65,2.53)
 local closest,d=nil,4.6
 for _,v in workspace.Campus.Buildings.a308490548:GetChildren() do
  if v.Name~='Reading seat' then continue end
  local dist=(v.Position-root.Position).Magnitude
  if dist<d then closest,d=v,dist end
 end
 assert(closest,'reading chair out of reach')
 closest:Sit(hu)
 task.wait(.55)
 assert(hu.SeatPart==closest,'failed to sit')
 operations..='Seated '
 -- Clear the seat before handing control to the next test. An instantaneous
 -- Jump request can be overwritten by the client controls in the same frame.
 hu.Sit=false
 local deadline=time()+2
 repeat task.wait(.06) until (not hu.Sit and hu.SeatPart==nil) or time()>deadline
 assert(not hu.Sit and hu.SeatPart==nil,'failed to stand')
 operations..='Standing'
end
task.spawn(function()
 local ok,e=pcall(walk)
 cam.CameraType=mode
 hu.WalkSpeed=speed
 report.Value=string.format('%d %s %s %s',total,operations,ok and 'Completed' or tostring(e),loc())
end)
return 'started'
