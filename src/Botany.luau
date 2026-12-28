-- One reusable original mesh per crown shape. Normal parts already provide every
-- tree in the saved place, including when mesh APIs are unavailable or restricted.
local AS=game:GetService("AssetService")
local forms=require(script.Parent:WaitForChild("PlantForms"))
local vector=Vector3.new
local up=Vector3.yAxis
local amplitude=16

local function makeMesh(name,m,atlas)
 local natural=name:sub(1,5)=="Grove"
 local data=natural and {palette=forms.Oak1.palette,volumes={{0,0,0,.732,.733,.732,3}}} or forms[name]
 local palmTree=name:sub(1,3)=="Fan" or name:sub(1,4)=="Date"
 local grass=name:sub(1,4)=="Rush"
 local random=Random.new(4371+string.byte(name,-1)*359+string.byte(name,1))
 local function sample(a,b) return random:NextNumber(a,b) end
 local palette={}
 for k,hex in data.palette do
  local color=Color3.fromHex(hex)
  palette[k]={}
  for i=1,8 do
   local t=.69+.097*i
   palette[k][i]=m:AddColor(Color3.new(color.R*t,color.G*t,color.B*t),1)
  end
 end
 local function uv(x,y) return m:AddUV(Vector2.new(x,y)) end
 local panels={}
 for i=1,2 do
  local x=.5*(i-1)
  panels[i]={uv(x+.012,.488),uv(x+.488,.488),uv(x+.012,.012),uv(x+.488,.012)}
 end
 local palm=uv(.606,.709)
 local function vert(point,normal,tone,shade,tex)
  return {m:AddVertex(point*amplitude),m:AddNormal(normal.Unit),palette[tone][math.clamp(math.round(shade),1,8)],point,tex or palm}
 end
 local function tri(a,b,c,flip)
  if flip then b,c=c,b end
  local f=m:AddTriangle(a[1],b[1],c[1])
  m:SetFaceNormals(f,{a[2],b[2],c[2]})
  m:SetFaceColors(f,{a[3],b[3],c[3]})
  m:SetFaceUVs(f,{a[5],b[5],c[5]})
 end
 local function sheet(a,b,c,d)
  tri(a,b,c) tri(c,b,d)
  tri(a,c,b) tri(c,d,b)
 end
 local function tuft(row)
  local center=vector(row[1],row[2],row[3])
  local radii=vector(row[4],row[5],row[6])*.5
  local tone=row[7]
  local rings={}
  local function leaf(p,dir)
   local tangent=dir:Cross(math.abs(dir.X)>.82 and Vector3.zAxis or Vector3.xAxis).Unit
   local left=tangent:Cross(dir).Unit
   local f=sample(0,math.pi*2)
   local side=tangent*math.cos(f)+left*math.sin(f)
   local light=sample(3.6,6.2)+dir.Y*1.387+center.Y*2.78
   local sprig=(dir*.768+side*sample(-.693,.693)+up*sample(-.32,.344)).Unit
   local across=side:Cross(sprig).Unit
   local spread=natural and sample(.625,.951) or sample(.504,.799)
   local width=across*radii*spread
   local shade=random:NextInteger(1,6)
   local outward=(dir+up*.616+side*.369).Unit
   local atlas=panels[random:NextInteger(1,2)]
   local base=p-sprig*radii*(natural and .517 or .475)
   local tip=p+sprig*radii*(sample(.392,.717))
   local a=vert(base-width*.775,outward-side*.255,tone,light-1.5,atlas[1])
   local b=vert(base+width*.775,outward+side*.417,tone,light-.411,atlas[2])
   local c=vert(tip-width,outward-up*.251,shade,light+.843,atlas[3])
   local d=vert(tip+width,outward+up*.173,shade,light+1.3,atlas[4])
   sheet(a,b,c,d)
  end
  local function packed(dir)
   return uv(.25+.213*dir.X,.747+.171*dir.Y+.051*dir.Z)
  end
  -- Staggered latitude bands avoid a visible grid. Each outer point carries
  -- distinct, double-sided blades, keeping the outline irregular from below.
  local rows=natural and 3 or 4
  local segments=natural and 6 or 8
  for i=1,rows do
   local row={}
   rings[i]=row
   for j=1,segments do
    local pitch=(i/(rows+1)-.5)*math.pi+sample(-.165,.165)
    local a=(j+i*.431+sample(-.148,.148))*math.pi*2/segments
    local dir=vector(math.cos(a)*math.cos(pitch),math.sin(pitch),math.sin(a)*math.cos(pitch))
    local p=center+dir*radii*sample(.701,1.022)
    row[j]=vert(p,dir+up*.286,tone,3.25+center.Y*2.61+dir.Y*2.1+sample(-.84,.84),packed(dir))
    if natural or j%2==0 or i==3 then leaf(p,dir) end
   end
  end
  local top=vert(center+up*radii,up,tone,6.94,packed(up))
  local bottom=vert(center-up*radii,-up,tone,1.11,packed(-up))
  for j=1,segments do
   local k=j%segments+1
   tri(bottom,rings[1][j],rings[1][k])
   tri(top,rings[rows][k],rings[rows][j])
   for i=1,rows-1 do
    local low,high=rings[i],rings[i+1]
    tri(low[j],high[j],low[k])
    tri(low[k],high[j],high[k])
   end
  end
 end
 local function frond(row,isFan)
  local a,r,rise,tip,width,tone=table.unpack(row)
  local axis=vector(math.cos(a),0,-math.sin(a))
  local side=axis:Cross(up)
  local base=-.061
  local drop=sample(.067,.13)
  local function arc(t)
   local h=base+(tip-base)*t+(rise*1.72+.315)*t*(1-t)
   return axis*r*t+up*h
  end
  local function normal(t)
   return (up*r-axis*(tip-base+(rise*1.72+.315)*(1-2*t))).Unit
  end
  for i=0,4 do
   local t=i*.2
   local function midline(t,sign)
    return vert(arc(t)+side*(.006-.004*t)*sign,normal(t),2,5.1,uv(.71+.031*sign,.55+.363*t))
   end
   sheet(midline(t,-1),midline(t,1),midline(t+.2,-1),midline(t+.2,1))
  end
  if isFan then
   local n=14
   local function point(t,s,j)
    local w=width*(t-.431)*s
    local f=arc(t-math.abs(s)^2*(t-.431)*.314)
    local delta=(j%2==1 and .117 or 0)*width*(t-.431)*1.426
    return vert(f+side*w-up*(delta+s*s*drop*.444*(t-.431)),normal(t)+side*(j%2==1 and .392 or -.392),tone,3.56+2.38*t+(j%2==1 and -1.173 or 1.042),uv(.749+.222*s,.528+.418*t))
   end
   for i=0,n-1 do
    local s=2*i/n-1
    local t=2*(i+1)/n-1
    local endT=sample(.915,1.035)
    sheet(point(.461,s,i),point(.461,t,i+1),point(.814,s,i),point(.814,t,i+1))
    sheet(point(.814,s,i),point(.814,t,i+1),point(endT,s+.021,i),point(endT,t-.038,i+1))
   end
  else
   for j=1,20 do
    local t=.109+.041*j
    for _,sign in {-1,1} do
     local v=normal(t)+side*sign*.649
     local length=width*sample(.395,.609)*math.sin(t*math.pi)^.654
     local direction=(side*sign+axis*sample(.382,.831)-up*sample(.371,.89))*length
     local h=sample(3.7,7.24)
     local a=vert(arc(t),v,tone,h-1.492)
     local b=vert(arc(t+.038),v,tone,h)
     local c=vert(arc(t+.009)+direction,v,tone,h-.646)
     local d=vert(arc(t+.027)+direction*1.11,v,tone,h+.699)
     sheet(a,b,c,d)
    end
   end
  end
 end
 if grass then
  -- Fountain grass fans out from a small root ball. The outer blades
  -- bend under their own weight and the seed heads sit above the crown.
  for i=1,76 do
   local a=i*2.399963+.21*sample(-1,1)
   local u=vector(math.cos(a),0,math.sin(a))
   local v=up:Cross(u)
   local d=sample(.087,.497)
   local start=u*(.24*d)-up*.5
   local h=sample(.83,1.064)-d*.553
   local s=sample(-.173,.173)
   local seed=i%9==0
   if seed then d*=.604 h=sample(.823,1.01) end
   local width=sample(.006,.018)
   local previous,other
   local tone=random:NextInteger(1,5)
   for j=0,4 do
    local t=j/4
    local tip=seed and j>=3
    local p=start+u*d*t*(.46+t*.54)+v*(t*t*s)+up*(h*t-(if seed then .037 else 1.61*d*d)*t^3)
    local normal=(u+v*(.26+.46*t)+up*(t*.79-.18)).Unit
    local w=v*(if tip then .018*(if j==4 then .56 else 1) else width*(1-.941*t))
    local k=if tip then 6 else tone
    local r=vert(p+w,normal,k,1.2+t*5.2)
    local l=vert(p-w,normal,k,1.8+t*5.2)
    if previous then sheet(previous,other,r,l) end
    other=l previous=r
   end
  end
 end
 for i,row in data.volumes do
  if #row==7 then tuft(row) else frond(row,name:sub(1,3)=='Fan') end
  if i%9==0 then task.wait() end
 end
 local result,content=AS:CreateDataModelContentAsync(Content.fromObject(m))
 if result~=Enum.CreateContentResult.Success then error(tostring(result)) end
 local part=AS:CreateMeshPartAsync(content,{CollisionFidelity=Enum.CollisionFidelity.Box,RenderFidelity=Enum.RenderFidelity.Automatic})
 part.Color=Color3.new(1,1,1)
 part.Material=Enum.Material.Grass
 if palmTree or grass then
  part.TextureContent=Content.fromObject(atlas.color)
 else
  atlas.surface:Clone().Parent=part
 end
 part.CanCollide=false
 part.CanTouch=false
 part.CanQuery=false
 part.Anchored=true
 part.Name=name:sub(1,-2)..' leaves'
 return {part=part,center=m:GetCenter()/amplitude,size=m:GetSize()/amplitude,faces=#m:GetFaces()}
end

-- Use only local copies of the generated geometry. Streamed-out anchors take
-- their children with them. On stream-in the original visible leaves are a complete
-- fallback until their shared template exists. No server-side mesh distribution.
local tones={Holly=Color3.fromRGB(129,151,83),Oak=Color3.fromRGB(101,126,68),Myrtle=Color3.fromRGB(125,141,73),Magnolia=Color3.fromRGB(83,114,75),Cypress=Color3.fromRGB(107,139,79)}
local names={Crown=true,Woodland=true,Oak=true,Canopy=true,["Oak foliage"]=true}
local function identify(anchor)
 if not anchor:IsA("BasePart") or anchor.CanCollide then return end
 local pos=anchor.Position
 local k=math.floor(3.36*pos.X+8.32*pos.Z)
 if names[anchor.Name] and anchor:IsA("Part") and anchor.Shape==Enum.PartType.Ball then
  return "Grove"..(1+k%3),true,k
 end
 local key=anchor.Name:match("^Crown (%w+)$")
 if key and forms[key] then return key,false,k end
end

return function(campus,preview)
 local status={types=0,trees=0,grasses=0,shrubs=0,faces=0,failures=0,background=0}
 local success,atlas=pcall(require(script.Parent:WaitForChild("LeafAtlas")))
 if not success or not atlas then
  status.fallback=true
  status.reason=tostring(atlas)
  return status
 end
 local models={}
 local function prepare(name)
  if models[name]~=nil then return models[name] end
  local allocated,m=pcall(AS.CreateEditableMesh,AS)
  if not allocated or not m then status.fallback=true return end
  local ok,shape=pcall(makeMesh,name,m,atlas)
  m:Destroy()
  if not ok then
   status.failures+=1
   status.reason=tostring(shape)
   models[name]=false
   return
  end
  status.types+=1
  models[name]=shape
  return shape
 end
 local function hide(item)
  if not item:IsA("BasePart") or item.Name=="Foliage detail" then return end
  if preview then item.Transparency=1 else item.LocalTransparencyModifier=1 end
 end
 local function replace(anchor)
  local name,wild,k=identify(anchor)
  if not name then return end
  local shape=prepare(name)
  if not shape or not anchor.Parent then return end
  local clone=anchor:FindFirstChild("Foliage detail")
  if not clone then
   clone=shape.part:Clone()
   clone.Name="Foliage detail"
   if wild then
    clone.Size=anchor.Size
    clone.CFrame=anchor.CFrame
   else
    clone.Size=shape.size*anchor.Size
    clone.CFrame=anchor.CFrame*CFrame.new(shape.center*anchor.Size)
   end
   local appearance=clone:FindFirstChildOfClass("SurfaceAppearance")
   if appearance then
    local c=wild and anchor.Color or tones[name:sub(1,-2)]
    local scale=(wild and 1.162 or 1.03)+.026*(k%7-3)
    appearance.Color=Color3.new(c.R*scale,c.G*scale,c.B*scale)
   end
   clone.Parent=anchor
   if wild then status.background+=1
   elseif name:sub(1,5)=="Holly" then status.shrubs+=1
   elseif name:sub(1,4)=="Rush" then status.grasses+=1
   else status.trees+=1 end
   status.faces+=shape.faces
  end
  if wild then
   hide(anchor)
  else
   for _,v in anchor:GetChildren() do hide(v) end
  end
 end
 local row={}
 local start=1
 local busy=false
 local function apply()
  local nextBreak=os.clock()+(preview and .035 or .0026)
  while start<=#row do
   local anchor=row[start]
   start+=1
   if anchor.Parent then replace(anchor) end
   if os.clock()>=nextBreak then
    task.wait()
    nextBreak=os.clock()+(preview and .035 or .0026)
   end
  end
  table.clear(row)
  start=1
  busy=false
 end
 local function added(v)
  if identify(v) then
   table.insert(row,v)
   if not busy and not preview then busy=true task.defer(apply) end
  end
 end
 local function bind(folder,detailed)
  if not preview then
   folder.ChildAdded:Connect(added)
   if detailed then
    folder.DescendantAdded:Connect(function(p)
     if p.Name=="Foliage detail" or not p:IsA("BasePart") then return end
     local a=p.Parent
     if a and a.Parent==folder and a:FindFirstChild("Foliage detail") then hide(p) end
    end)
   end
  end
  for _,v in folder:GetChildren() do added(v) end
 end
 for _,key in {"Botanical","Promenade","Landscape","KnightsPlaza","TowerCourt","UnionGrounds"} do
  bind(campus:WaitForChild(key),key~="Promenade" and key~="Landscape")
 end
 local buildings=campus:FindFirstChild("Buildings")
 if buildings then
  local planted={a308490434=true,a308490448=true,a308490548=true,a315870026=true}
  local function watch(model)
   if planted[model.Name] then bind(model,true) end
  end
  if not preview then buildings.ChildAdded:Connect(watch) end
  for _,model in buildings:GetChildren() do watch(model) end
 end
 if preview then apply() end
 return status
end
