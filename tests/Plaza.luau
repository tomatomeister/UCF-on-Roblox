-- Open shelters belong to the plaza. They may never regress to residential-style blocks.
local campus=workspace.Campus
for _,id in {"a2852261288","a2935642308","a2935642310","a2935642312","a2935642314","a2935642316"} do
 assert(not campus.Buildings:FindFirstChild(id),id)
end
local masts,shades,seats=0,0,0
for _,obj in campus.Plaza:GetChildren() do
 assert(obj.Name=="Shade mast" or obj.Name=="Mast cap" or obj.Name=="Shade sail" or obj.Name=="Section",obj.Name)
 if obj.Name=="Shade mast" then masts+=1 end
 if obj.Name=="Shade sail" then assert(not obj.CanCollide) shades+=1 end
end
assert(masts==15 and shades>0)
local labels={}
for _,obj in campus.Buildings.a315870026:GetChildren() do
 if obj:IsA("Seat") then seats+=1 end
 if obj.Name=="Sliding entry" then labels[obj.Open.ObjectText]=true end
end
assert(labels["Barnes & Noble"] and labels["Burger U"] and seats>0)
local graph=require(game.ReplicatedStorage.Tour).stops
for i=130,131 do
 local st=graph[i]
 assert(st.retail and st.entry)
 local a=Vector3.new(st.point[1],st.ground+4,st.point[2])
 local b=Vector3.new(st.target[1],st.ground+4,st.target[2])
 assert((a-b).Magnitude<21)
 local opts=RaycastParams.new()
 opts.RespectCanCollide=true
 local hit=workspace:Raycast(a,(b-a).Unit*((a-b).Magnitude-1),opts)
 assert(not hit,hit and hit.Instance.Name or st.name)
end
local area=campus.KnightsPlaza
local stats={}
local fountains={}
local benches={}
for _,part in area:GetChildren() do
 stats[part.Name]=(stats[part.Name] or 0)+1
 if part.Name=="Planter fountain" then table.insert(fountains,part) end
 if part.Name=="Plaza seat" or part.Name=="Lawn seat" then
  assert(part:IsA("Seat") and part.CanCollide)
  table.insert(benches,part)
 end
end
assert(#fountains==6 and stats.Bubbler==24 and stats["Event bowl"]==2)
assert(stats["Shade rim"]==64 and stats["Spire plinth"]==2 and stats["Plaza bollard"]==16)
assert(stats["Fan palm grate"]==8 and stats["Date grate"]==12)
assert(stats["Plaza seat"]==30 and stats["Lawn seat"]==10)
-- Each of the four 7.306 m bars can split to follow crossfall. Measure
-- endpoints and combined length rather than counting pieces as separate bars.
local ends,barLength={},0
for _,part in area:GetChildren() do
 if part.Name~="Stop bar" then continue end
 local half=part.CFrame.XVector*part.Size.X*.5
 barLength+=part.Size.X/3.57
 table.insert(ends,part.Position+half)
 table.insert(ends,part.Position-half)
end
local free=0
for i,p in ends do
 local paired=false
 for j,q in ends do if i~=j and (p-q).Magnitude<.054 then paired=true break end end
 if not paired then free+=1 end
end
assert(stats["Signal mast"]==6 and free==8 and math.abs(barLength-4*7.306)<.09,"stop bars")
assert(stats.Crosswalk>=42 and stats.Crosswalk<=50 and stats["Curb ramp"]>=4)
assert(stats["Stone bollard"]==6 and stats["Plaza border stone"]==7)
-- Paint does not collide. Check the surface beneath every stripe, including
-- both outside ends beside the median and at the curb cuts.
local paved=RaycastParams.new()
paved.RespectCanCollide=true
local uncovered={}
for _,part in area:GetChildren() do
 if part.Name~="Crosswalk" then continue end
 for _,offset in {-0.485,0,0.485} do
  local origin=part.Position+part.CFrame.ZVector*(offset*part.Size.Z)
  local ground=workspace:Raycast(origin+Vector3.yAxis*1.2,-Vector3.yAxis*3,paved)
  if not ground or ground.Material==Enum.Material.Grass or (origin-ground.Position).Y>.413 then
   table.insert(uncovered,tostring(origin))
  end
 end
end
assert(#uncovered==0,"road gap under crossing at "..table.concat(uncovered,", "))
for _,basin in fountains do
 for _,seat in benches do
  local p=basin.CFrame:PointToObjectSpace(seat.Position)
  assert(math.abs(p.X)>basin.Size.X*.5+2.6 or math.abs(p.Z)>basin.Size.Z*.5+2.6,"bench inside planter")
 end
end
local h=math.sqrt(.963^2+.267^2)
local function point(x,y,z)
 return Vector3.new(214.57+(.963*x+.267*y)/h,z,-515.38+(.267*x-.963*y)/h)*3.57
end
local probes,bad=0,0
local issues={}
local ray=RaycastParams.new()
ray.RespectCanCollide=true
local function stage(tag,way)
 for i=2,#way do
  local a,b=way[i-1],way[i]
  local x,y=b[1]-a[1],b[2]-a[2]
  local d=math.sqrt(x*x+y*y)
  local n=math.ceil(d/.426)
  for j=0,n do
   for _,m in {-.355,0,.355} do
    probes+=1
    local u=a[1]+x*j/n-y*m/d
    local v=a[2]+y*j/n+x*m/d
    local at=point(u,v,2.42)
    local hit=workspace:Raycast(at,-Vector3.yAxis*10,ray)
    if not hit or hit.Position.Y/3.57<-.093 or hit.Position.Y/3.57>.464 then
     bad+=1
     if #issues<8 then table.insert(issues,("%s %.2f,%.2f %s"):format(tag,u,v,hit and hit.Instance.Name or "gap")) end
    end
   end
  end
 end
end
stage("Plaza",{{20.33,21.85},{15.53,18.8},{4.331,18.42},{4.331,-24.203},{33.833,-24.203},{48.1,-25.94},{51.048,-28.514}})
stage("East crossing",{{51.048,-28.514},{48.776,-33.353},{44.021,-45.851},{39.037,-56.135}})
stage("Mall side",{{38.55,-50.58},{19.02,-47.95},{14.26,-49.24},{10.69,-52.54},{-12.3,-53.08},{-13.92,-51.2},{-17.65,-50.61},{-39.81,-54}})
stage("West crossing",{{-44.516,-55.288},{-47.688,-50.256},{-49.207,-36.761},{-52.179,-29.81}})
stage("Stage",{{-29.95,19.821},{-29.95,30.805}})
return {masts=masts,sailPieces=shades,sofas=seats,benches=#benches,fountains=#fountains,spires=stats["Event bowl"],paint=stats.Crosswalk,probes=probes,bad=bad,issues=issues}
