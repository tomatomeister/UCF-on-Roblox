-- Studio Edit. Check the assembled site, including underlying road/terrain
-- parts. Distances are metres in the Student Union entrance frame.
local S=3.57
local theta=-math.pi/6
local function point(t,d,h)
 local x=-4.82-t*math.cos(.061)-d*math.sin(.061)
 local y=42.30-t*math.sin(.061)+d*math.cos(.061)
 return Vector3.new(-37.95803166+x*math.cos(theta)-y*math.sin(theta),.245+h,
  10.83896315-x*math.sin(theta)-y*math.cos(theta))*S
end
local cast=RaycastParams.new()
cast.RespectCanCollide=true
local result={samples=0,missing=0,errors=0,maxDeviation=0,examples={},posts=0,rails=0}
local function sample(t,d,expected)
 local top=point(t,d,expected+2.05)
 local hit=workspace:Raycast(top,-Vector3.yAxis*(S*2.9),cast)
 result.samples+=1
 if not hit then result.missing+=1 return end
 local delta=hit.Position.Y/S-.245-expected
 result.maxDeviation=math.max(result.maxDeviation,math.abs(delta))
 if math.abs(delta)>.018 then
  result.errors+=1
  if #result.examples<6 then
   table.insert(result.examples,{t,d,hit.Instance:GetFullName(),delta})
  end
 end
end
for _,item in workspace.Campus.UnionGrounds:GetChildren() do
 if item.Name=="North rail post" and item.CanCollide then result.posts+=1 end
 if item.Name=="North handrail" and item.CanCollide then result.rails+=1 end
end
-- Across all nine openings, including the mapped footway at t = 2.62.
for _,mid in {.945,2.62,4.49,6.35,8.21,10.07,11.93,13.79,15.65} do
 for _,w in {-.39,0,.39} do
  for _,step in {{-.29,.122},{.183,-.018},{.547,-.158},{.95,-.298},{1.65,-.298}} do
   sample(mid+w,step[1],step[2])
  end
 end
end
-- Check the two sloping faces, the diagonal joint and both outer seams.
for j=0,56 do
 local t=math.min(22.97,.31+.407*j)
 for k=0,18 do
  local d=2.53+k*.3
  sample(t,d,.122-.42*math.clamp(math.min((7.78-d)/5.4,(22.82-t)/6.14),0,1))
 end
end
for j=0,30 do
 local t=16.81+j*.21
 for _,d in {.55,1.1,1.65} do
  sample(t,d,.122-.42*math.clamp((22.82-t)/6.14,0,1))
 end
end
return result
