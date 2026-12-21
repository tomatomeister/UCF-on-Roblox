-- Edit checks. All route coordinates are in metres relative to the maple floor.
local model=workspace.Campus.Buildings.a315876460
local u,v=.8889934633091565,-.45791988621765645
local function at(x,y,z)
 return Vector3.new(270.1826715884+u*x-v*y,z,-610.0072743217-v*x-u*y)*3.57
end
local doors={}
local count={}
local blocks={}
local stairs=0
local seats=0
local rises=0
local dims=0
for _,o in model:GetChildren() do
 count[o.Name]=(count[o.Name] or 0)+1
 if o:IsA("Seat") then
  assert(o.CanCollide and o.Anchored and not o.CanTouch and not o.Disabled)
  seats+=1
  local sec=tonumber(o.Name:match("^Section (%d+)$"))
  if sec then blocks[sec]=(blocks[sec] or 0)+1 end
 elseif o.Name=="Sliding entry" then
  assert(o:FindFirstChild("Open") and o:FindFirstChild("Entry stile"))
  table.insert(doors,o)
 elseif o.Name=="Portable maple floor" then
  assert(math.abs(o.Size.X/3.57-18.288)<.0001 and math.abs(o.Size.Z/3.57-34.1376)<.0001)
  assert((o.Position-at(0,0,.191)).Magnitude<.001)
  dims+=1
 elseif o.Name=="Goal ring" then
  assert(math.abs((o.Position.Y+.5*o.Size.Y)/3.57-.233-3.048)<.0001)
 elseif o:FindFirstChild("Lift") then
  assert(math.abs(o.RiseMetres.Value-6.72)<.001 and o.Lift.Enabled)
  rises+=1
 end
end
local sections=0
for sec=101,118 do assert(blocks[sec],sec) sections+=1 end
for sec=201,212 do assert(blocks[sec],sec) sections+=1 end
assert(seats==9400 and #doors==6 and rises==4 and dims==1)
assert(blocks[114]+blocks[115]+blocks[116]==502)
assert(count["Game light"]==80 and count["Goal ring"]==48 and count["Club table seat"]==40)
assert(count["Grand stair"]==80 and count["Video display"]==4)
local opts=RaycastParams.new()
opts.FilterType=Enum.RaycastFilterType.Exclude
opts.FilterDescendantsInstances=doors
opts.RespectCanCollide=true
local failures={}
local bad=0
local samples=0
local function point(tag,x,y,z)
 samples+=1
 local start=at(x,y,z+1.818)
 local hit=workspace:Raycast(start,Vector3.new(0,-2.18*3.57,0),opts)
 if not hit or math.abs(hit.Position.Y-z*3.57)>.691 then
  bad+=1
  if #failures<12 then table.insert(failures,string.format("%s %.2f,%.2f %s",tag,x,y,hit and hit.Instance.Name or "gap")) end
 end
end
local function walk(name,z,pts)
 for i=1,#pts-1 do
  local a,b=pts[i],pts[i+1]
  local x,y=b[1]-a[1],b[2]-a[2]
  local len=math.sqrt(x*x+y*y)
  local n=math.ceil(len/.434)
  for j=0,n do
   for _,delta in {-.327,0,.327} do
    point(name,a[1]+x*j/n-delta*y/len,a[2]+y*j/n+delta*x/len,z)
   end
  end
 end
end
walk("lobby",.149,{{7.17,-81.353},{5.813,-75.286},{0,-70.469},{0,-48.259},{-14.586,-48.259},{-14.586,-34.603},{-16.253,-22.361},{-9.11,-15.024},{0,-12.042},{0,10.879}})
walk("east",.149,{{55.681,-20.017},{29.482,-20.017},{29.482,-36.62},{18.776,-48.258},{-14.586,-48.258}})
walk("north",.149,{{-8.927,14.966},{-21.667,27.687},{-21.667,32.878},{21.768,32.878},{21.768,27.728},{9.168,15.149}})
walk("west",.149,{{-30.844,-44.348},{-30.844,30.298}})
walk("courtside",.149,{{-9.129,-15.276},{-6.661,-18.88},{-6.661,-19.874},{6.575,-19.874},{6.575,-16.543},{11.71,-15.163},{20.492,-26.553},{26.838,-33.177}})
for _,x in {-6.818,6.818} do
 walk("south upper",6.869,{{x,-57.113},{x,-37.123}})
end
for _,y in {-4.822,4.822} do
 walk("west upper",6.869,{{-42.331,y},{-31.41,y}})
end
walk("cross aisle",6.869,{{-13.579,-37.569},{13.579,-37.569}})
walk("west gallery",6.863,{{-17.336,-55.526},{-17.336,-49.42},{-29.57,-49.42},{-42.175,-49.42},{-42.175,29.287},{-34.85,29.287}})
walk("east gallery",6.863,{{15.56,-55.526},{15.56,-48.91},{25.169,-48.91},{36.61,-48.91},{36.61,28.24},{31.58,28.24}})
walk("east counter",6.863,{{36.611,-45.54},{37.24,-41.8},{37.24,-35.57},{36.619,-33.98},{36.619,-23.46}})
local guide=require(game.ReplicatedStorage.ArenaGuide)
local inside=require(game.ReplicatedStorage.BuildingAt)
local labels=0
for _,row in {
 {0,-71,1.22,"Knights Plaza lobby"},{15.56,-65,4.4,"Main stairs"},
 {7.035,-63.41,7.931,"South concourse"},{-42.036,12.8,7.914,"West concourse"},
 {36.77,-40.88,7.914,"East concourse"},{46.12,-20.11,1.231,"East Plaza entrance"},
 {29.497,-19.614,1.23,"East passage"},{-11.512,-46.146,1.23,"Courtside passage"},
 {0,0,1.361,"Arena floor"},{-4.562,-24.023,1.647,"Courtside club"},
 {-40.418,2.873,12.96,"Arena seating"},
} do
 local p=at(row[1],row[2],row[3])
 assert(inside(p)==3,row[4])
 local label,name,hint=guide(p)
 assert(label and name==row[4] and #hint<111,name)
 labels+=1
end
for _,x in {-17.336,15.56} do
 for i=1,40 do
  for _,dx in {-1.329,0,1.329} do
   local y=-73.49+(i-.5)*.323+(i>20 and 1.985 or 0)
   point("flight",x+dx,y,.149+i*.168)
   stairs+=1
  end
 end
 walk("landing",6.869,{{x,-58.319},{x,-55.526},{x*.394,-55.526}})
end
return {parts=#model:GetChildren(),sections=sections,labels=labels,seats=seats,doors=#doors,buttons=rises,probes=samples,stairs=stairs,bad=bad,failures=failures}
