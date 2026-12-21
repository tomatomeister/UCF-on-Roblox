-- Studio client only. Compare frame pacing with the same warm, streamed view.
-- The helper module belongs to Studio and is never required by the game.
local MP=require("@rbx/LibMP")
local control=MP.Control
if not control:IsBackendReady() then return "MicroProfiler unavailable" end
local player=game.Players.LocalPlayer
local c=player.Character
local root=c.HumanoidRootPart
local cam=workspace.CurrentCamera
local pos,mode,frame,focus=c:GetPivot(),cam.CameraType,cam.CFrame,cam.Focus
local p=Vector3.new(-194.622,1.915,281.5179)*3.57
local target=Vector3.new(-169.2225,6.565,218.8691)*3.57
local function profile()
 player:RequestStreamAroundAsync(p,5)
 c:PivotTo(CFrame.new(p+Vector3.new(0,0,9)))
 root.AssemblyLinearVelocity=Vector3.zero
 cam.CameraType=Enum.CameraType.Scriptable
 cam.CFrame=CFrame.lookAt(p,target)
 cam.Focus=CFrame.new(target)
 task.wait(3)
 control:SetFrameLimit(128)
 control:EnableProfiler(true)
 control:EnableCapture(true)
 task.wait(3.4)
 local raw=control:CaptureToBufferSync()
 control:EnableProfiler(false)
 local session=assert(MP.Session.OpenFromBuffer(raw))
 local global=session:FetchGlobalDesc()
 local low,high=session:GetFrameIdMin(),session:GetFrameIdMax()
 local samples={}
 for i=low+2,high-1 do
  local f=session:GetFrameDesc(i)
  local ms=(f:TickEndCpu()-f:TickStartCpu())*global.TickToMsCpu
  if ms>0 and not f:IsIncomplete() then table.insert(samples,ms) end
 end
 table.sort(samples)
 local function pct(p) return math.round((samples[math.ceil(#samples*p)] or 0)*100)/100 end
 return {frames=#samples,medianMs=pct(.5),p95Ms=pct(.95),maxMs=pct(1),width=cam.ViewportSize.X,height=cam.ViewportSize.Y}
end
local ok,out=pcall(profile)
control:EnableProfiler(false)
player:RequestStreamAroundAsync(pos.Position,5)
c:PivotTo(pos)
root.AssemblyLinearVelocity=Vector3.zero
cam.CameraType,cam.CFrame,cam.Focus=mode,frame,focus
if not ok then return tostring(out) end
return out
