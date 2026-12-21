-- The original Seat is still responsible for sitting, streaming and collision.
-- There are just three reusable mesh shapes, all built locally. A native seat
-- and back remain visible if editable mesh allocation is unavailable.
local asset=game:GetService("AssetService")
local vec=Vector3.new
local xaxis,up,back=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis
local templates={}
local cloth
local function weave()
 if cloth then return cloth end
 local n=96
 local img=asset:CreateEditableImage({Size=Vector2.new(n,n)})
 if not img then return end
 local pixels=buffer.create(n*n*4)
 local random=Random.new(21545)
 for y=0,n-1 do
  for x=0,n-1 do
   local thread=if (x+y)%4==0 then 7 else -4
   local shade=241+random:NextInteger(-7,7)+thread
   buffer.writeu32(pixels,4*(n*y+x),0xff000000+shade*65793)
  end
 end
 img:WritePixelsBuffer(Vector2.zero,img.Size,pixels)
 -- TextureContent can replace the seat tint entirely. Apply the colour on
 -- the material itself so the dark courtside chairs and gold club stay distinct.
 local finish=asset:CreateSurfaceAppearanceAsync({ColorMap=Content.fromObject(img)})
 finish.Name="Woven fabric"
 cloth={finish=finish,image=img}
 return cloth
