local indoor=require(game.ReplicatedStorage.Indoor)
local root=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
local function at(x,y,z) return root:PointToWorldSpace(Vector3.new(x,z,-y)*3.57) end
local rooms,doors=0,0
local params=RaycastParams.new()
params.RespectCanCollide=true
for f=0,6 do
 for _,s in {-1,1} do
  local z=f*3.7+1.18
  if s<0 or f>0 and f<6 then
   local center=if s>0 then 12 elseif f==0 then -20.75 else -22
   local tag,name=indoor(at(center,18.4,z))
   assert(name==(s<0 and "Laundry" or f==1 and "Honors Lab 233" or "Study room"),tostring(name))
   rooms+=1
   for _,offset in {-.61,0,.61} do
    local a=at(center+offset,13,z)
    local result=workspace:Raycast(a,at(center+offset,19.7,z)-a,params)
    assert(not result, result and result.Instance.Name)
    doors+=1
   end
  end
  if f>0 then
   for i,x in {1.55,4.57,11.44,14.57} do
    local _,name=indoor(at((s==1 and 24.31 or -8.03)-x,7.22,z))
    assert(name=="Model bedroom "..string.char(64+i),name)
    rooms+=1
   end
  end
 end
end
return {rooms=rooms,clear=doors}
