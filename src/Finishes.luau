-- Local carpet materials. Each image is synthesized once and reused by rooms
-- with different sizes. The original floors remain solid if no image can be made.
local service=game:GetService("AssetService")
local N=256
-- Knowledge Commons, Borrelli pp. 2–3. One repeat holds sixteen
-- quarter-turned tiles. Long bars break at different points in each row.
local yarn={
 {208,166,49},{185,143,44},{220,190,93},{174,158,104},{145,133,82},
 {134,130,108},{147,149,139},{168,166,142},{129,120,85},{200,174,98}
}
local covers={
 {113,43,28, 196,115,63}, -- rust
 {55,65,66, 135,152,149}, -- slate
 {88,48,54, 176,137,104}, -- wine
}
local function commons(index,x,y,grain)
 if index==4 then
  -- The much quieter, sand-colored passage under the column desks.
  return 187+grain,166+grain,137+grain
 end
 if index>=5 then
  -- The two faces share one cloth. Bake the yarn colors into the map
  -- so they survive the mesh texture overriding the material tint.
  local c=covers[index-4]
  local u=(x+math.floor(y/32)*7)%32
  local v=(y+math.floor(x/64)*5)%32
  local line=u<3 or v<3 or (u==16 and v>8) or (v==15 and u>7)
  local a=line and 3 or 0
  local f=grain*.7
  return c[a+1]+f,c[a+2]+f,c[a+3]+f
 end
 local i,j=math.floor(x/64),math.floor(y/64)
 local u,v=x%64,y%64
 if (i+j)%2==0 then u,v=v,u end
 local row=math.floor(v/8)
 local phase=(i*19+j*7+row*23)%48
 local base=(i*13+j*23+row*7+row*row*3)%10
 local band=(base+math.floor((u+phase)/41)*3)%10
 if row%3==0 and (u+phase)%46<8 then band=(band+4)%10 end
 local c=yarn[band+1]
 local fleck=grain-17+(v%2==0 and 5 or -5)-(v%8==0 and 8 or 0)
 return c[1]+fleck,c[2]+fleck,c[3]+fleck
end

-- Two narrow repeats on the banquette backs, sampled across the
-- local short axis. The maroon, teal and cream bands have unequal widths.
local stripes={{88,19,49},{173,43,73},{207,178,142},{43,87,116},{24,32,52},
 {116,21,52},{170,35,68},{73,19,48},{205,182,160},{159,55,75},{85,23,55},
 {182,135,51},{65,93,111},{27,33,48},{162,33,73},{128,20,52}}
local function carpet(index)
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
   if index==8 then
    local c=stripes[1+math.floor(y/16)]
    local f=grain*.55-(y%16==0 and 17 or 0)
    r,g,b=c[1]+f,c[2]+f,c[3]+f
   elseif index==9 then
    -- Looping blue threads in the dark carpet below the banquettes.
    local sweep=math.noise(x/10,y/13,3)
    local loops=math.abs(sweep-.075)<.094 and 1 or 0
    local base=grain*.51+zone*23
    r=50+base+sweep*11
    g=38+base+loops*12
    b=55+base+loops*26
   elseif index>=3 then
    r,g,b=commons(index,x,y,grain)
   elseif index==2 then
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

local function plane(nx,nz,rounded)
 local mesh=service:CreateEditableMesh()
 if not mesh then return end
 local function vid(i,j) return mesh:AddVertex(Vector3.new(8*(i/nx-.5),.025,8*(j/nz-.5))) end
 local function uv(u,v) return mesh:AddUV(Vector2.new(u,v)) end
 local top=mesh:AddNormal(Vector3.yAxis)
 if rounded then
  -- Cut the outline into the mesh. Studio's baked opaque textures
  -- would otherwise show a rectangular patch outside the carpet.
  local hub=mesh:AddVertex(Vector3.new(0,.025,0))
  local mid=uv(.5,.5)
  local last,prev
  for k=0,48 do
   local angle=k*math.pi/24
   local v=math.sin(angle)
   local u=.9*math.cos(angle)*(1-.07*v)+.074*math.sin(4*v)
   local point=mesh:AddVertex(Vector3.new(4*u,.025,4*v))
   local tex=uv(.5+.5*u,.5+.5*v)
   if last then
    local tri=mesh:AddTriangle(hub,point,last)
    mesh:SetFaceNormals(tri,{top,top,top})
    mesh:SetFaceUVs(tri,{mid,tex,prev})
    if k==1 then mesh:AddTriangle(last,point,mesh:AddVertex(Vector3.new(0,-.025,0))) end
   end
   last,prev=point,tex
  end
 else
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
 end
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
 ["Candy stripe"]=8,["Lounge field"]=9,
 ["Commons weave"]=3,["Commons sand"]=4,
 ["Rust weave"]=5,["Slate weave"]=6,["Wine weave"]=7,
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
  if textures[index]==nil then textures[index]=carpet(index) or false end
  local tex=textures[index]
  if not tex then status.fallback=true return end
  local x,z=math.max(1,math.round(p.Size.X/8)),math.max(1,math.round(p.Size.Z/8))
  local shape=if index==9 then "island" else x.."x"..z
  if templates[shape]==nil then templates[shape]=plane(x,z,index==9) or false end
  if not templates[shape] or not p.Parent then return end
  local overlay=templates[shape]:Clone()
  overlay.Size=Vector3.new(p.Size.X,.043,p.Size.Z)
  overlay.CFrame=p.CFrame*CFrame.new(0,p.Size.Y/2-.006,0)
  overlay.TextureContent=tex
  if index>=5 and index<=8 then
   local reverse=overlay:Clone()
   reverse.CFrame=p.CFrame*CFrame.Angles(math.pi,0,0)*CFrame.new(0,p.Size.Y/2-.006,0)
   reverse.Parent=p
  end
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
