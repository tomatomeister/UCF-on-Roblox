-- Studio Play client. One arrival, then on foot. Press Space when CafeReport requests it.
local player=game.Players.LocalPlayer
local char=player.Character
local root,h=char.HumanoidRootPart,char.Humanoid
local state=player:FindFirstChild("CafeReport") or Instance.new("StringValue",player)
state.Name="CafeReport"
local m,a=3.57,math.sqrt(.75)
local frame=CFrame.new(-37.95803166*m,require(game.ReplicatedStorage.Tour).stops[9].ground,10.83896315*m,a,0,-.5,0,1,0,.5,0,a)
local function at(x,y) return frame:PointToWorldSpace(Vector3.new(x,5.645,-y)*m) end
local flat=Vector3.new(1,0,1)
local function route()
 local start=at(-24.63,3.456)
 player:RequestStreamAroundAsync(start,7)
 char:PivotTo(CFrame.new(start))
 task.wait(1.3)
 local union=workspace.Campus.Buildings:WaitForChild("a308490528",8)
 for i,p in {{-30.38,3.456},{-34.2,2.97,"Coffee lounge seat"},{-34.2,2.97},{-36.5,2.98},{-36.5,.18},{-31,.18},{-26.2,.18},{-25.57,3.25},{-22.05,3.25},{-22.05,-.65,"Bar stool"},{-22.05,-.65},{-22.05,3.456},{-24.63,3.456}} do
  state.Value="Walking "..i
  local goal=at(p[1],p[2])
  h:MoveTo(goal)
  local t=time()
  repeat task.wait(.04) until ((root.Position-goal)*flat).Magnitude<1.45 or time()-t>6
  assert(time()-t<6 and math.abs(root.Position.Y-goal.Y)<3,"blocked at "..i)
  if p[3] then
   task.wait(.85)
   local prompt=union:FindFirstChild("ChooseSeat",true)
   assert(prompt and prompt.Parent.Name==p[3],"wrong seat prompt at "..i)
   local seat=prompt.Parent
   game.ReplicatedStorage.TakeSeat:FireServer(seat)
   local untilTime=time()+4
   repeat task.wait(.09) until h.SeatPart==seat or time()>untilTime
   assert(h.SeatPart==seat,"failed to sit at "..i)
   task.wait(.45)
   state.Value="Space "..i
   local deadline=time()+30
   repeat task.wait(.05) until not h.Sit or time()>deadline
   task.wait(.8)
   assert(not h.Sit,"could not stand")
  end
 end
end
task.spawn(function()
 local ok,err=pcall(route)
 state.Value=ok and "Passed" or tostring(err)
end)
return "started"
