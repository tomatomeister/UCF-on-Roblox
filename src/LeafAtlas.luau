-- Local, procedural plant texture. Two cutout sprigs, shaded filler and a pleated
-- palm blade share one 512 px sheet. No uploaded or external images.
local service=game:GetService("AssetService")
return function()
 local pixels=buffer.create(512*512*4)
 local rng=Random.new(33018)
 local function sample(a,b)return rng:NextNumber(a,b) end
 local function pigment(value,shade)
  local v=math.clamp(math.floor(value),40,245)
  local r=math.min(255,math.floor(v*shade))
  local b=math.floor(v*.892)
  return 0xff000000+b*65536+v*256+r
 end
 local function dot(x,y,tone)
  if x<0 or y<0 or x>=512 or y>=512 then return end
  buffer.writeu32(pixels,4*(512*math.floor(y)+math.floor(x)),tone)
 end
 local function stroke(x,y,X,Y,r,tone)
  local n=math.ceil(math.max(math.abs(X-x),math.abs(Y-y)))
  for j=0,n do
   local t=j/math.max(1,n)
   local u=x+(X-x)*t
   local v=y+(Y-y)*t
   for dx=-r,r do for dy=-r,r do dot(u+dx,v+dy,tone) end end
  end
 end
 local function leaf(x,y,d,l,w,v)
  local c,s=math.cos(d),math.sin(d)
  local hues={pigment(v*.781,.956),pigment(v,1.015),pigment(v*1.096,1.062)}
  for i=0,math.ceil(l) do
   local h=math.sin(math.pi*i/math.ceil(l))^.794*w
   local off=h*.267
   for j=-math.floor(h),math.floor(h) do
    local a,b=x+c*i-s*(j+off),y+s*i+c*(j+off)
    dot(a,b,hues[j<0 and 1 or j>0 and 2 or 3])
   end
  end
 end
 -- Dark dense inner foliage and the fine lengthwise veins of palm leaves.
 for y=256,511 do
  if y%64==0 then task.wait() end
  for x=0,255 do
   local v=135+sample(-22,22)+math.noise(x*.021,y*.021,4)*61
   dot(x,y,pigment(v,.969))
   local value=144+68*math.abs(math.sin(x*.179+y*.009))+sample(-14,14)
   dot(x+256,y,pigment(value,1.026))
  end
 end
 for i=1,1164 do
  if i%352==0 then task.wait() end
  leaf(sample(10,236),sample(271,499),sample(0,6.28),sample(7,24),sample(2,7),sample(119,238))
 end
 local function fray(cx,typeIndex)
  local tilt=sample(-.102,.132)
  local function twig(x,y,dir,span,level)
   local c,s=math.cos(dir),math.sin(dir)
   local stopX=x+c*span
   local stopY=y+s*span
   stroke(x,y,stopX,stopY,level>1 and 1 or 0,pigment(level>1 and 111 or 153,1.137))
   local k=level==2 and 8 or 5
   for i=1,k do
    local t=(i-.51)/k
    local a=x+(stopX-x)*t
    local b=y+(stopY-y)*t
    for _,sign in {-1,1} do
     local angle=dir+sign*sample(.532,1.31)
     if level==2 then
      local length=73*math.sin(.283+t*2.589)^.73*sample(.709,1.069)
      twig(a,b,angle,length,1)
     elseif level==1 then
      local length=sample(14,32)
      twig(a,b,angle,length,0)
     else
      local l=sample(7,17)*(typeIndex==1 and 1 or .826)
      leaf(a,b,angle,l,l*sample(.201,.387),sample(149,248))
     end
    end
   end
  end
  twig(cx,232,-math.pi/2+tilt,172,2)
 end
 fray(128,1)
 task.wait()
 fray(384,2)
 -- Copied out of quadrants can cause border bleed. Each transparent edge is
 -- padded with the same foliage tint to avoid a black fringe in lower mips.
 for y=0,255 do
  for x=0,511 do
   local i=4*(512*y+x)
   if x%256<5 or x%256>250 or y<5 or y>250 or buffer.readu32(pixels,i)==0 then
    buffer.writeu32(pixels,i,0x00a8bfbb)
   end
  end
 end
 local img=service:CreateEditableImage({Size=Vector2.new(512,512)})
 if not img then return end
 img:WritePixelsBuffer(Vector2.zero,img.Size,pixels)
 local rough=service:CreateEditableImage({Size=Vector2.new(8,8)})
 local maps={ColorMap=Content.fromObject(img)}
 if rough then
  rough:DrawRectangle(Vector2.zero,rough.Size,Color3.new(.918,.918,.918),0,Enum.ImageCombineType.Overwrite)
  maps.RoughnessMap=Content.fromObject(rough)
 end
 local surface=service:CreateSurfaceAppearanceAsync(maps)
 surface.AlphaMode=Enum.AlphaMode.Transparency
 return {surface=surface,color=img,roughness=rough}
end
