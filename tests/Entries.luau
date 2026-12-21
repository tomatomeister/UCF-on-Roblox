-- Validate each arrival marker against the actual modeled door center in Edit.
local doors={}
local arena=0
for _,part in workspace.Campus.Buildings:GetDescendants() do
 if part.Name=="Sliding entry" then
  table.insert(doors,part.Position)
  if part.Parent.Name=="a315876460" then
   assert(part:FindFirstChild("Open") and part:FindFirstChild("Entry stile"))
   arena+=1
  end
 end
end
local matched=0
for _,st in require(game.ReplicatedStorage.Tour).stops do
 if st.entry then
  local distance=math.huge
  for _,p in doors do
   distance=math.min(distance,(Vector3.new(st.target[1],p.Y,st.target[2])-p).Magnitude)
  end
  assert(distance<.08,st.name)
  matched+=1
 end
end
assert(matched==12 and #doors==43 and arena==6)
return {doors=#doors,markers=matched,arena=arena}
