-- Studio Play client. Enter each model laundry from its own corridor.
local p=game.Players.LocalPlayer
local ch=p.Character
local hu=ch.Humanoid
local root=ch.HumanoidRootPart
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local indoor=require(game.ReplicatedStorage.Indoor)
local report=Instance.new("StringValue")
report.Name="Laundry125"
report.Parent=p
task.spawn(function()
 for f=0,6 do
  local x=f==0 and -20.75 or -22
  local function at(y) return origin:PointToWorldSpace(Vector3.new(x,3.7*f+1.25,-y)*3.57) end
  p:RequestStreamAroundAsync(at(13),3)
  ch:PivotTo(CFrame.new(at(13)))
  root.AssemblyLinearVelocity=Vector3.zero
  task.wait(.48)
  for _,y in {19.6,13} do
   local q=at(y)
   hu:MoveTo(q)
   local t=time()
   repeat task.wait(.045) until ((q-root.Position)*Vector3.new(1,0,1)).Magnitude<1.32 or time()-t>7
   local _,name=indoor(root.Position)
   if time()-t>7 or (y>16)~=(name=="Laundry") then report.Value="Failed floor "..(f+1).." "..tostring(name) return end
  end
  report.Value="Passed floor "..(f+1)
 end
end)
return "started"
