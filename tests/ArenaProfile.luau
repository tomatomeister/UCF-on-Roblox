-- Run in the desktop client in a disposable local Play test. Measure the
-- streamed view from midcourt and the upper level after assets have settled.
local mp=require("@rbx/LibMP")
local control=mp.Control
if not control:IsBackendReady() then return "MicroProfiler unavailable" end
local player=game.Players.LocalPlayer
local c=player.Character
local root=c.HumanoidRootPart
local cam=workspace.CurrentCamera
local pos,mode,frame,focus=c:GetPivot(),cam.CameraType,cam.CFrame,cam.Focus
local function at(x,y,z)
 local co,si=.8889934633091565,-.45791988621765645
 return Vector3.new(270.1826715884+co*x-si*y,z,-610.0072743217-si*x-co*y)*3.57
end
local function profile(label,p,target)
 cam.CameraType=Enum.CameraType.Scriptable
 cam.CFrame=CFrame.lookAt(p,target)
 cam.Focus=CFrame.new(target)
 task.wait(4)
 local model=workspace.Campus.Buildings.a315876460
 local seats,meshSeats,backs,fabrics=0,0,0,0
 for _,o in model:GetChildren() do
  if o:IsA("Seat") then
   seats+=1
   local back=o:FindFirstChild("Chair shell") or o:FindFirstChild("Upholstery")
   if back then backs+=1 end
   local detail=o:FindFirstChild("Molded seat")
   if detail then
    assert(back and o.LocalTransparencyModifier==1 and back.LocalTransparencyModifier==1)
    assert(detail:IsA("MeshPart") and not detail.CanCollide and o.CanCollide and not o.CanTouch)
    assert((detail.Position-o.Position).Magnitude<1.249)
    local fabric=detail:FindFirstChild("Woven fabric")
    if fabric then
     assert(back.Name=="Upholstery" and fabric:IsA("SurfaceAppearance"))
     assert(fabric.Color==o.Color,"upholstery tint")
     fabrics+=1
    end
    meshSeats+=1
   end
  end
 end
 local skin=model:FindFirstChild("Finish • Tournament maple")
 local textured=skin and skin:FindFirstChild("Surface finish")~=nil or false
 control:SetFrameLimit(128)
 control:EnableProfiler(true)
 control:EnableCapture(true)
 task.wait(4.5)
 local raw=control:CaptureToBufferSync()
 control:EnableProfiler(false)
 local session=assert(mp.Session.OpenFromBuffer(raw))
 local global=session:FetchGlobalDesc()
 local low,high=session:GetFrameIdMin(),session:GetFrameIdMax()
 local samples={}
 for i=low+2,high-1 do
  local f=session:GetFrameDesc(i)
  local ms=(f:TickEndCpu()-f:TickStartCpu())*global.TickToMsCpu
  if ms>0 and not f:IsIncomplete() then table.insert(samples,ms) end
 end
 table.sort(samples)
 local function pct(pct) return math.round((samples[math.ceil(#samples*pct)] or 0)*100)/100 end
 return {view=label,seats=seats,molded=meshSeats,fabrics=fabrics,backrests=backs,textured=textured,frames=#samples,medianMs=pct(.5),p95Ms=pct(.95),maxMs=pct(1)}
end
local ok,out=pcall(function()
 local p=at(-4.767,.225,1.565)
 player:RequestStreamAroundAsync(p,6)
 c:PivotTo(CFrame.new(p))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(5)
 local a=profile("court",at(-8.61,-15.376,1.793),at(2.364,6.55,4.382))
 local b=profile("upper",at(-40.84,6.749,12.984),at(2.124,-6.124,3.756))
 return {width=cam.ViewportSize.X,height=cam.ViewportSize.Y,court=a,upper=b}
end)
control:EnableProfiler(false)
player:RequestStreamAroundAsync(pos.Position,5)
c:PivotTo(pos)
root.AssemblyLinearVelocity=Vector3.zero
cam.CameraType,cam.CFrame,cam.Focus=mode,frame,focus
if not ok then return tostring(out) end
return out
