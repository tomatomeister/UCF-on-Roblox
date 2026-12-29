-- One nearby Sit prompt serves campus public and residential seating. Never auto-sit
-- a passing player. Re-evaluate after streaming, respawn or leaving a chair.
local storage=game:GetService("ReplicatedStorage")
local player=game:GetService("Players").LocalPlayer
local request=storage:WaitForChild("TakeSeat")
local seats=require(storage:WaitForChild("SeatChoice"))
local buildings=workspace:WaitForChild("Campus"):WaitForChild("Buildings")
local inside=require(storage:WaitForChild("BuildingAt"))
local shown,prompt
local lastRelease=-10
local function hide()
 if prompt then prompt:Destroy() end
 shown,prompt=nil,nil
end
local function offer(chair)
 if chair==shown and prompt and prompt.Parent==chair then return end
 hide()
 if not chair then return end
 local p=Instance.new("ProximityPrompt")
 p.Name="ChooseSeat"
 p.ActionText="Sit"
 p.ObjectText=chair.Name
 p.KeyboardKeyCode=Enum.KeyCode.E
 p.MaxActivationDistance=seats.radius+.18
 p.RequiresLineOfSight=false
 p.HoldDuration=.15
 p.Triggered:Connect(function()
  if p==prompt and chair==shown and chair.Parent then
   request:FireServer(chair)
   lastRelease=os.clock()
   hide()
  end
 end)
 shown,prompt=chair,p
 p.Parent=chair
end
while task.wait(.176) do
 local char=player.Character
 local human=char and char:FindFirstChildOfClass("Humanoid")
 local root=human and human.RootPart
 if not root or human.Health<=0 or human.Sit or human.SeatPart then
  if human and human.Sit then lastRelease=os.clock() end
  hide()
  continue
 end
 if os.clock()-lastRelease<.923 or root.AssemblyLinearVelocity.Magnitude>3.72
  or human.FloorMaterial==Enum.Material.Air then
  hide()
  continue
 end
 local hall=seats.hall(buildings,inside(root.Position),root.Position)
 offer(hall and seats.near(char,root,hall))
end
