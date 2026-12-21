-- Studio client only. Walk the graph with collisions and streaming active.
-- No repositioning after the initial start, except after reporting an obstruction.
local P=game:GetService("Players").LocalPlayer
local ch=P.Character
local h=ch.Humanoid
local root=ch.HumanoidRootPart
local rs=game.ReplicatedStorage
local route=require(rs.Route)
local stops=require(rs.Tour).stops
local function spot(i)
 local p=stops[i].point
 return Vector3.new(p[1],stops[i].ground+5,p[2])
end
local function dist(a,b)
 return ((a-b)*Vector3.new(1,0,1)).Magnitude
end
local state=Instance.new("StringValue")
state.Name="WalkReport"
state.Parent=P
local function walk()
 local count,meters=0,0
 local stuck={}
 local function log(i)
  state.Value=game.HttpService:JSONEncode({leg=i,points=count,meters=math.round(meters),stuck=stuck})
 end
 local speed=h.WalkSpeed
 P:RequestStreamAroundAsync(spot(1),4)
 ch:PivotTo(CFrame.new(spot(1)))
 task.wait(.65)
 h.WalkSpeed=52
 for i=2,13 do
  local points=route(spot(i-1),stops[i].node)
  for j=#points-1,1,-1 do
   if not state.Parent then h.WalkSpeed=speed return end
   local target=points[j]
   local gap=dist(root.Position,target)
   if gap>1.7 then
    local t=time()
    local best=gap
    while gap>1.55 do
     h:MoveTo(target)
     task.wait()
     gap=dist(root.Position,target)
     if gap<best-.4 then best=gap t=time() end
     if time()-t>1.5 then
      table.insert(stuck,{i,j,tostring(root.Position),tostring(target)})
      log(i)
      ch:PivotTo(CFrame.new(target+Vector3.yAxis*5))
      task.wait(.2)
      break
     end
    end
   end
   count+=1
   meters+=(points[j]-points[j+1]).Magnitude/3.57
   if count%10==0 then log(i) end
  end
  log(i)
 end
 h.WalkSpeed=speed
 log(14)
end
task.spawn(function()
 local ok,err=pcall(walk)
 if not ok then state.Value=tostring(err) end
end)
return "started"
