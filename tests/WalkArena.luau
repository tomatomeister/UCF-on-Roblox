-- Desktop Play. Use Visit once, then normal movement. Press the indicated
-- key when ArenaReport asks for an interaction. No intermediate teleport.
local player=game.Players.LocalPlayer
local char=player.Character
local root,hum=char.HumanoidRootPart,char.Humanoid
local old=hum.WalkSpeed
local st=require(game.ReplicatedStorage.Tour).stops[3]
local state=player:FindFirstChild("ArenaReport") or Instance.new("StringValue")
state.Name="ArenaReport"
state.Parent=player
local u,v=.8889934633091565,-.45791988621765645
local function at(x,y,z)
 return Vector3.new(270.1826715884+u*x-v*y,z or 1.226,-610.0072743217-v*x-u*y)*3.57
end
local function localPosition()
 local p=root.Position/3.57
 return string.format("%.2f / %.2f / %.2f",(p.X-270.1826715884)*u+(-p.Z-610.0072743217)*v,(-p.Z-610.0072743217)*u-(p.X-270.1826715884)*v,p.Y)
end
local run={count=0,doors=0,lifts=0,flights=0,done=false}
local function report() state.Value=game.HttpService:JSONEncode(run) end
report()
local function move(pt,z)
 local goal=at(pt[1],pt[2],z or pt[3])
 local t=time()
 hum:MoveTo(goal)
 repeat task.wait(.03) until ((root.Position-goal)*Vector3.new(1,0,1)).Magnitude<1.33 or time()-t>6.3
 assert(time()-t<6.3,"blocked before "..tostring(pt[1]).." / "..tostring(pt[2]).." at "..localPosition())
 assert(hum.Health>0 and not hum.Sit,"seated or respawned at "..localPosition())
 run.count+=1
 if run.count%4==0 then report() end
end
local function walk(list,z)
 for _,pt in list do move(pt,z) end
end
local function prompt(key,part,condition)
 local view=workspace.CurrentCamera
 local d=(part.Position-root.Position)*Vector3.new(1,0,1)
 view.CFrame=CFrame.lookAt(root.Position+Vector3.yAxis*3-d.Unit*7,part.Position)
 task.wait(.37)
 run.key=key
 run.action=part.Name
 report()
 local start=time()
 repeat task.wait(.047) until condition() or time()-start>75
 assert(condition(),"prompt timeout "..part.Name.." at "..localPosition())
 run.key=nil
 run.action=nil
 report()
 task.wait(.57)
end
local function nearest(name,d)
 local pick=nil
 for _,obj in workspace.Campus.Buildings.a315876460:GetChildren() do
  if obj.Name==name then
   local r=(obj.Position-root.Position).Magnitude
   if r<d then d=r pick=obj end
  end
 end
 return assert(pick,"missing "..name.." near "..localPosition())
end
local function door()
 local d=nearest("Sliding entry",12.75)
 if d.CanCollide then prompt("E",d,function() return not d.CanCollide end) end
 run.doors+=1
end
local function lift(up)
 local part=nearest(up and "Lift1" or "Lift-1",8.916)
 prompt(up and "E" or "Q",part,function() return if up then root.Position.Y>23 else root.Position.Y<11 end)
 run.lifts+=1
end
local function flight(x,up)
 hum.WalkSpeed=13.84
 for i=0,8 do
  local r=up and i or 8-i
  move({x,-73.49+14.905*r/8,1.123+r*.84})
 end
 task.wait(.27)
 assert(if up then root.Position.Y>24.5 else root.Position.Y<8,"wrong landing "..localPosition())
 run.flights+=1
 hum.WalkSpeed=25
