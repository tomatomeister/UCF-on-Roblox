-- Run on the client. Use the Open prompt at each doorway when the report requests it.
local p=game.Players.LocalPlayer
local char=p.Character
local h=char.Humanoid
local root=char.HumanoidRootPart
local rs=game.ReplicatedStorage
local stops=require(rs.Tour).stops
local report=Instance.new("StringValue")
report.Name="ShopReport"
report.Parent=p
local speed=h.WalkSpeed
local function move(v)
 h:MoveTo(v)
 local t=time()
 repeat task.wait(.05) until ((root.Position-v)*Vector3.new(1,0,1)).Magnitude<1.1 or time()-t>7
 assert(time()-t<=7,"Blocked "..tostring(root.Position))
end
local function test()
 for i=130,131 do
  local st=stops[i]
  rs.Visit:FireServer(i)
  local t=time()
  local pos=Vector3.new(st.point[1],st.ground+4,st.point[2])
  repeat task.wait(.1) until (root.Position-pos).Magnitude<6 or time()-t>8
  assert((root.Position-pos).Magnitude<6,"travel")
  task.wait(.5)
  h.WalkSpeed=14
  local door
  for _,o in workspace.Campus.Buildings.a315870026:GetChildren() do
   if o.Name=="Sliding entry" and (o.Position-Vector3.new(st.target[1],o.Position.Y,st.target[2])).Magnitude<.15 then door=o end
  end
  assert(door,"missing door")
  local cf=door.CFrame
  local function at(z) return cf:PointToWorldSpace(Vector3.new(0,-1.6,z)) end
  move(at(7))
  workspace.CurrentCamera.CFrame=CFrame.lookAt(at(13)+Vector3.yAxis*2,at(-2))
  report.Value="Open "..i
  t=time()
  repeat task.wait(.06) until not door.CanCollide or time()-t>60
  assert(not door.CanCollide,"timed out")
  task.wait(.5)
  move(at(-9))
  move(at(-23))
  local _,name=require(rs.Indoor)(root.Position)
  assert(name==(i==130 and "Campus bookstore" or "Burger U"),tostring(name))
  report.Value="Inside "..name
  task.wait(1.5)
 end
end
task.spawn(function()
 local ok,err=pcall(test)
 h.WalkSpeed=speed
 report.Value=ok and "Both passed" or tostring(err)
end)
return "started"
