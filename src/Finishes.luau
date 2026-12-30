-- Local carpet materials. Each image is synthesized once and reused by rooms
-- with different sizes. The original floors remain solid if no image can be made.
local service=game:GetService("AssetService")
local N=256
local function carpet(purple)
 local pixels=buffer.create(N*N*4)
 local rng=Random.new(94605)
 local function channel(c) return math.clamp(math.floor(c),0,255) end
 local function noise(x,y,pitch,seed)
  -- Periodic samples make the pattern continuous across repeated tiles.
  local u,v=x/N,y/N
  local a=math.noise(x/pitch,y/pitch,seed)
  local b=math.noise((x-N)/pitch,y/pitch,seed)
  local c=math.noise(x/pitch,(y-N)/pitch,seed)
  local d=math.noise((x-N)/pitch,(y-N)/pitch,seed)
  return (a*(1-u)+b*u)*(1-v)+(c*(1-u)+d*u)*v
 end
 for y=0,N-1 do
  local thread=math.sin(y*1.571)*3.6
  for x=0,N-1 do
   local zone=noise(x,y,43,11)
   local fleck=noise(x,y,6,13)
   local grain=rng:NextNumber(-21,21)+thread+fleck*29+zone*19
   local r,g,b
   if purple then
    r=126+grain
    g=65+grain*.708
    b=99+grain*.89
   else
    local blue=math.clamp((.3+noise(x,y,19,4))*1.76,0,1)
    local vein=math.abs(noise(x,y,32,21))
    local gold=vein<.045 and 15 or 0
    r=110+grain-blue*22+gold
    g=85+grain+blue*5+gold*.466
    b=76+grain*.87+blue*24
   end
   buffer.writeu32(pixels,4*(y*N+x),0xff000000+channel(r)+channel(g)*256+channel(b)*65536)
  end
  if y%16==15 then task.wait() end
 end
 local img=service:CreateEditableImage({Size=Vector2.new(N,N)})
 if not img then return end
 img:WritePixelsBuffer(Vector2.zero,img.Size,pixels)
 local ok,c=service:CreateDataModelContentAsync(Content.fromObject(img))
 img:Destroy()
 if ok==Enum.CreateContentResult.Success then return c end
end

local function plane(nx,nz)
 local mesh=service:CreateEditableMesh()
 if not mesh then return end
 local function vid(i,j) return mesh:AddVertex(Vector3.new(8*(i/nx-.5),.025,8*(j/nz-.5))) end
 local function uv(u,v) return mesh:AddUV(Vector2.new(u,v)) end
 local top=mesh:AddNormal(Vector3.yAxis)
 local a,b,c,d=uv(0,0),uv(1,0),uv(1,1),uv(0,1)
 local rows={}
 for iz=0,nz do
  local r={}
  for ix=0,nx do r[ix]=vid(ix,iz) end
  rows[iz]=r
 end
 for iz=1,nz do
  local left,right=rows[iz-1],rows[iz]
  for j=1,nx do
   local f=mesh:AddTriangle(left[j-1],right[j-1],left[j])
   local g=mesh:AddTriangle(right[j-1],right[j],left[j])
   mesh:SetFaceNormals(f,{top,top,top})
   mesh:SetFaceNormals(g,{top,top,top})
   mesh:SetFaceUVs(f,{a,d,b})
   mesh:SetFaceUVs(g,{d,c,b})
  end
 end
 local center=mesh:AddVertex(Vector3.new(0,-.025,0))
 mesh:AddTriangle(rows[0][0],rows[0][nx],center)
 local ok,content=service:CreateDataModelContentAsync(Content.fromObject(mesh))
 mesh:Destroy()
 if ok~=Enum.CreateContentResult.Success then return end
 local part=service:CreateMeshPartAsync(content,{CollisionFidelity=Enum.CollisionFidelity.Box})
 part.CanCollide=false
 part.CanTouch=false
 part.CanQuery=false
 part.Anchored=true
 part.CastShadow=false
 part.Color=Color3.new(1,1,1)
 part.Material=Enum.Material.Fabric
 part.Name="Carpet finish"
 return part
end

local palette={
 ["Computer classroom carpet"]=1,["Silent study carpet"]=1,["Study commons carpet"]=1,
 ["Study carpet"]=1,["Conference carpet"]=1,["Fifth floor carpet"]=1,["Carpet tile"]=1,
 ["Solarium carpet"]=1,["Teaching carpet"]=1,["Immersion carpet"]=1,["Podcast carpet"]=1,["Studio flooring"]=1,["Heather carpet"]=1,
 ["Mulberry carpet"]=2,["Reading room aisle"]=2,
}
return function(building,preview)
 local queue={}
 local busy=false
 local textures,templates={},{}
 local status={areas=0,errors=0}
 local function install(p)
  if not p.Parent or p:FindFirstChild("Carpet finish") then return end
  local index=palette[p.Name]
  if textures[index]==nil then textures[index]=carpet(index==2) or false end
  local tex=textures[index]
  if not tex then status.fallback=true return end
  local x,z=math.max(1,math.round(p.Size.X/8)),math.max(1,math.round(p.Size.Z/8))
  local shape=x.."x"..z
  if templates[shape]==nil then templates[shape]=plane(x,z) or false end
  if not templates[shape] or not p.Parent then return end
  local overlay=templates[shape]:Clone()
  overlay.Size=Vector3.new(p.Size.X,.043,p.Size.Z)
  overlay.CFrame=p.CFrame*CFrame.new(0,p.Size.Y/2-.006,0)
  overlay.TextureContent=tex
  overlay.Parent=p
  status.areas+=1
 end
 local function render()
  local head=1
  while head<=#queue do
   local ok,reason=pcall(install,queue[head])
   head+=1
   if not ok then
    status.errors+=1
    status.message=tostring(reason)
    break
   end
   if head%12==0 then task.wait() end
  end
  table.clear(queue)
  busy=false
 end
 local function enqueue(p)
  if not palette[p.Name] or not p:IsA("BasePart") or status.errors>0 then return end
  table.insert(queue,p)
  if not busy and not preview then busy=true task.defer(render) end
 end
 if not preview then building.ChildAdded:Connect(enqueue) end
 for _,p in building:GetChildren() do enqueue(p) end
 if preview then render() end
 return status
end
