-- Studio Edit. Check the built instances and guide against physical
-- locations, with terrain and the real generated building loaded.
local campus=workspace.Campus
local building=campus.Buildings.a308490528
local rs=game:GetService("ReplicatedStorage")
local guide=require(rs.UnionGuide)
local inside=require(rs.BuildingAt)
local tour=require(rs.Tour)
local choices=require(rs.SeatChoice)
local S=3.57
local origin=CFrame.new(-37.95803166*S,.245*S,10.83896315*S,math.sqrt(.75),0,-.5,0,1,0,.5,0,math.sqrt(.75))
local floors={.149,4.565,8.525}
local function at(x,y,z)
 return origin:PointToWorldSpace(Vector3.new(x,z,-y)*S)
end
local function pt(q)
 local p=origin:PointToObjectSpace(q)/S
 return {p.X,-p.Z,p.Y}
end
local stats={doors=0,chairs=0,treads=0,labels=0,columns=0,legs=0,panels=0,diameter=0,rays=0,issues={},rooms={}}
local function expect(ok,message)
 if not ok then table.insert(stats.issues,message) end
end
local function close(a,b) return math.abs(a-b)<.009 end
local check=RaycastParams.new()
check.FilterType=Enum.RaycastFilterType.Include
check.FilterDescendantsInstances={building}
check.RespectCanCollide=true
local function cast(from,dir)
 stats.rays+=1
 return workspace:Raycast(from,dir,check)
end
local chamberExpected={["Committee seat"]=5,["Conference seat"]=18,["Classroom seat"]=58,["Theater seat"]=26}
local chamberCounts={}
local ceilings={}
local emblemPieces,emblemExpected,terrazzo=0,0,0
local northPiers,northLintels=0,0
local westPiers,westLintels=0,0
for _,p in building:GetChildren() do
 if p.Name=="Ceiling well" then table.insert(ceilings,p) end
end
for _,p in building:GetChildren() do
 if p:IsA("Seat") then
  stats.chairs+=1
  if chamberExpected[p.Name] then chamberCounts[p.Name]=(chamberCounts[p.Name] or 0)+1 end
  local region=inside(p.Position)
  expect(region==9 and choices.available(choices.hall(campus.Buildings,region),p),"Seat "..p.Name)
  expect(not choices.available(campus.Buildings.a315876460,p),"Foreign seat accepted")
 elseif p.Name=="Sliding entry" then
  stats.doors+=1
  expect(p:FindFirstChild("Open") and p:FindFirstChild("Union entry stile"),"Door hardware")
 elseif p.Name=="Round pier" then stats.columns+=1
 elseif p.Name=="Food hall polished terrazzo" then
  terrazzo+=1
  expect(p.Material==Enum.Material.Concrete,"Dining floor finish")
 elseif p.Name=="Pegasus feature emblem" then
  emblemPieces+=1
  local marker=p:FindFirstChild("EmblemPieceCount")
  if marker then emblemExpected=marker.Value end
 elseif p.Name=="Food hall portal pier" then northPiers+=1
 elseif p.Name=="Food hall portal lintel" then northLintels+=1
 elseif p.Name=="North west portal pier" then westPiers+=1
 elseif p.Name=="North west portal lintel" then westLintels+=1
 elseif p.Name=="Tread" then
  local a=p.Position+Vector3.yAxis*(p.Size.Y*.5+.27)
  local hit=cast(a,Vector3.yAxis*6.779)
  expect(not hit,"Stair blocked by "..(hit and hit.Instance.Name or ""))
  stats.treads+=1
 elseif p.Name=="Inscription surround" then
  stats.diameter=p.Size.Z/S
  expect(close(stats.diameter,18*.3048),"Terrazzo diameter")
 elseif p.Name=="Radial roof mullion" then stats.panels+=1
 elseif p.Name=="Pegasus floor" or p.Name=="Cape Florida floor" or p.Name=="Key West floor" then
  local w,d=p.Size.X/S,p.Size.Z/S
  local v=if p.Name=="Pegasus floor" then {99,118,22} elseif p.Name=="Key West floor" then {84,58,9} else {80,58,23}
  local data={w,d}
  stats.rooms[p.Name]=data
  expect(close(w,v[1]*.3048) and close(d,v[2]*.3048),p.Name)
  -- The trim has CanQuery disabled. Check the actual center and lower face
  -- of every ceiling bay over this floor, without relying on overlap queries.
  local bays=0
  for _,el in ceilings do
   local point=p.CFrame:PointToObjectSpace(el.Position)
   if math.abs(point.X)>p.Size.X/2 or math.abs(point.Z)>p.Size.Z/2 then continue end
   local height=(point.Y-el.Size.Y/2-p.Size.Y/2)/S
   if height<0 or height>v[3]*.3048+1.5 then continue end
   expect(close(height,v[3]*.3048),"Height in "..p.Name.." "..height)
   data[3]=height
   bays+=1
  end
  expect(bays==(if v[1]==99 then 9 else 4),"Ceiling bay count over "..p.Name)
 elseif p:FindFirstChild("Lift") then
  local v=p:FindFirstChild("RiseMetres")
  local step=tonumber(p.Name:sub(5))
  local arrival=p.CFrame*CFrame.new(-step*1.27*S,step*v.Value*S,1.45*S)
  local hit=cast(arrival.Position,-Vector3.yAxis*6)
  local overhead=cast(arrival.Position-Vector3.yAxis*3.2,Vector3.yAxis*6.84)
  expect(hit and hit.Instance.Name~="Tread" and not overhead,"Lift obstruction")
  stats.legs+=1
 end
