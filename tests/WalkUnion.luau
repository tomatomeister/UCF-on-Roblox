-- Studio Client. Visit once, then use Humanoid movement and real E/Q/Space.
-- Read UnionReport.key while running. A stalled or blocked step fails the test.
local player=game.Players.LocalPlayer
local char=player.Character
local root,h=char.HumanoidRootPart,char.Humanoid
local old=h.WalkSpeed
local rs=game.ReplicatedStorage
local guide=require(rs.UnionGuide)
local state=player:FindFirstChild("UnionReport") or Instance.new("StringValue",player)
state.Name="UnionReport"
local m=3.57
local a=math.sqrt(.75)
local frame=CFrame.new(-37.95803166*m,require(rs.Tour).stops[9].ground,10.83896315*m,a,0,-.5,0,1,0,.5,0,a)
local function at(x,y) return frame:PointToWorldSpace(Vector3.new(x,1.08,-y)*m) end
local function pos()
 local p=frame:PointToObjectSpace(root.Position)/m
 return ("%.2f / %.2f / %.2f"):format(p.X,-p.Z,p.Y)
end
local union
local run={count=0,doors=0,levels={},meters=0,done=false,seen={},seats={}}
local function report() state.Value=game.HttpService:JSONEncode(run) end
report()
local flat=Vector3.new(1,0,1)
local last
local function walk(list)
 for _,pt in list do
  local goal=at(pt[1],pt[2])
  local start=time()
  -- Keep the waypoint at the avatar's current elevation. A ground-level
  -- goal on the upper flights can make Humanoid stop before the next tread.
  local refresh=0
  repeat
   if time()>=refresh then
    h:MoveTo(Vector3.new(goal.X,root.Position.Y,goal.Z))
    refresh=time()+.72
   end
   task.wait(.029)
  until ((root.Position-goal)*flat).Magnitude<1.5 or time()-start>6.45
  assert(time()-start<6.45,"before "..pt[1].." / "..pt[2].." at "..pos())
  assert(h.Health>0 and not h.Sit,"seated or respawned at "..pos())
  if last then run.meters=math.round((run.meters+(goal-last).Magnitude/m)*10)/10 end
  last=goal
  run.count+=1
  if run.count%6==0 then report() end
 end
end
local function check(level,label)
 task.wait(.22)
 local title,name=guide(root.Position)
 assert(string.find(title,"FLOOR "..level) and (not label or string.find(name,label)),title.." "..name.." at "..pos())
 table.insert(run.seen,name)
end
local function nearest(name,r)
 local best
 for _,p in union:GetChildren() do
  if p.Name==name then
   local d=(p.Position-root.Position).Magnitude
   if d<r then best=p r=d end
  end
 end
 assert(best,"missing "..name.." at "..pos())
 return best
end
local function use(key,p,fn)
 local dv=(p.Position-root.Position)*flat
 workspace.CurrentCamera.CFrame=CFrame.lookAt(root.Position+Vector3.yAxis*3-dv.Unit*7,p.Position)
 task.wait(.41)
 run.key=key run.target=p.Name report()
 local t=time()
 repeat task.wait(.04) until fn() or time()-t>82
 assert(fn(),"timeout "..key.." at "..pos())
 run.key=nil run.target=nil report()
 task.wait(.74)
end
local function door()
 local d=nearest("Sliding entry",13)
 if d.CanCollide then use("E",d,function() return not d.CanCollide end) end
 run.doors+=1
end
local function lift(level,step)
 local p=nearest("Lift"..step,10)
 local y=({.149,4.565,8.525})[level]+1
 use(step==1 and "E" or "Q",p,function() return math.abs((root.Position.Y-frame.Y)/m-y)<1.45 end)
 check(level,"Elevators")
 table.insert(run.levels,level)
end
local function sit(expected)
 task.wait(.87)
 local p=assert(union:FindFirstChild("ChooseSeat",true),"no prompt at "..pos()).Parent
 assert(p.Name==expected,"wanted "..expected..", got "..p.Name.." at "..pos())
 use("E",p,function() return h.SeatPart==p end)
 use("Space",p,function() return not h.Sit and not h.SeatPart end)
 table.insert(run.seats,p.Name)
