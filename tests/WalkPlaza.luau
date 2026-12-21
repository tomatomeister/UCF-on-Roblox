-- A complete pedestrian loop. Use Visit once, then only MoveTo and a chair.
local p=game.Players.LocalPlayer
local char=p.Character
local root=char.HumanoidRootPart
local human=char.Humanoid
local speed=human.WalkSpeed
local field=p:FindFirstChild("PlazaReport") or Instance.new("StringValue")
field.Name="PlazaReport"
field.Parent=p
local plaza=workspace.Campus.KnightsPlaza
local h=math.sqrt(.963^2+.267^2)
local function at(x,y)
 return Vector3.new(214.57+(.963*x+.267*y)/h,1.32,-515.38+(.267*x-.963*y)/h)*3.57
end
local function meters(v)
 local delta=v/3.57
 return ("%.3f/%.3f/%.3f"):format(((delta.X-214.57)*.963+(delta.Z+515.38)*.267)/h,((delta.X-214.57)*.267-(delta.Z+515.38)*.963)/h,delta.Y)
end
local run={count=0,done=false,meters=0}
local function report() field.Value=game.HttpService:JSONEncode(run) end
report()
local last
local function step(x,y)
 local goal=at(x,y)
 local start=time()
 human:MoveTo(goal)
 repeat task.wait(.027)
 until ((goal-root.Position)*Vector3.new(1,0,1)).Magnitude<1.22 or time()-start>5.6
 assert(time()-start<5.59,("stuck going to %.2f/%.2f at %s"):format(x,y,meters(root.Position)))
 assert(not human.Sit and human.Health>0,"seated at "..meters(root.Position))
 if last then run.meters+=math.round((goal-last).Magnitude/3.57*10)/10 end
 last=goal
 run.count+=1
 if run.count%5==0 then report() end
end
local function walk(list)
 for _,row in list do step(row[1],row[2]) end
end
local function test()
 local t=game.ReplicatedStorage.Tour
 local st=require(t).stops[3]
 local target=Vector3.new(st.point[1],st.ground+4,st.point[2])
 local start=time()
 game.ReplicatedStorage.Visit:FireServer(3)
 repeat task.wait(.084) until (root.Position-target).Magnitude<8 or time()-start>10
 assert(time()-start<10,"arrival")
 task.wait(1.78)
 local badge=plaza:WaitForChild("Finish • Plaza inlay",8)
 run.stone=badge and badge:WaitForChild("Surface finish",9)~=nil
 human.WalkSpeed=23
 last=root.Position
 -- Access from the arena canopy, through the palm rows and granite band.
 walk({{20.33,21.85},{15.53,18.8},{10,18.58},{4.331,18.42},{4.331,11.26},{4.331,1.62},{4.331,-9.21},{4.331,-19.6},{4.331,-24.203}})
 for _,v in plaza:GetChildren() do
  if v.Name:find("Crown Rush",1,true) and v:FindFirstChild("Foliage detail") then run.grass=true break end
 end
 walk({{19.357,-24.203},{33.833,-24.203},{42.855,-25.49},{48.1,-25.94},{51.048,-28.514},{48.776,-33.353},{44.021,-45.851},{39.037,-56.135}})
 run.east=true
 -- Follow the actual sidewalk along the north edge of Memory Mall.
 walk({{38.85,-54},{38.55,-50.58},{30.02,-49.463},{19.02,-47.95},{14.26,-49.24},{10.69,-52.54},{0,-52.79},{-12.3,-53.08},{-13.92,-51.2},{-17.65,-50.61},{-27.532,-52.198},{-39.81,-54},{-44.516,-55.288},{-47.688,-50.256},{-49.207,-36.761},{-52.179,-29.81}})
 run.west=true
 -- Enter the west lawn from the side path and step onto the open stage.
 walk({{-51.713,-22.774},{-48.82,-11.819},{-46.557,-.886},{-44.231,9.849},{-42.427,19.036},{-38.737,21.066},{-32.324,21.048},{-29.95,20.321},{-29.95,24.392},{-29.95,28.42},{-29.95,30.805}})
 local opt=RaycastParams.new()
 opt.FilterType=Enum.RaycastFilterType.Include opt.FilterDescendantsInstances={plaza}
 local d=workspace:Raycast(root.Position,-Vector3.yAxis*8,opt)
 assert(d and d.Instance.Name=="Bandstand deck","stage")
 run.stage=true
 walk({{-29.95,24.392},{-29.95,20.712},{-26.113,17.841},{-24.894,12.254},{-25.931,5.343},{-24.807,-2.477},{-24.587,-4.723},{-18.663,-4.745},{-17.419,-1.519},{-17.294,1.29},{-15.347,1.363}})
 local chair,best=nil,6.5
 for _,o in plaza:GetChildren() do
  if o.Name=="Plaza seat" then
   local gap=(o.Position-root.Position).Magnitude
   if gap<best then chair=o best=gap end
  end
 end
 assert(chair,"missing seat")
 chair:Sit(human)
 task.wait(.751)
 assert(human.SeatPart==chair,"seat failed")
 run.seat=true
 human.Sit=false human.Jump=true
 task.wait(.1)
 human:MoveTo(at(-15.847,3.742))
 task.wait(.651)
 assert(not human.Sit,"stuck in seat")
 run.stood=true
 walk({{-15.847,3.742},{-12.891,3.733},{-8.373,5.58},{-3.67,12.41},{4.331,14.03},{4.331,18.42},{15.53,18.8},{20.33,21.85}})
 run.done=true
end
task.spawn(function()
 local ok,reason=pcall(test)
 if not ok then run.problem=tostring(reason) end
 human.WalkSpeed=speed
 report()
end)
return "started"
