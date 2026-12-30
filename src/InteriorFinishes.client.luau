local finish=require(game.ReplicatedStorage:WaitForChild("Finishes"))
local buildings=workspace:WaitForChild("Campus"):WaitForChild("Buildings")
finish(buildings:WaitForChild("a308490548"),false)

-- The DEC photo shows one lunar panorama across the three screens.
-- Generate an original landscape only when the projectors stream in.
-- Room geometry, lighting and furniture work with plain screens too.
local panels={
 ["Projection left"]={Enum.NormalId.Right,0,286},
 ["Projection wall"]={Enum.NormalId.Back,286,222},
 ["Projection right"]={Enum.NormalId.Left,508,286},
}
local library=buildings.a308490548
local image
local waiting={}
local creating=false
local function lunar()
 local size=Vector2.new(794,160)
 local asset=game:GetService("AssetService"):CreateEditableImage({Size=size})
 if not asset then return end
 local pixels=buffer.create(794*160*4)
 local noise=math.noise
 for x=0,793 do
  local horizon=69+noise(x/111,.35)*20+noise(x/26,1.79)*7+noise(x/6,.57)*2
  local ridge=99+noise(x/73,5.1)*19+noise(x/11,2.6)*6
  for y=0,159 do
   local shade=24+y*.22
   if y>horizon then
    local depth=y-horizon
    local rough=noise(x/7,y/5,2.25)*44+noise(x*.72,y*.91,.563)*28
    local lit=noise((x+y*.57)/22,y/36,1.73)
    shade=197-math.min(depth*2.35,66)+rough+lit*117
    if y>ridge then
     local t=y-ridge
     local patch=noise(x/14,(y+x*.19)/5,8.3)
     shade=180+rough+patch*175-math.min(t*1.7,87)
     if patch<-.18 then shade*=.48 end
    end
   end
   local c=math.clamp(math.floor(shade),12,235)
   buffer.writeu32(pixels,(y*794+x)*4,0xff000000+c+(c+6)*256+(c+12)*65536)
  end
  if x%32==31 then task.wait() end
 end
 asset:WritePixelsBuffer(Vector2.zero,size,pixels)
 return asset
end
local function show(p)
 if not p.Parent or p:FindFirstChild("Immersion") then return end
 local slice=panels[p.Name]
 local gui=Instance.new("SurfaceGui")
 gui.Name="Immersion"
 gui.Face=slice[1]
 gui.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize
 gui.CanvasSize=Vector2.new(slice[3],160)
 gui.LightInfluence=.08
 gui.MaxDistance=95
 local frame=Instance.new("ImageLabel")
 frame.Size=UDim2.fromScale(1,1)
 frame.BackgroundTransparency=1
 frame.ImageContent=Content.fromObject(image)
 frame.ImageRectOffset=Vector2.new(slice[2],0)
 frame.ImageRectSize=gui.CanvasSize
 frame.Parent=gui
 gui.Parent=p
end
local function project(p)
 if not panels[p.Name] or not p:IsA("BasePart") then return end
 if image then show(p) return end
 if image==false then return end
 table.insert(waiting,p)
 if creating then return end
 creating=true
 task.defer(function()
  local ok,result=pcall(lunar)
  image=ok and result or false
  if image then
   for _,panel in waiting do show(panel) end
  end
  table.clear(waiting)
 end)
end
library.ChildAdded:Connect(project)
for name in panels do
 local p=library:FindFirstChild(name)
 if p then project(p) end
end
