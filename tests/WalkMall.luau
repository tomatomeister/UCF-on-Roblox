-- Client. From one Visit to the memorial, cross and return using both shaded
-- walking paths. No intermediate repositioning. Sit on the east walk and stand up.
local p=game.Players.LocalPlayer
local char=p.Character
local hrp=char:WaitForChild("HumanoidRootPart")
local hu=char:WaitForChild("Humanoid")
local speed=hu.WalkSpeed
local report=Instance.new("StringValue")
report.Name="MallReport"
report.Parent=p
local mall=workspace.Campus:WaitForChild("MemoryMall")
local function at(x,y)
 local h=math.sqrt(.891^2+.454^2)
 return Vector3.new(53+(.891*x+.454*y)/h,1.505,-172+(.454*x-.891*y)/h)*3.57
end
local origin=at(.68,-11.47)
local run={count=0,done=false,stood=false,seated=false,moving=false,texture=false}
local function log() report.Value=game.HttpService:JSONEncode(run) end
local function point(x,y)
 local goal=at(x,y)
 local t=time()
 hu:MoveTo(goal)
 repeat task.wait(.033) until ((hrp.Position-goal)*Vector3.new(1,0,1)).Magnitude<1.45 or time()-t>6
 assert(time()-t<6,"blocked near "..x..", "..y.." at "..tostring(hrp.Position))
 assert(hu.Health>0 and not hu.Sit)
 run.count+=1
 if run.count%5==0 then log() end
end
local function walk()
 game.ReplicatedStorage.Visit:FireServer(132)
 local start=time()
 repeat task.wait(.1) until (hrp.Position-origin).Magnitude<10 or time()-start>10
 assert((hrp.Position-origin).Magnitude<10,"arrival")
 hu.WalkSpeed=29
 task.wait(1.6)
 local anchor=mall:WaitForChild("Flag halyard",6)
 run.moving=anchor and anchor:WaitForChild("Moving colours",6)~=nil
 local finish=mall:WaitForChild("Finish • Memorial approach",5)
 run.texture=finish and finish:WaitForChild("Surface finish",8)~=nil
 for _,v in {{0,-17},{0,-26},{0,-34},{0,-22},{0,-10},{.45,-6}} do point(v[1],v[2]) end
 -- Follow the mapped circular path around the east side of the bronze ring.
 for j=1,6 do local a=j*math.pi/12 point(.68+8.3*math.sin(a),1.85-8.3*math.cos(a)) end
 for _,v in {{19.19,1.33},{25.89,.35},{37.97,-2.23},{37.9,13},{37.73,29},{37.6,45},{37.52,61},{37.4,76.66},{33.15,83.69},{30.57,91.5},{28.14,99.31},{28,103.12}} do point(v[1],v[2]) end
 local seat,best=nil,14
 for _,v in mall:GetChildren() do
  if v:IsA("Seat") and v.Name=="Mall seat" then
   local d=(v.Position-hrp.Position).Magnitude
   if d<best then seat,best=v,d end
  end
 end
 assert(seat,"east bench not streamed")
 point(29.51,103.12)
 assert((seat.Position-hrp.Position).Magnitude<6)
 seat:Sit(hu)
 task.wait(.62)
 run.seated=hu.SeatPart==seat
 hu.Sit=false hu.Jump=true
 task.wait(.65)
 run.stood=not hu.Sit
 point(28,103.12)
 for _,v in {{27.93,118},{27.8,133},{27.69,148},{27.55,160},{27,176},{26.54,192},{26.2,207.53},{20.34,215.6},{14.5,227.1},{14.76,244},{15,261.8},{15,279},{14.99,295.93},{15.51,313},{16,327},{4,327.5},{-7,326},{-15.37,325.76},{-15.09,310},{-15.09,294},{-15.08,277.2},{-15.51,260},{-16.12,243},{-16.65,226.25},{-22.06,214.99},{-27.48,204.43},{-27.4,189},{-27.24,173},{-27.13,158},{-27.04,142},{-26.95,126},{-26.84,111},{-26.74,97.24},{-32.75,84.07},{-36.65,76.81},{-38.51,71.1},{-38.71,56},{-38.92,41},{-39.12,26},{-39.27,11},{-39.4,-2.18},{-25.8,.67},{-16,1.84},{-7.97,2.61}} do point(v[1],v[2]) end
 for j=1,6 do local a=j*math.pi/12 point(.68-8.3*math.cos(a),1.85-8.3*math.sin(a)) end
 point(.68,-11.47)
 run.done=true
end
task.spawn(function()
 local ok,reason=pcall(walk)
 hu.WalkSpeed=speed
 if not ok then run.problem=tostring(reason) end
 log()
end)
return "started"
