-- Edit. Court geometry and all four approaches, using independently placed
-- ray origins in the local survey frame. Historical tests live in the
-- corresponding source packages for the old pair of closed canopies.
local campus=workspace.Campus
local tower=campus.Buildings.a315870026
local court=campus.TowerCourt
local k=math.sqrt(.509^2+.861^2)
local function at(x,y,z)
 return Vector3.new(351.3566835+(.509*x-.861*y)/k,z,-509.6536464-(.861*x+.509*y)/k)*3.57
end
local c={}
local result={samples=0,bad=0,issues={},roofs={},seats=0}
local function fail(name,point)
 result.bad+=1
 if #result.issues<6 then table.insert(result.issues,{name,tostring(point)}) end
end
local function inspect(area)
 for _,item in area:GetChildren() do
  c[item.Name]=(c[item.Name] or 0)+1
  if item:IsA("BasePart") then
   assert(item.Anchored,item.Name)
   if item.Name=="Canvas panel" or item.Name=="Crown sheet" or item.Name=="Open rafter" or item.Name=="Juliet rail" then
    assert(not item.CanCollide and not item.CanQuery,item.Name)
   end
  end
 end
end
inspect(tower)
inspect(court)
assert(c["Tower green fascia"]==1 and c["Crown sheet"]==144 and c["Five storey end"]==2)
assert(c["Wing step"]==2 and c["Stair projection"]==2 and c["Shade canopy"]==2)
assert(c["Courtyard glass"]==60 and (c["Recessed sash"] or 0)>=465)
assert(c["Shade support"]==16 and c["Shade base plate"]==16 and c["Open rafter"]>=65)
assert(c["Seat wall"]>=26 and not c["Sun shade"] and c["Canvas panel"]==80)
assert(c["Tree ring"]>=18 and c["Hydrant body"]==6 and c["Mensa zebra"]==14)
assert(c["Service stencil"]==2 and c["End of bay"]==3 and c["Shuttle seat"]==5)
assert(c["Garden seat"]==20 and c["Shelter roof"]==13)
local ray=RaycastParams.new()
ray.FilterType=Enum.RaycastFilterType.Include
ray.FilterDescendantsInstances={tower}
ray.RespectCanCollide=true
for _,s in {-1,1} do
 for _,x in {30.1,33.4,36.2,39.5} do
  for _,y in {-41,-38,-34,-29.1,-27.7,-24,-21} do
   local p=at(x*s,y,39)
   local hit=workspace:Raycast(p,-Vector3.yAxis*136,ray)
   local height=hit and hit.Position.Y/3.57 or 0
   if math.abs(height-(y< -28.39 and 18.5 or 25.9))>.039 then fail("roof "..tostring(height),p) end
   result.samples+=1
   if x==33.4 then table.insert(result.roofs,math.round(height*10)/10) end
  end
 end
end
ray.FilterDescendantsInstances={court,campus.Ways,campus.Ground,campus.Buildings,campus.Botanical}
local function floor(p)
 result.samples+=1
 local hit=workspace:Raycast(p,-Vector3.yAxis*7.2,ray)
 if not hit or hit.Position.Y<-.14 or hit.Position.Y>.823 then
  fail(hit and hit.Instance.Name or "no surface",p)
 end
end
-- Three longitudinal paths around the tree and across the current openings.
for _,off in {-.64,0,.64} do
 for j=1,155 do
  local y=-j*.238
  floor(at(.0073*y+off,y,1.879))
 end
 for j=1,156 do
  local a=j*2*math.pi/156
  floor(at(-.279+(7.534+off)*math.cos(a),-45.363+(7.534+off)*math.sin(a),1.86))
 end
 for j=0,74 do floor(at(-1.099+off,-52.93-.221*j,1.854)) end
 for j=0,121 do
  local x=7.241+.283*j
  floor(at(x,-45.073-.0434*(x-7.241)+off,1.85))
  floor(at(-x,-45.118+.033*(x-10.979)+off,1.85))
 end
 for j=0,193 do floor(at(44.62+off,-37.791+.291*j,1.85)) end
end
local paint=RaycastParams.new()
paint.FilterType=Enum.RaycastFilterType.Include
paint.FilterDescendantsInstances={court}
paint.RespectCanCollide=true
result.stripeRays=0
for _,item in court:GetChildren() do
 if item:IsA("Seat") then
  assert(item.CanCollide and item.Anchored and item.Size.Y>.23)
  result.seats+=1
 elseif item.Name=="Mensa zebra" or item.Name=="End of bay" or item.Name=="Service stencil" then
  for _,x in {-.45,0,.45} do
   for _,y in {-.45,0,.45} do
    local p=item.CFrame:PointToWorldSpace(Vector3.new(x*item.Size.X,.182,y*item.Size.Z))
    local hit=workspace:Raycast(p,-Vector3.yAxis*.52,paint)
    if not hit or hit.Instance.Material~=Enum.Material.Asphalt or math.abs(hit.Position.Y-.27846)>.035 then fail("marking",p) end
    result.stripeRays+=1
   end
  end
 end
end
result.rafters=c["Open rafter"]
result.glass=c["Recessed sash"]
return result
