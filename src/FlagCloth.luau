-- Flag at the south end of Memory Mall. Two edges are tied to the halyard.
-- Integrate the unit tangent down the fly, then twist each cross section around
-- it. The centre seam keeps its length through all phases of a gust.
local service=game:GetService("AssetService")
local run=game:GetService("RunService")
local sin,cos=math.sin,math.cos
local width,height=6.84*3.57,3.6*3.57
local count,rows=34,13
local function weave()
 local w,h=741,390
 local red,white,blue=0xff3731ad,0xffe9f4f6,0xff653d23
 local raw=buffer.create(w*h*4)
 for y=0,h-1 do
  local stripe=math.floor(y/30)%2==0 and red or white
  for x=0,w-1 do
   buffer.writeu32(raw,4*(y*w+x),(y<210 and x<296) and blue or stripe)
  end
  if y%48==0 then task.wait() end
 end
 local function star(cx,cy)
  -- Scan-convert ten edges with the top point upright.
  local pts={}
  for j=0,10 do
   local a=math.pi*j/5-math.pi*.5
   local r=j%2==0 and 11.68 or 4.48
   table.insert(pts,Vector2.new(cx+r*cos(a),cy+r*sin(a)))
  end
  for y=math.ceil(cy-12),math.floor(cy+12) do
   local cuts={}
   for j=1,10 do
    local a,b=pts[j],pts[j+1]
    if (a.Y>y)~=(b.Y>y) then
     table.insert(cuts,a.X+(b.X-a.X)*(y-a.Y)/(b.Y-a.Y))
    end
   end
   table.sort(cuts)
   for j=1,#cuts-1,2 do
    for x=math.ceil(cuts[j]),math.floor(cuts[j+1]) do buffer.writeu32(raw,4*(y*w+x),white) end
   end
  end
 end
 for y=1,9 do
  for x=1,5+y%2 do star(296*(x-(y%2)*.5)/6,y*21) end
 end
 local img=service:CreateEditableImage({Size=Vector2.new(w,h)})
 assert(img,"No flag image budget")
 img:WritePixelsBuffer(Vector2.zero,img.Size,raw)
 return img
end

local function sew(m)
 local v,uv,front,back={},{},{},{}
 for i=0,count do
  for j=0,rows do
   local n=i*(rows+1)+j+1
   v[n]=m:AddVertex(Vector3.zero)
   uv[n]=m:AddUV(Vector2.new(i/count,j/rows))
   front[n]=m:AddNormal()
   back[n]=m:AddNormal()
  end
 end
 local function triangle(a,b,c,normals)
  local f=m:AddTriangle(v[a],v[b],v[c])
  m:SetFaceNormals(f,{normals[a],normals[b],normals[c]})
  m:SetFaceUVs(f,{uv[a],uv[b],uv[c]})
 end
 for i=0,count-1 do
  for j=0,rows-1 do
   local p=i*(rows+1)+j+1
   local r=p+rows+1
   triangle(p,p+1,r,front)
   triangle(p+1,r+1,r,front)
   triangle(p,r,p+1,back)
   triangle(p+1,r,r+1,back)
  end
 end
 return v
end

local function shape(m,verts,t,wind)
 local s=math.clamp(wind.Magnitude/13,0,1.6)
 local pressure=math.clamp(s+.147*sin(.824*t)+.092*sin(1.42*t),.13,1.36)
 local p=Vector3.new(0,-height*.5,0)
 local step=width/count
 local head,tail
 for i=0,count do
  local u=i/count
  local phase=9.442*u-4.02*t+.32*sin(t*.538)
  local bend=(.131+.464*u)*sin(phase)+.177*u*sin(2.332*phase-1.369*t)
  local sag=(.105+.236*u)/(pressure+.19)+.146*u*sin(phase-1.612)
  local yaw=bend+.098*sin(.936*t)
  local tangent=Vector3.new(cos(yaw)*cos(sag),-sin(sag),sin(yaw)*cos(sag))
  if i>0 then p+=tangent*step end
  local twist=u*(.126*sin(phase+.31)+.094*sin(phase*1.43))
  local down=Vector3.new(0,-cos(twist),sin(twist))
  for j=0,rows do
   local at=p+down*((j/rows-.5)*height)
   m:SetPosition(verts[i*(rows+1)+j+1],at)
   if i==0 and j==0 then head=at elseif i==count and j==0 then tail=at end
  end
 end
 return head,tail
end
local function create(origin,t)
 local m=service:CreateEditableMesh()
 assert(m,"No flag mesh budget")
 local vertices=sew(m)
 local wind=workspace.GlobalWind
 shape(m,vertices,t,wind)
 local img=weave()
 local part=service:CreateMeshPartAsync(Content.fromObject(m),{CollisionFidelity=Enum.CollisionFidelity.Box})
 part.Name="Moving colours"
 part.CanCollide=false part.CanQuery=false part.CanTouch=false part.Anchored=true
 part.Material=Enum.Material.Fabric
 part.Color=Color3.new(1,1,1)
 part.TextureContent=Content.fromObject(img)
 local function place()
  local direction=workspace.GlobalWind*Vector3.new(1,0,1)
  local axis=direction.Magnitude>.05 and direction.Unit or origin.CFrame.RightVector
  -- Vertices are in halyard space. Preserve the fixed edge as the pivot.
  part.CFrame=CFrame.fromMatrix(origin.Position,axis,Vector3.yAxis)
 end
 place()
 local function tickAt(time)
  local a,b=shape(m,vertices,time,workspace.GlobalWind)
  place()
  return a,b
 end
 return {part=part,image=img,mesh=m,step=tickAt}
end
local function isNative(p) return p.Name=="Folded cloth" or p.Name=="White star" end
return function(mall,preview)
 local running,loading,anchor,heartbeat
 local function show(p)
  if isNative(p) then p.LocalTransparencyModifier=running and 1 or 0 end
 end
 local function reset()
  if heartbeat then heartbeat:Disconnect() heartbeat=nil end
  if running then
   running.part:Destroy() running.image:Destroy() running.mesh:Destroy()
   running=nil
  end
  for _,p in mall:GetChildren() do show(p) end
 end
 local function install(p)
  if p.Name~="Flag halyard" then show(p) return end
  anchor=p
  if loading or running then return end
  loading=true
  local ok,state=pcall(create,p,preview and .38 or time())
  loading=false
  if not ok then return {error=tostring(state)} end
  running=state
  if p.Parent~=mall then
   reset()
   if anchor and anchor.Parent==mall then return install(anchor) end
   return
  end
  state.part.Parent=p
  for _,q in mall:GetChildren() do show(q) end
  if preview then
   local first,a=state.step(0)
   local second,b=state.step(.38)
   return {faces=#state.mesh:GetFaces(),motion=(a-b).Magnitude,fixed=first.Magnitude+second.Magnitude,centre=tostring(state.part.Position)}
  end
  local elapsed=0
  heartbeat=run.Heartbeat:Connect(function(dt)
   elapsed+=dt
   if elapsed<.033 or not workspace.CurrentCamera then return end
   local distance=(workspace.CurrentCamera.CFrame.Position-p.Position).Magnitude
   local limit=distance<365 and .033 or distance<725 and .075 or .25
   if elapsed<limit then return end
   elapsed=0
   if distance<1250 then state.step(time()) end
  end)
 end
 if not preview then
  mall.ChildAdded:Connect(install)
  mall.ChildRemoved:Connect(function(p)
   if p==anchor then anchor=nil reset() end
  end)
 end
 local p=mall:FindFirstChild("Flag halyard")
 if p then return install(p) end
end
