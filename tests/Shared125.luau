local tower=workspace.Campus.Buildings.a315870026
local counts={Washer=21,Dryer=21,['Laundry base']=7,['Chair wheel']=10,['Chair spoke']=10,['Task light hood']=1}
local bases={}
local machines={}
for _,p in tower:GetChildren() do
 if counts[p.Name] then counts[p.Name]-=1 end
 if p.Name=='Laundry base' then table.insert(bases,p) end
 if p.Name=='Washer' or p.Name=='Dryer' then table.insert(machines,p) end
end
for k,v in counts do assert(v==0,k..' '..v) end
for _,m in machines do
 local supported=false
 for _,base in bases do
  local q=base.CFrame:PointToObjectSpace(m.Position)
  if math.abs(q.Y-(m.Size.Y+base.Size.Y)/2)<.001 and math.abs(q.X)+m.Size.X/2<base.Size.X/2 and math.abs(q.Z)<.01 then supported=true end
 end
 assert(supported,'Machine off base')
end
return '42 supported machines, 7 rooms and 2 chair bases checked'
