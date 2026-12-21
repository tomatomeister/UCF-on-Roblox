local t=workspace.Campus.Buildings.a315870026
local function find(name)
 local result={}
 for _,v in t:GetChildren() do if v.Name==name then table.insert(result,v) end end
 return result
end
local function inches(x,n)
 assert(math.abs(x/3.57/.0254-n)<.02,tostring(x/3.57/.0254))
end
local function near(items,obj)
 local best,d=nil,math.huge
 for _,v in items do
  local r=(v.Position-obj.Position).Magnitude
  if r<d then d=r best=v end
 end
 return best
end
local floors=find('Carpet')
for shelf,cap in pairs({['Closet shelf']='Closet fascia',['Wire shelf']='Closet header'}) do
 local tops=find(cap)
 local items=find(shelf)
 assert(#items==24 and #tops==24,shelf..#items)
 for _,v in items do
  local top=near(tops,v)
  local same={}
  for _,f in floors do if f.Position.Y<top.Position.Y and top.Position.Y-f.Position.Y<11 then table.insert(same,f) end end
  local floor=near(same,top)
  local ceiling=top.Position.Y-top.Size.Y/2
  inches(ceiling-v.Position.Y-v.Size.Y/2,39)
  inches(ceiling-floor.Position.Y-floor.Size.Y/2,107)
  inches(math.max(v.Size.X,v.Size.Z),59)
 end
end
assert(#find('Rod clip')==144)
return "48 closet spans, heights, shelf clearances and 144 rod clips passed"