end
local function gallery()
 local z=7.946
 walk({{-17.336,-55.526},{-17.336,-49.42},{-29.57,-49.42},{-42.175,-49.42},{-42.175,-38.116},{-42.175,-21.142},{-42.175,-4.822},{-42.175,12.432},{-42.175,26.657},{-42.175,4.822},{-36.39,4.822},{-31.614,4.822},{-31.618,14.329}},z)
 hum.WalkSpeed=12.4
 local function row(i)
  move({-32.969-(i+.68)*.819,14.329,7.149+(i+1)*.374+1.047})
 end
 for i=0,11 do row(i) end
 task.wait(.48)
 assert(root.Position.Y>43,"upper aisle "..localPosition())
 -- The aisle runs between sections 209 and 210. Approach the intended
 -- chair from its side of the aisle, as a player choosing that block would.
 move({-42.437,14.928,12.584})
 local seat=nil
 local start=time()
 repeat
  task.wait(.1)
  for _,obj in workspace:GetPartBoundsInRadius(root.Position,7) do
   if obj.Name=="Section 210" and obj:FindFirstChild("ChooseSeat") then seat=obj break end
  end
 until seat or time()-start>4
 assert(seat and seat.Name=="Section 210","seat prompt at "..localPosition())
 prompt("E",seat,function() return hum.SeatPart==seat end)
 assert(hum.SeatPart==seat,"seat")
 run.seat=seat.Name
 run.eye=math.round((char.Head.Position.Y-seat.Position.Y-seat.Size.Y/2)*100)/100
 run.row=localPosition()
 report()
 run.key="Space"
 run.action="Stand"
 report()
 start=time()
 repeat task.wait(.041) until not hum.Sit or time()-start>32
 assert(not hum.Sit,"jump to stand")
 run.key,run.action=nil,nil
 report()
 hum:MoveTo(at(-42.407,14.329,12.719))
 task.wait(.671)
 assert(not hum.Sit and not hum.SeatPart,"standing")
 run.stood=true
 for i=10,0,-1 do row(i) end
 move({-31.618,14.329,z})
 hum.WalkSpeed=25
 walk({{-31.618,1.21},{-31.618,-4.822},{-37.591,-4.822},{-42.175,-4.822},{-42.175,-20.034},{-42.175,-34.197},{-42.175,-49.42},{-29.57,-49.42},{-17.336,-49.42}},z)
 run.west=true
end
local function east()
 walk({{15.56,-48.91},{25.169,-48.91},{36.61,-48.91},{36.61,-34.001},{36.61,-19.108},{36.61,-4.181},{36.61,9.17},{36.61,26.299},{31.58,28.24},{36.61,26.301},{36.61,9.11},{36.61,-5.932},{36.61,-20.191},{36.61,-35.91},{36.61,-48.91},{24.16,-48.91},{15.56,-48.91},{15.56,-55.526}},7.916)
 run.east=true
end
local function test()
 game.ReplicatedStorage.Visit:FireServer(3)
 local t=time()
 repeat task.wait(.083) until (root.Position-Vector3.new(st.point[1],st.ground+4,st.point[2])).Magnitude<7 or time()-t>11
 assert(time()-t<11,"arena visit")
 task.wait(1.473)
 hum.WalkSpeed=25
 move({7.17,-81.12})
 door()
 walk({{6.21,-76.61},{0,-70.469},{0,-59.849},{0,-48.259},{-14.586,-48.259},{-14.586,-34.603},{-16.253,-22.361},{-9.11,-15.024},{-4,-12.042},{0,0},{0,10.879},{-8.927,14.966},{-15.61,21.717},{-21.667,27.687},{-21.667,32.878},{-7.163,32.878},{7.763,32.878},{21.768,32.878},{21.768,27.728},{15.41,21.421},{9.168,15.149},{4.284,8.229},{4.284,-8.43},{8.617,-14.631},{16.647,-22.717},{20.492,-26.553},{26.838,-33.177},{29.482,-36.62},{29.482,-20.017},{42.566,-20.017},{51.546,-20.017}})
 door()
 move({56.158,-20.017})
 move({51.173,-20.017})
 walk({{40,-20.017},{29.482,-20.017},{29.482,-36.62},{18.776,-48.258},{4.056,-48.258},{-10.631,-48.258},{-14.586,-39.234},{-14.586,-48.258},{0,-48.258},{0,-60.12},{0,-69.837},{-9.179,-70.455},{-12.37,-75.019},{-17.336,-75.141}})
 flight(-17.336,true)
 gallery()
 walk({{-17.336,-55.526},{-6.818,-55.526},{-6.818,-46.133},{-6.818,-37.57},{6.818,-37.57},{6.818,-46.133},{6.818,-55.526},{15.56,-55.526}},7.916)
 east()
 flight(15.56,false)
 walk({{15.56,-75.234},{9.743,-72.546},{7.526,-64.315}})
 lift(true)
 walk({{0,-64.039},{-7.611,-64.27}},7.916)
 lift(false)
 walk({{0,-68.463},{4.08,-73.265},{6.223,-76.849}})
 door()
 move({7.172,-81.123})
 assert(run.flights==2 and run.lifts==2 and run.doors==3 and run.west and run.east and run.seat and run.stood)
 run.done=true
end
task.spawn(function()
 local ok,problem=pcall(test)
 hum.WalkSpeed=old
 if not ok then run.problem=tostring(problem) end
 report()
end)
return "started"
