-- Rebuild site-aligned surface finishes only on clients with a mesh budget.
-- The server's collision, model geometry and untextured appearance are independent.
local storage=game:GetService("ReplicatedStorage")
local asset=game:GetService("AssetService")
local encoder=game:GetService("EncodingService")
local blocks=storage:WaitForChild("SurfaceMaps")
local function pixels(name,n,count)
 local chunks=table.create(count)
 for i=1,count do chunks[i]=require(blocks:WaitForChild(name..i)) end
 local raw=encoder:Base64Decode(buffer.fromstring(table.concat(chunks)))
 assert(encoder:GetDecompressedBufferSize(raw,Enum.CompressionAlgorithm.Zstd)==n*n*4,name)
 local unpacked=encoder:DecompressBuffer(raw,Enum.CompressionAlgorithm.Zstd)
 local img=asset:CreateEditableImage({Size=Vector2.new(n,n)})
 assert(img,"Image budget")
 img:WritePixelsBuffer(Vector2.zero,img.Size,unpacked)
 return img
end
local materialCache={}
local sources={}
local function material(name)
 if materialCache[name] then return materialCache[name] end
 local taps=require(blocks:WaitForChild(name))
 local maps={}
 local images={}
 for channel,params in taps do
  local img=pixels(name..channel,params[1],params[2])
  images[channel]=img
  maps[channel]=Content.fromObject(img)
  task.wait()
 end
 local finish=asset:CreateSurfaceAppearanceAsync(maps)
 finish.Name=name
 sources[name]=images
 materialCache[name]=finish
 return finish
end
local function tessellate(mesh,d)
 local verts,uvs,tones={},{},{}
 local up=mesh:AddNormal(Vector3.yAxis)
 local turf=d.material=="Turf"
 local white=mesh:AddColor(Color3.new(1,1,1),1)
 local c,s=math.cos(d.angle),math.sin(d.angle)
 local pts=d.points
 local x1,y1=pts[1],pts[2]
 for k=1,#pts,2 do
  local x,y=pts[k],pts[k+1]
  local i=(k+1)/2
  verts[i]=mesh:AddVertex(Vector3.new(x*3.57,0,-y*3.57))
  uvs[i]=mesh:AddUV(Vector2.new((c*x-s*y)/d.tile,-(s*x+c*y)/d.tile))
  if turf then
   local a,b=x+d.x,y+d.y
   local grain=math.noise(a/13,b/20,.112)
   local mottling=math.noise(a/3,b/4,.433)
   local dried=math.clamp(math.noise(a/9,b/15,5)+.108,0,1)
   local band=math.cos(math.pi*(x-x1)/1.62)*(b>220 and .037 or .014)
   local v=.895+.177*grain+.074*mottling+band
   tones[i]=mesh:AddColor(Color3.new(math.min(1,v+.191*dried),math.min(1,v-.102*dried),math.min(1,v-.223*dried)),1)
  else tones[i]=white end
 end
 local t=d.triangles
 for j=1,#t,3 do
  local a,b,e=t[j],t[j+1],t[j+2]
  local f=mesh:AddTriangle(verts[a],verts[b],verts[e])
  mesh:SetFaceNormals(f,{up,up,up})
  mesh:SetFaceColors(f,{tones[a],tones[b],tones[e]})
  mesh:SetFaceUVs(f,{uvs[a],uvs[b],uvs[e]})
  if j%1152==1 then task.wait() end
 end
 -- Tiny concealed return keeps a valid vertical extent on perfectly flat meshes.
 local p=mesh:AddVertex(Vector3.new(x1*3.57,-.052,-y1*3.57))
 local f=mesh:AddTriangle(verts[2],verts[1],p)
 mesh:SetFaceUVs(f,{uvs[2],uvs[1],uvs[1]})
 local ok,data=asset:CreateDataModelContentAsync(Content.fromObject(mesh))
 assert(ok==Enum.CreateContentResult.Success,tostring(ok))
 return data
end
local function make(d)
 local finish=material(d.material):Clone()
 finish.Color=Color3.fromHex(d.tint)
 local m=asset:CreateEditableMesh()
 assert(m,"Mesh budget")
 local success,data=pcall(tessellate,m,d)
 m:Destroy()
 if not success then error(data) end
 local part=asset:CreateMeshPartAsync(data,{CollisionFidelity=Enum.CollisionFidelity.Box})
 part.Name="Surface finish"
 part.CanCollide=false part.CanTouch=false part.CanQuery=false
 part.CastShadow=false part.Anchored=true
 part.Color=Color3.new(1,1,1)
 part.Material=Enum.Material.SmoothPlastic
 finish.Parent=part
 return part
end

return function(place,definitions,preview)
 local queue,library={},{}
 local state={surfaces=0,errors=0,triangles=0}
 local active=false
 local function bind(obj)
  if obj.Parent~=place or obj:FindFirstChild("Surface finish") then return end
  local d=definitions[obj.Name]
  local saved=library[obj.Name] or make(d)
  library[obj.Name]=saved
  if obj.Parent~=place then return end
  local model=saved:Clone()
  -- Local Y=0 is the finished face. Recentring on the hidden return would
  -- leave the inlaid panels behind the native floor at close range.
  model.CFrame=obj.CFrame
  model.Parent=obj
  state.surfaces+=1
  state.triangles+=#d.triangles/3
 end
 local function drain()
  local head=1
  while head<=#queue do
   local ok,reason=pcall(bind,queue[head])
   head+=1
   if not ok then
    state.errors+=1
    state.reason=tostring(reason)
    if state.errors>=3 then break end
   end
   task.wait()
  end
  table.clear(queue)
  active=false
 end
 local function enqueue(p)
  if not definitions[p.Name] or not p:IsA("BasePart") or state.errors>=3 then return end
  table.insert(queue,p)
  if not active and not preview then active=true task.defer(drain) end
 end
 if not preview then place.ChildAdded:Connect(enqueue) end
 for _,p in place:GetChildren() do enqueue(p) end
 if preview then drain() end
 return state
end
