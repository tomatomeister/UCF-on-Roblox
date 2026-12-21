-- Studio Edit. The published dimensions are in inches, converted at 3.57 studs per metre.
local tower=workspace.Campus.Buildings.a315870026
local counts={}
local function inches(value,expected)
 assert(math.abs(value/3.57/.0254-expected)<.12,expected)
end
for _,part in tower:GetChildren() do
 local name=part.Name
 counts[name]=(counts[name] or 0)+1
 if name=='Bed rail' then
  inches(part.Size.X,54)
  inches(part.Size.Z,77)
 elseif name=='Vanity' then
  inches(part.Size.X,65)
  inches(part.Size.Z,22)
 elseif name=='Dresser' then
  inches(part.Size.X,30)
  inches(part.Size.Y,39)
 end
end
assert(counts['Bed rail']==48 and counts['Desk shelf']==96)
assert(counts.Vanity==24 and counts['Vanity drawer']==48)
assert(counts['Headboard slat']==288 and counts.Dresser==48)
return {beds=counts['Bed rail'],shelves=counts['Desk shelf'],vanities=counts.Vanity,dressers=counts.Dresser}
