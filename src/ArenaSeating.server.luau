local storage=game:GetService("ReplicatedStorage")
local seats=require(storage:WaitForChild("SeatChoice"))
local buildings=workspace:WaitForChild("Campus"):WaitForChild("Buildings")
local inside=require(storage:WaitForChild("BuildingAt"))
local last={}
game:GetService("Players").PlayerRemoving:Connect(function(player) last[player]=nil end)
storage:WaitForChild("TakeSeat").OnServerEvent:Connect(function(player,chair)
 local now=os.clock()
 if now-(last[player] or -10)<.45 then return end
 last[player]=now
 local character=player.Character
 local human=character and character:FindFirstChildOfClass("Humanoid")
 local root=human and human.RootPart
 if not root or root.Anchored or human.Health<=0 or human.Sit or human.SeatPart then return end
 local hall=seats.hall(buildings,inside(root.Position),root.Position)
 if not seats.available(hall,chair) then return end
 if not seats.clear(character,root.Position,chair) then return end
 chair:Sit(human)
end)
