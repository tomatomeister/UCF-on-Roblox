-- Studio client. One Visit outside the main entry, both garage crossings,
-- north door, main hall and lift, then the main door back to the court.
-- Hold the key requested by MensaReport. Do not use a second Visit.
local player=game.Players.LocalPlayer
local char=player.Character
local root,hum=char.HumanoidRootPart,char.Humanoid
local old=hum.WalkSpeed
local rs=game:GetService("ReplicatedStorage")
local indoor=require(rs.Indoor)
local tower=workspace.Campus.Buildings:WaitForChild("a315870026")
local court=workspace.Campus:WaitForChild("TowerCourt")
local state=player:FindFirstChild("MensaReport") or Instance.new("StringValue")
state.Name="MensaReport"
state.Parent=player
local m=3.57
local u,v=.509/math.sqrt(.509^2+.861^2),.861/math.sqrt(.509^2+.861^2)
local function at(x,y,z)
 return Vector3.new(351.3566835+u*x-v*y,z or 1.281,-509.6536464-v*x-u*y)*m
end
local function loc()
 local p=root.Position/m
 return ("%.2f / %.2f / %.2f"):format((p.X-351.3566835)*u+(-p.Z-509.6536464)*v,(-p.Z-509.6536464)*u-(p.X-351.3566835)*v,p.Y)
end
local run={count=0,doors=0,levels={},meters=0,done=false}
local function report() state.Value=game.HttpService:JSONEncode(run) end
report()
local last
local function move(x,y,z)
 local goal=at(x,y,z)
 local start=time()
 hum:MoveTo(goal)
 repeat task.wait(.034) until ((root.Position-goal)*Vector3.new(1,0,1)).Magnitude<1.28 or time()-start>6.15
 assert(time()-start<6.15,"before "..x.." / "..y.." at "..loc())
 assert(hum.Health>0 and not hum.Sit,"seated or respawned at "..loc())
 if last then run.meters=math.round((run.meters+(goal-last).Magnitude/m)*10)/10 end
 last=goal
 run.count+=1
 if run.count%5==0 then report() end
end
local function walk(list,z)
 for _,pt in list do move(pt[1],pt[2],z or pt[3]) end
end
local function closest(model,name,max)
 local pick
 for _,p in model:GetChildren() do
  if p.Name==name then
   local gap=(p.Position-root.Position).Magnitude
   if gap<max then pick=p max=gap end
  end
 end
 assert(pick,"missing "..name.." at "..loc())
 return pick
end
local function prompt(key,part,condition)
 local dv=(part.Position-root.Position)*Vector3.new(1,0,1)
 workspace.CurrentCamera.CFrame=CFrame.lookAt(root.Position+Vector3.yAxis*3-dv.Unit*7,part.Position)
 task.wait(.383)
 run.key=key run.target=part.Name report()
 local start=time()
 repeat task.wait(.038) until condition() or time()-start>75
 assert(condition(),"prompt timeout "..part.Name.." at "..loc())
 run.key=nil run.target=nil report()
 task.wait(.69)
end
local function door()
 local d=closest(tower,"Sliding entry",13.61)
 if d.CanCollide then prompt("E",d,function() return not d.CanCollide end) end
 run.doors+=1
end
local function lift(up,f)
 local part=closest(tower,up and "Lift1" or "Lift-1",9.6)
 local target=(f-1)*3.7+1.1
 prompt(up and "E" or "Q",part,function() return math.abs(root.Position.Y/m-target)<1.68 end)
 local label=indoor(root.Position)
 assert(label and (string.find(label,"FLOOR "..f) or (f==1 and string.find(label,"LOBBY"))),label or "floor hint missing")
 table.insert(run.levels,f)
end
local function bench(name,x,y)
 local seat=closest(court,name,6.35)
 seat:Sit(hum)
 task.wait(.78)
 assert(hum.SeatPart==seat,"seating failed at "..loc())
 hum.Sit=false hum.Jump=true
 task.wait(.12)
 hum:MoveTo(at(x,y))
 task.wait(.627)
 assert(not hum.Sit,"could not stand from "..name)
 move(x,y)
end
local function ring(i0,i1,dir)
 for i=i0,i1,dir do
  local a=i*math.pi/10
  move(-.279+7.535*math.cos(a),-45.363+7.535*math.sin(a))
 end
end
local function test()
 local start=time()
 rs.Visit:FireServer(1)
 repeat task.wait(.08) until (root.Position-at(0,-5.27)).Magnitude<8 or time()-start>10
 assert(time()-start<10,"arrival")
 task.wait(1.85)
 local tile=court:WaitForChild("Finish • Welcome walk",9)
 run.stone=tile and tile:WaitForChild("Surface finish",9)~=nil
 hum.WalkSpeed=21
 walk({{0,-8.432},{-.07,-17.27},{-.17,-27.42},{-.22,-34.525},{-.27,-37.824},{2.169,-37.778},{4.644,-38.023}})
 bench("Garden seat",3.81,-38.02)
 run.picnic=true
 walk({{1.769,-37.921},{-.273,-37.829}})
 ring(6,15,1)
 walk({{-1.07,-53.01},{-1.077,-62.887},{-1.094,-69.179},{-3.421,-71.71},{-4.62,-70.876}})
 bench("Shuttle seat",-3.563,-71.855)
 run.bench=true
 walk({{-3.443,-71.762},{-6.246,-74.97},{-9.11,-78.852},{-10.035,-83.577},{-8.96,-89.704},{-8.722,-91.691},{-5.558,-90.932},{-1.392,-90.022},{1.949,-89.386}})
 run.south=true
 walk({{.362,-86.779},{-1.198,-84.035},{-1.46,-82.935},{.301,-81.694},{3.184,-80.307},{4.82,-79.48},{5.5,-80.317},{2.48,-76.599},{-.192,-73.036},{-1.078,-69.211}})
 run.north=true
 walk({{1.202,-67.277},{7.682,-63.551},{15.541,-58.974},{23.902,-54.4},{25.705,-53.31},{30.191,-53.699},{35.573,-50.461},{42.057,-46.591},{43.658,-43.753},{44.573,-38.11},{44.653,-32.511},{44.697,-26.339}})
 door()
 walk({{41.042,-26.37},{34.81,-26.36},{34.8,-16},{34.8,-6},{34.82,4.68},{34.819,13.24},{23.83,13.24},{13,13.24},{0,13.683}})
 for f=2,7 do lift(true,f) end
 for f=6,1,-1 do lift(false,f) end
 walk({{0,11.978},{0,6.117},{0,2.63}})
 door()
 walk({{0,-1.64},{-.06,-10.2},{-.16,-22.14},{-.282,-33.12},{-.277,-37.834}})
 ring(4,-5,-1)
 run.done=true
end
task.spawn(function()
 local ok,reason=pcall(test)
 if not ok then run.problem=tostring(reason) end
 hum.WalkSpeed=old
 report()
end)
return "started"
