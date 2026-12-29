-- Studio Edit. Check each dining group in local coordinates across both wings.
local tower=workspace.Campus.Buildings.a315870026
local groups={}
local expected={['Dining seat']=4,['Coffee table']=1,['Living blind']=18,['Carpet square']=16}
local fittings={}
for _,item in tower:GetChildren() do
 if item.Name=='Dining top' then groups[item]={} end
 if expected[item.Name] then table.insert(fittings,item) end
end
for _,item in fittings do
 local owner=nil
 local distance=math.huge
 for top in groups do
  local point=top.CFrame:PointToObjectSpace(item.Position)/3.57
  local gap=Vector2.new(point.X,point.Z).Magnitude
  if math.abs(point.Y)<1.4 and gap<distance then
   owner=top
   distance=gap
  end
 end
 assert(owner and distance<3.4,item:GetFullName())
 local count=groups[owner]
 count[item.Name]=(count[item.Name] or 0)+1
 if item.Name=='Dining seat' then
  assert(item:IsA('Seat') and not item.CanTouch and item.CFrame.LookVector:Dot((owner.Position-item.Position).Unit)>.8,'Dining seat facing')
  assert(distance>.64 and distance<1.1,'Check dining clearance')
 end
end
local total=0
for top,count in groups do
 for key,value in expected do assert(count[key]==value,key..' at '..tostring(top.Position)) end
 total+=1
end
assert(total==12)
return {suites=total,fixtures=#fittings}
