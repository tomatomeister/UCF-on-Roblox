-- Studio Edit. Fingerprint every anchored collision shape independently of load order.
local rows={}
for _,part in workspace.Campus:GetDescendants() do
 if part:IsA("BasePart") and part.CanCollide then
  local shape=part:IsA("Part") and tostring(part.Shape) or part.ClassName
  table.insert(rows,shape.."/"..tostring(part.Size).."/"..tostring(part.CFrame))
 end
end
table.sort(rows)
local hash=0
for _,row in rows do
 for i=1,#row do
  hash=(hash*257+string.byte(row,i))%4294967291
 end
end
return {parts=#rows,signature=hash}
