-- Studio Play client. Start at the corridor and walk into and out of each example room.
local player=game.Players.LocalPlayer
local char=player.Character
local root=char.HumanoidRootPart
local h=char.Humanoid
local speed=h.WalkSpeed
local report=player:FindFirstChild("LibraryReport") or Instance.new("StringValue")
report.Name="LibraryReport"
report.Parent=player
-- Start each floor outside its classrooms. Each row is a continuous physical walk.
-- Entrance and lift tests run separately in WalkHitt.
local paths={
 [1]={{11.65,83.38},{11.65,87.59},{9.26,87.59},{11.65,87.59},{11.65,100.24},{13.98,100.24},{11.65,100.24},{11.65,95.62},{6.113,95.62},{6.113,98.654},{6.113,100.75399999999999},{6.113,95.62},{0.1279999999999999,95.62},{0.1279999999999999,98.654},{0.1279999999999999,100.75399999999999},{0.1279999999999999,95.62},{11.65,95.62},{11.65,102.91},{6.895,102.91},{6.895,105.929},{6.895,108.029},{6.895,102.91},{12.873,102.91},{12.873,105.929},{12.873,108.029},{12.873,102.91},{18.85,102.91},{18.85,105.929},{18.85,108.029},{18.85,102.91},{24.47,102.91},{24.47,84.291},{18.39,84.291},{18.39,86.753},{18.39,88.853},{18.39,84.291},{11.65,84.291}},
 [3]={{6.01,38.646},{2.16,38.63},{2.16,31.87},{6.372,31.87},{6.372,28.937},{13.92,28.94},{13.91,14.41},{13.78,11.947},{13.822,14.44},{23.412,14.411},{23.464,11.89},{23.42,14.53},{6.392,14.431}},
 [4]={{6.01,38.646},{1.949,38.646},{1.94,35.21},{4.867,35.112},{4.87,32.922},{13.46,32.93},{13.472,26.388},{13.48,19.616}},
 [5]={{6.01,38.646},{8.23,38.646},{7.85,25.512},{7.427,12.074},{7.427,7.619},{7.427,12.074},{-14.882,12.03},{-14.882,29.12},{-14.882,31.546},{-12.346,31.546},{-12.346,38.834},{-3.486,38.67},{-3.493,33.746}},
}
local count=0
local function pos(x,y,f)
 return Vector3.new((-160+.8660254*x+.5*y)*3.57,5.15+(f-2)*3.7*3.57,(209+.5*x-.8660254*y)*3.57)
end
local function walk(f)
 local path=paths[f]
 local start=pos(path[1][1],path[1][2],f)
 player:RequestStreamAroundAsync(start,6)
 char:PivotTo(CFrame.new(start))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(.61)
 h.WalkSpeed=16
 for i=2,#path do
  local a=path[i]
  local p=pos(a[1],a[2],f)
  local time0=time()
  h:MoveTo(p)
  repeat task.wait(.047) until ((root.Position-p)*Vector3.new(1,0,1)).Magnitude<.929 or time()-time0>5
  assert(not h.Sit and time()-time0<5,"blocked on "..f.." at "..i.." / "..tostring(root.Position))
  assert(math.abs(root.Position.Y-p.Y)<2.2,"wrong floor")
  count+=1
  report.Value="Floor "..f.." • "..i.." • "..count
 end
end
task.spawn(function()
 local results={}
 for _,floor in {1,3,4,5} do
  local before=count
  local ok,e=pcall(walk,floor)
  if not ok and h.Sit then h.Jump=true task.wait(.6) end
  table.insert(results,ok and "F"..floor.." passed "..(count-before) or tostring(e))
 end
 h.WalkSpeed=speed
 report.Value=table.concat(results," / ").." • "..count
end)
return "started"
