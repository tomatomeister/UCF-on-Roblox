-- Studio Edit. Decorative doors must never invite entry or obstruct the sidewalk.
local buildings=workspace.Campus.Buildings
local doors,sites,rooms,chairs,plates=0,0,0,0,0
for _,b in buildings:GetChildren() do
 local count=0
 for _,obj in b:GetChildren() do
  if obj.Name=='Mapped closed entry' then
   assert(not obj.CanCollide and not obj.CanTouch and not obj.CanQuery)
   assert(not obj:FindFirstChildOfClass('ProximityPrompt'))
   count+=1
  elseif obj.Name=='Presentation screen' then rooms+=1
  elseif obj.Name=='Study chair' then chairs+=1
  elseif obj.Name=='Plate' and obj:IsA('Part') and obj.Shape==Enum.PartType.Cylinder then plates+=1 end
 end
 if count>0 then sites+=1 doors+=count end
end
return {closed=doors,buildings=sites,studyRooms=rooms,chairs=chairs,plates=plates}