end
local function shape(m,soft,arms)
 local color={}
 local function tone(t)
  if not color[t] then color[t]=m:AddColor(Color3.new(t,t,t),1) end
  return color[t]
 end
 local function corner(point,normal,lux,u,v)
  return {m:AddVertex(point*8),m:AddNormal(normal.Unit),tone(lux),m:AddUV(Vector2.new(u/.202,v/.202))}
 end
 local function tri(a,b,c)
  local k=m:AddTriangle(a[1],b[1],c[1])
  m:SetFaceNormals(k,{a[2],b[2],c[2]})
  m:SetFaceColors(k,{a[3],b[3],c[3]})
  m:SetFaceUVs(k,{a[4],b[4],c[4]})
 end
 -- Contoured rectangle extruded through four profiles. The outside
 -- corner radii and shallow dish read from the aisles and upper rows.
 local function pad(o,v,w,h,radius,depth,bow,shade,n)
  local face=xaxis:Cross(v)
  local cap=math.min(depth*.37,radius*.683)
  local old
  local function profile(z,inset,angle,light,capdir)
   local points={}
   local normal=face*math.sin(angle)
   local r=radius-inset
   for j=0,3 do
    local a=(w*.5-radius)*(if j==0 or j==3 then 1 else -1)
    local b=(h*.5-radius)*(if j<2 then 1 else -1)
    for k=0,n do
     local t=(j+k/n)*math.pi*.5
     local co,si=math.cos(t),math.sin(t)
     local x,y=a+r*co,b+r*si
     local p=o+xaxis*x+v*y+face*(z+bow*(2*x/w)^2)
     local direction=normal+(xaxis*co+v*si)*math.cos(angle)
     table.insert(points,corner(p,direction,light,x,y))
    end
   end
   local center=capdir and corner(o+face*z,face*(capdir or 1),light,0,0)
   for j=1,#points do
    local k=j%#points+1
    if old then
     tri(old[j],old[k],points[j])
     tri(old[k],points[k],points[j])
    end
    if capdir==1 then tri(center,points[j],points[k])
    elseif capdir==-1 then tri(center,points[k],points[j]) end
   end
   old=points
  end
  local half=depth/2
  profile(-half,cap,-1.475,shade*.94,-1)
  profile(-half+cap,0,-.43,shade*.86)
  profile(half-cap,0,.45,shade*.92)
  profile(half,cap,1.478,shade,1)
 end
 pad(Vector3.zero,-back,.5,.41,.052,.101,.012,1,2)
 local slope=vec(0,.98,.202).Unit
 pad(vec(0,.229,.246),slope,.495,.466,.073,soft and .109 or .068,-.048,1,3)
 if arms then
  -- The row of armrests is shared. The next seat supplies the other side.
  pad(vec(.252,.199,-.018),-back,.052,.392,.021,.048,.001,.412,1)
  pad(vec(.252,.064,.065),vec(0,.978,-.211).Unit,.036,.254,.016,.073,0,.326,1)
 end
 -- Center the geometry explicitly so both Content and cached MeshParts
 -- line up with the original Seat even when its width has been scaled.
 local center=m:GetCenter()
 local size=m:GetSize()
 for _,id in m:GetVertices() do m:SetPosition(id,m:GetPosition(id)-center) end
 local result,data=asset:CreateDataModelContentAsync(Content.fromObject(m))
 assert(result==Enum.CreateContentResult.Success,tostring(result))
 local p=asset:CreateMeshPartAsync(data,{CollisionFidelity=Enum.CollisionFidelity.Box,RenderFidelity=Enum.RenderFidelity.Automatic})
 p.Name="Molded seat"
 p.Anchored=true
 p.CanCollide=false
 p.CanQuery=false
 p.CanTouch=false
 p.CastShadow=false
 p.Material=Enum.Material.SmoothPlastic
 if soft then
  local ready,thread=pcall(weave)
  if ready and thread then thread.finish:Clone().Parent=p end
 end
 return {part=p,center=center/8,size=size/8,triangles=#m:GetFaces()}
end

local function template(id)
 if templates[id]==nil then
  local ok,mesh=pcall(asset.CreateEditableMesh,asset)
  if not ok or not mesh then
   templates[id]=false
   return nil,"Mesh allocation unavailable"
  end
  local valid,data=pcall(shape,mesh,id~=1,id~=3)
  mesh:Destroy()
  templates[id]=valid and data or false
  if not valid then return nil,tostring(data) end
 end
 return templates[id]
end

local function candidate(v)
 return (v.Name=="Chair shell" or v.Name=="Upholstery") and v.Parent and v.Parent:IsA("Seat")
end

return function(model,preview)
 local state={installed=0,triangles=0,types={},failures=0}
 local queue={}
 local cursor=1
 local working=false
 local function add(v)
  if not candidate(v) then return end
  local seat=v.Parent
  if seat:FindFirstChild("Molded seat") then return end
  local id=if v.Name=="Chair shell" then 1 elseif seat.Name:sub(1,7)=="Section" then 2 else 3
  local assembly,reason=template(id)
  if not assembly then
   if reason then state.failures+=1 state.reason=reason end
   return
  end
  if not seat:IsDescendantOf(model) or v.Parent~=seat then return end
  local clone=assembly.part:Clone()
  local scale=vec(seat.Size.X/.5,3.57,3.57)
  clone.Size=assembly.size*scale
  clone.CFrame=seat.CFrame*CFrame.new(assembly.center*scale)
  clone.Color=seat.Color
  local fabric=clone:FindFirstChild("Woven fabric")
  if fabric then fabric.Color=seat.Color end
  clone.Parent=seat
  if preview then
   v.Transparency=1
   seat.Transparency=1
  else
   v.LocalTransparencyModifier=1
   seat.LocalTransparencyModifier=1
  end
  state.installed+=1
  state.triangles+=assembly.triangles
  state.types[id]=assembly.triangles
 end
 local function pump()
  local slice=preview and .025 or .002
  local untilTime=os.clock()+slice
  while cursor<=#queue do
   add(queue[cursor])
   cursor+=1
   if os.clock()>=untilTime then task.wait() untilTime=os.clock()+slice end
  end
  table.clear(queue)
  cursor=1
  working=false
 end
 local function enqueue(v)
  if not candidate(v) then return end
  table.insert(queue,v)
  if not working and not preview then
   working=true
   task.defer(pump)
  end
 end
 if not preview then model.DescendantAdded:Connect(enqueue) end
 for _,v in model:GetDescendants() do enqueue(v) end
 if preview then pump() end
 return state
end
