-- Execute in Edit. Exercise the exact client containment routine against compiled destinations.
local rs=game.ReplicatedStorage
local stops=require(rs.Tour).stops
local regions=require(rs.BuildingAt)
local covered=0
for _,st in stops do
 assert(not regions(Vector3.new(st.point[1],0,st.point[2])),st.name)
 if st.rings then
  local hit=false
  for x=-14,14,2 do
   for z=-14,14,2 do
    local i=regions(Vector3.new(st.target[1]+x,4,st.target[2]+z))
    if i and stops[i]==st then hit=true break end
   end
   if hit then break end
  end
  assert(hit,st.name)
  covered+=1
 end
end
assert(covered==10)
return {interiors=covered,exteriorStops=#stops}
