-- Studio Play client. Traverse the two surveyed paths, then enter the
-- campus store, cafe and both food-service units. No door automation.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local h=char:WaitForChild('Humanoid')
local root=char:WaitForChild('HumanoidRootPart')
local report=Instance.new('StringValue')
report.Name='WashingtonWalk'
report.Parent=player
local frame=CFrame.new(-190.92704230538536*3.57,.245*3.57,139.93141199020533*3.57)*CFrame.Angles(0,.452,0)
local function at(x,y)
 return frame:PointToWorldSpace(Vector3.new(x,1.18,-y)*3.57)
end
local route={
 {-10,16.58},{-4,16.58},{3,16.58},{3,20},{3.12,24.5},{3.12,30.5},{3.12,34.71},
 {3.12,28.2},{3.12,24},{3.12,18.6},{5,16.51},{13.3,16.51},{20.7,16.51},
 {20.86,10},{20.93,3.2},{21,-3.13},{20.94,3},{20.86,10},{20.72,16.51},
 {27.1,16.53},{33.99,16.53},{33.99,23.9},{33.99,29.4},{33.99,23},{33.99,16.54},
 {37.661,16.54},{37.661,11.55},{37.661,9.12},{37.661,11.55},{37.661,16.54},{41,16.54},{49,16.54},{57,16.54},{65,16.54},{71.91,16.54},{71.91,11.58},{71.91,7.16},
 {71.91,11.58},{71.91,16.54},{73.51,19.2},{73.51,23.93},{73.51,30.33},{73.51,24},
 {73.51,16.53},{81,16.5},{88.1,10.7},{92.3,7.4},{98.9,11.6}
}
local speed=h.WalkSpeed
task.spawn(function()
 local ok,msg=pcall(function()
  local start=at(table.unpack(route[1]))
  player:RequestStreamAroundAsync(start,8)
  char:PivotTo(CFrame.new(start))
  root.AssemblyLinearVelocity=Vector3.zero
  task.wait(1)
  h.WalkSpeed=17
  for i,p in ipairs(route) do
   local dest=at(p[1],p[2])
   h:MoveTo(dest)
   local began=time()
   repeat
    task.wait(.055)
    assert(not h.Sit and time()-began<5,'Stalled at '..i..' near '..tostring(root.Position))
   until ((root.Position-dest)*Vector3.new(1,0,1)).Magnitude<1.22
   report.Value='Reached '..i
  end
 end)
 h.WalkSpeed=speed
 report.Value=ok and 'Passed '..#route or tostring(msg)
end)
return 'started'
