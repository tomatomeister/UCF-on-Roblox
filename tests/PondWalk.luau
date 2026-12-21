-- Studio Play. Use one start point and walk from the library, east around the water, then to Millican.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local hu=char:WaitForChild('Humanoid')
local root=char:WaitForChild('HumanoidRootPart')
local function at(x,y)
 return Vector3.new(-209.870945+.868462*x+.495756*y,1.45,298.14528+.495756*x-.868462*y)*3.57
end
local start=at(-.29,74.8)
assert(not hu.Sit and not hu.SeatPart,"Start on foot before moving to the library")
player:RequestStreamAroundAsync(start,7)
char:PivotTo(CFrame.new(start))
root.AssemblyLinearVelocity=Vector3.zero
task.wait(.61)
local probes={{-.04,66},{.06,62.4}}
for k=1,15 do
 local a=math.pi/2-k*math.pi/30
 table.insert(probes,{-.56+29.07*math.cos(a),33.19+29.07*math.sin(a)})
end
for _,v in {{28.37,27},{28.16,21},{28.14,18.22},{22,18.04},{13,17.81},{6,17.65},{-.19,17.47},{.04,11},{.27,6},{.49,2}} do table.insert(probes,v) end
local speed=hu.WalkSpeed
hu.WalkSpeed=24
local count=0
for _,v in probes do
 local dest=at(v[1],v[2])
 hu:MoveTo(dest)
 local t=time()
 repeat task.wait(.047) until ((dest-root.Position)*Vector3.new(1,0,1)).Magnitude<1.32 or time()-t>3
 if time()-t>3 then break end
 count+=1
end
hu.WalkSpeed=speed
local pond=workspace.Campus:FindFirstChild("ReflectingPond")
local surface=pond and pond:FindFirstChild("Still surface")
return {passed=count,total=#probes,hidden=surface and surface.Transparency,position=tostring(root.Position),next=probes[count+1]}