end
expect(stats.doors==8 and stats.legs==4 and stats.treads==72,"Passage count")
expect(stats.panels==16 and stats.columns==7 and stats.diameter>5.48,"Rotunda")
expect(stats.chairs>250,"Seating inventory")
expect(terrazzo>0 and emblemExpected>0 and emblemPieces==emblemExpected,"Photo finish and emblem inventory")
expect(northPiers==2 and northLintels==1,"One north entrance portal")
expect(westPiers==2 and westLintels==1,"One smaller west entrance portal")
stats.terrazzo=terrazzo
stats.emblemPieces=emblemPieces
stats.northPortal={piers=northPiers,lintels=northLintels}
stats.westPortal={piers=westPiers,lintels=westLintels}
for name,count in chamberExpected do expect(chamberCounts[name]==count,name.." count") end
stats.chamber=chamberCounts
expect(stats.rooms["Pegasus floor"] and stats.rooms["Cape Florida floor"] and stats.rooms["Key West floor"],"All ballrooms")
for _,r in {
 {1,-72.5,-1.4,"Pegasus Ballroom"},{1,-6.833,-11.144,"Atrium"},{1,11,17,"Food court"},
 {1,-32,-31,"Knights Mall"},{1,-43.48,-24.1,"Reflection Room"},{1,-21.76,-10.53,"Elevators"},{1,7.631,-1.628,"Information desk"},
 {2,15.51,24.3,"Key West"},{2,-33.117,2.94,"Starbucks"},{2,-34.582,-33.71,"Ginsburg"},
 {2,-3.775,21.238,"Sanibel"},{2,.438,40.817,"Sand Key"},{2,12.597,40.817,"Garden Key"},
 {2,25.666,40.817,"Pensacola"},{2,37.06,33.532,"Cedar Key"},{2,37.06,24.083,"Egmont Key"},{2,37.06,15.802,"Siesta Key"},
 {3,15.51,24.3,"Cape Florida"},{3,-26.054,17.671,"Charge On"},{3,-32,-30,"Open study"},
} do
 local pos=at(r[2],r[3],floors[r[1]]+.99)
 local tag,name=guide(pos)
 expect(inside(pos)==9 and tag:match(tostring(r[1]).."$") and name:find(r[4],1,true),r[4].." got "..name)
 stats.labels+=1
end
-- The arrival faces the recessed door, not the closer south cafe.
local target=tour.stops[9].target
local where=pt(Vector3.new(target[1],0,target[2]))
expect(math.abs(where[1]+5.624)<.04 and math.abs(where[2]+19.41)<.04,"Tour target")
local floorCheck={0,0,0}
for i,z in floors do
 for j=0,119 do
  local a=math.pi*j/60
  for _,r in {10.196,11.76,13.296} do
   local x,y=-6.83+r*math.cos(a),-3.16+r*math.sin(a)
   if x< -13 and y< -5 then continue end
   local hit=cast(at(x,y,z+.123),-Vector3.yAxis*.931)
   if not hit then floorCheck[i]+=1 end
  end
 end
end
stats.gaps=floorCheck
for f,n in floorCheck do expect(n==0,"Gallery floor "..f.." has "..n.." gaps") end
return stats
