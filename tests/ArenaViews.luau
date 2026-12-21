-- Verify the reconstructed deck, stair, wall and beam geometry at every seat.
-- A Play avatar sat in 210 with its head center 3.30 studs above the seat.
-- Report a second low viewpoint to allow for a smaller avatar. Other players,
-- thin rails, and non-colliding decoration are outside this structural test.
local model = workspace.Campus.Buildings.a315876460
local seats, blockers = {}, {}
for _,part in model:GetChildren() do
 if part:IsA("Seat") then
  table.insert(seats,part)
 elseif part:IsA("BasePart") and part.Transparency < .5 and part.CanCollide then
  if part.Name ~= "Gallery rail" then table.insert(blockers,part) end
 end
end
local opts = RaycastParams.new()
opts.FilterType = Enum.RaycastFilterType.Include
opts.FilterDescendantsInstances = blockers
local court = model["Portable maple floor"].CFrame
local function localxy(p)
 local v = court:PointToObjectSpace(p)/3.57
 return ("%.2f/%.2f/%.2f"):format(v.X,-v.Z,v.Y+.191)
end
local points = {court.Position+Vector3.yAxis*1.35}
for _,y in {-12.713,12.713} do
 table.insert(points,court:PointToWorldSpace(Vector3.new(0,3.09,y)*3.57))
end
local data={seats=#seats,obstacles=#blockers,checks=0,allBlocked=0,center=0,failures={},issues={},first={},short=0,major=0}
for _,height in {3.3,2.92} do
 for _,seat in seats do
 local eye=seat.Position+Vector3.yAxis*(.5*seat.Size.Y+height)
 local count=0
 for i,p in points do
  local r=workspace:Raycast(eye,p-eye,opts)
  data.checks+=1
  if r then
   local name=r.Instance.Name
   if name~="Stanchion padding" and name~="Goal base" then data.major+=1 end
   data.issues[name]=(data.issues[name] or 0)+1
   if not data.first[name] then
    data.first[name]=seat.Name.." "..localxy(eye).." over "..localxy(r.Position)
   end
   count+=1
   if height==2.92 then data.short+=1
   elseif i==1 then
    data.center+=1
    data.failures[seat.Name]=(data.failures[seat.Name] or 0)+1
   end
  end
 end
 if count==#points then data.allBlocked+=1 end
 end
end
assert(data.seats==9400 and data.checks==56400)
return data
