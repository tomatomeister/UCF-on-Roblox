-- Play client. Sample eye-level views while streaming, then restore the character.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local root=char:WaitForChild('HumanoidRootPart')
local cam=workspace.CurrentCamera
local initial,mode,frame,focus=char:GetPivot(),cam.CameraType,cam.CFrame,cam.Focus
local info=game:GetService("SceneAnalysisService")
local samples={}
local function sample(name,x,y,h,a,b,c)
 local point=Vector3.new(x,h,-y)*3.57
 local target=Vector3.new(a,c,-b)*3.57
 player:RequestStreamAroundAsync(point,4)
 char:PivotTo(CFrame.new(point + Vector3.yAxis*2))
 root.AssemblyLinearVelocity=Vector3.zero
 cam.CameraType=Enum.CameraType.Scriptable
 cam.CFrame=CFrame.lookAt(point,target)
 cam.Focus=CFrame.new(target)
 task.wait(1.15)
 local data=info:GetTriangleCompositionAsync()
 local tris,draws=0,0
 for _,pass in data.Children do
  if pass.Name~="Shadows" and pass.Name~="Terrain" and pass.Name~="Grass" then
   tris+=pass.Sizes.Triangles
   draws+=pass.Sizes.Drawcalls
  end
 end
 samples[name]={tris,draws}
end
local ok,err=pcall(function()
 sample('Fountain',-178.5146,-242.8119,1.8950,-207.8879,-294.6714,4.6950)
 sample('Millican',-219.0656,-261.8072,2.0150,-209.8709,-298.1453,6.3450)
 sample('Hitt',-194.6220,-281.5179,1.9150,-169.2225,-218.8691,6.5650)
 sample('Axis',53.0000,175.0000,1.9500,188.0000,448.0000,4.7500)
 sample('Green',133.9600,274.1000,2.1200,211.5000,447.0000,5.0000)
 sample('UnionHall',-31.5500,-7.7000,1.9800,-43.0000,-13.0000,4.9000)
 sample('Forecourt',215.6500,509.5000,1.7200,223.5000,545.0000,5.9000)
end)
player:RequestStreamAroundAsync(initial.Position,4)
char:PivotTo(initial)
root.AssemblyLinearVelocity=Vector3.zero
cam.CameraType,cam.CFrame,cam.Focus=mode,frame,focus
if not ok then return tostring(err) end
return samples
