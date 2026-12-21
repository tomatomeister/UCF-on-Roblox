-- Run on a freshly built place in Edit mode.
local root=workspace.Campus.Buildings
local tower=root.a315870026
local sets={tower,root.a308490548,root.a308490528}
local function trace(a,b,ignore)
 local q=RaycastParams.new()
 q.FilterType=Enum.RaycastFilterType.Exclude
 q.FilterDescendantsInstances=ignore or {}
 q.RespectCanCollide=true
 local r=workspace:Raycast(a,b-a,q)
 return r and r.Instance.Name
end
local failures={}
local totals={}
local function test(name,issue)
 totals[name]=(totals[name] or 0)+1
 if issue then table.insert(failures,name..' '..issue) end
end
for _,m in sets do
 for _,v in m:GetChildren() do
  if v.Name=='Tread' then
   local a=v.Position+Vector3.yAxis*.41
   test('Stair',trace(a,a+Vector3.yAxis*6.7))
  elseif v.Name=='Suite panel' then
   for _,x in {-1,0,1} do
    local a=v.CFrame:PointToWorldSpace(Vector3.new(x,0,-3.65))
    test('Suite',trace(a,a-v.CFrame.LookVector*7.3,{v}))
   end
  elseif v:FindFirstChild('Lift') then
   local delta=tonumber(v.Name:sub(5))
   local rise=v:FindFirstChild("RiseMetres")
   local cf=v.CFrame*CFrame.new(-delta*1.27*3.57,delta*(rise and rise.Value or 3.7)*3.57,1.45*3.57)
   local a=cf.Position
   test('Elevator headroom',trace(a-Vector3.yAxis*2.9,a+Vector3.yAxis*3.4))
   test('Landing',not trace(a,a-Vector3.yAxis*6) and 'missing floor')
  end
 end
end
for _,offset in {-5,0,5} do
 local p=Vector3.new(163.562915*3.57,5+require(game.ReplicatedStorage.Tour).stops[6].ground,34.782592*3.57)+Vector3.new(.707,0,-.707)*offset
 local v=Vector3.new(-.707,0,-.707)*10
 test('Engineering',trace(p+v,p-v))
end
return {failures=failures,totals=totals}