end
local function terrace()
 local function underfoot(expected)
  task.wait(.3)
  local query=RaycastParams.new()
  query.FilterType=Enum.RaycastFilterType.Exclude
  query.FilterDescendantsInstances={char}
  query.RespectCanCollide=true
  local hit=workspace:Raycast(root.Position,-Vector3.yAxis*7,query)
  assert(hit and hit.Instance.Name==expected,"expected "..expected.." underfoot at "..pos()..", found "..(hit and hit.Instance.Name or "gap"))
 end
 -- Down the central flight, out to the boardwalk approach and back along
 -- the low landing. Test the ramp and steps in both directions.
 walk({{-7.368,41.042},{-7.542,43.897}})
 underfoot("North landing")
 walk({{-7.807,48.229},{-7.935,50.325},{-7.542,43.897},{-13.911,43.518},{-20.718,43.102},{-22.345,43.003},{-24.401,42.206}})
 underfoot("North terrace ramp")
 walk({{-28.4,41.912}})
 underfoot("North terrace")
 walk({{-24.401,42.206},{-22.345,43.003},{-20.718,43.102},{-13.911,43.518},{-7.542,43.897},{-7.368,41.042},{-7.14,40.47}})
 underfoot("North terrace")
 run.stepsAndRamp=true
 walk({{-13.8,39.1},{-19,37.8},{-28,32.8},{-36,27.6},{-42.8,22.6},{-47.2,21},{-52.57,20.2}})
 door()
 walk({{-52.57,15.5}})
 assert(require(rs.BuildingAt)(root.Position)==9,"West entry did not reach the hall")
 check(1,"Pegasus Hall")
 local panel=nearest("Sliding entry",13)
 local waitStart=time()
 repeat task.wait(.08) until panel.CanCollide or time()-waitStart>9
 assert(panel.CanCollide,"West panel did not close")
 door()
 walk({{-52.57,20.2},{-47.2,21},{-42.8,22.6},{-36,27.6},{-28,32.8},{-19,37.8},{-13.8,39.1},{-7.14,40.47}})
 run.westEntry=true
end
local function test()
 local start=time()
 rs.Visit:FireServer(9)
 repeat task.wait(.08) until (root.Position-at(-4.688,-34.115)).Magnitude<8 or time()-start>11
 assert(time()-start<11,"arrival "..pos())
 union=workspace.Campus.Buildings:WaitForChild("a308490528",8)
 task.wait(1.5)
 h.WalkSpeed=17
 walk({{-4.688,-34.115},{-5.38,-26.555},{-5.6,-21.63}})
 door()
 walk({{-5.624,-17.11},{-8.8,-7.153},{-11.54,-3.065}})
 check(1,"Atrium")
 walk({{-20.75,-9.0},{-21.25,-10.0},{-20.811,-11.522}})
 for floor=2,3 do
  if floor==3 then walk({{-20.811,-11.522}}) end
  walk({{-19.691,-10.74},{-16.52,-8.519},{-15.527,-7.824},{-14.187,-9.737},{-15.18,-10.432},{-18.352,-12.653},{-19.47,-13.437}})
  check(floor)
 end
 walk({{-19.47,-13.438},{-21.25,-9.75},{-21.0,-9.25},{-18.21,-6.211},{-18.5,-4.5},{-16.75,3.25},{-14.731,4.826},{-6.49,6.663},{1.75,8.5},{4.121,8.723},{9.25,11.0},{12.0,14.25},{20.25,14.0},{21.0,13.5},{21.75,13.75},{22.0,14.25},{22.0,15.75},{21.25,16.25},{14.828,16.947},{8.405,17.643},{14.72,25.766}})
 check(3,"Cape Florida")
 walk({{14.72,25.766},{7.75,33.75},{7.75,34.5},{7.5,35.0},{6.5,35.0},{3.0,34.0},{-2.5,27.5},{-8.0,21.0},{-12.375,12.0},{-16.75,3.0},{-19.27,-3.765},{-21.79,-10.53}})
 walk({{-20.75,-4.75},{-20.75,3.75},{-20.75,12.25},{-22.5,14.0},{-25.0,14.0},{-27.312,16.38}})
 check(3,"Charge On")
 sit("Conference seat")
 walk({{-27.312,16.38}})
 walk({{-24.75,13.75},{-22.25,13.75},{-20.75,12.25},{-20.75,1.875},{-20.75,-8.5},{-21.79,-10.53}})
 lift(2,-1)
 walk({{-19.145,-3.64},{-16.5,3.25},{-8.25,9.5},{-7.5,9.5},{0.0,11.625},{7.5,13.75},{11.505,19.025},{15.51,24.3}})
 check(2,"Key West")
 walk({{11.505,19.025},{7.5,13.75},{6.75,13.75},{2.25,14.75},{-1.0,20.75},{-2.238,21.238}})
 check(2,"Sanibel")
 sit("Seminar chair")
 walk({{-2.238,21.238}})
 walk({{-1.0,21.75},{-.75,22.25},{-.156,30.13},{.438,38.009}})
 check(2,"Sand Key")
 walk({{1.0,36.5},{4.5,36.25},{11.5,36.25},{12.25,36.75},{12.597,38.009}})
 check(2,"Garden Key")
 walk({{13.25,36.5},{16.25,36.25},{24.75,36.25},{25.5,37.25},{25.666,38.009}})
 check(2,"Pensacola")
 walk({{26.25,36.5},{34.559,33.532}})
 check(2,"Cedar Key")
 walk({{33.25,33.0},{33.0,32.75},{33.0,24.75},{34.559,24.083}})
 check(2,"Egmont Key")
 walk({{33.5,23.75},{33.0,23.25},{33.0,16.5},{34.5,15.75},{34.559,15.802}})
 check(2,"Siesta Key")
 walk({{22.155,13.401},{9.75,11.0},{-1.75,11.0},{-9.5,8.0},{-16.25,3.5},{-16.75,2.75},{-19.27,-3.89},{-21.79,-10.53}})
 lift(1,-1)
 walk({{-18.5,-20.756},{-16.6,-20.756},{-18.5,-20.756},{-18.5,-28.108},{-16.6,-28.108}})
 run.shops=2
 walk({{-18.5,-28.108},{-25.2,-31.7},{-34.34,-31.65},{-43.48,-31.6},{-43.48,-27.2},{-43.48,-24.1}})
 check(1,"Reflection Room")
 walk({{-41.6,-21.6}})
 sit("Reflection armchair")
 walk({{-41.6,-21.6},{-43.48,-24.1}})
 walk({{-43.48,-27.2},{-43.48,-31.6},{-35.615,-30.425},{-27.75,-29.25},{-24.5,-27.25},{-24.25,-26.75},{-23.02,-18.64},{-21.79,-10.53}})
 walk({{-21.79,-10.53},{-21.0,-5.0},{-21.25,-4.5},{-27.25,-4.5},{-27.75,-5.0},{-29.331,-15.041},{-31.75,-15.25},{-33.5,-14.0},{-34.25,-12.75},{-35.75,-11.5},{-43.886,-8.958},{-47.75,-10.25},{-53.416,-10.315},{-57.0,-9.5},{-65.125,-10.416},{-70.901,-5.813},{-76.677,-1.21}})
 check(1,"Pegasus Ballroom")
 walk({{-76.677,-1.21},{-67.409,2.644},{-58.14,6.499},{-47.25,4.0},{-46.5,3.25},{-40.0,3.25},{-37.25,4.517},{-27.75,5.133},{-18.25,5.75}})
 sit("Café chair")
 walk({{-18.25,5.75},{-18.5,9.25},{-17.75,10.5},{-12.145,15.982}})
 check(1,"Food court")
 walk({{-10.75,17.25},{-8.945,26.435},{-7.14,35.62}})
 door()
 walk({{-7.14,40.47}})
 assert(require(rs.BuildingAt)(root.Position)~=9,"North entry did not reach the terrace")
 terrace()
 local northDoor=nearest("Sliding entry",13)
 local waitStart=time()
 repeat task.wait(.08) until northDoor.CanCollide or time()-waitStart>9
 assert(northDoor.CanCollide,"North panel did not close")
 door()
 walk({{-7.14,35.62},{-8.945,26.435},{-10.75,17.25},{-12.145,15.982}})
 check(1,"Food court")
 run.northEntry=true
 walk({{-12.654,17.38},{-14.095,21.339},{-14.79,23.251},{-16.235,27.22},{-16.897,29.038}})
 check(2,"Food court seating")
 walk({{-16.887,29.019},{-10.928,28.234},{-10.714,21.617},{-10.5,15.0},{-10.616,14.961},{-13.75,14.25},{-14.5,13.75},{-19.565,8.603},{-24.63,3.456}})
 check(2,"Starbucks")
 walk({{-30.38,3.456},{-34.2,2.97}})
 sit("Coffee lounge seat")
 walk({{-34.2,2.97},{-30.38,3.456},{-24.63,3.456}})
 walk({{-20.5,-5.5},{-21.79,-10.53}})
 lift(3,1)
 lift(2,-1)
 lift(1,-1)
 lift(2,1)
 lift(1,-1)
 walk({{-21.79,-10.53},{-17.75,-14.5},{-5.624,-17.11}})
 door()
 walk({{-5.63,-21.211},{-4.688,-34.115}})
 assert(require(rs.BuildingAt)(root.Position)~=9,"did not leave the Union")
 run.done=true
end
task.spawn(function()
 local ok,res=pcall(test)
 if not ok then run.problem=tostring(res) end
 h.WalkSpeed=old report()
end)
return "started"
