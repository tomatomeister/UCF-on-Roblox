local prompts = game:GetService("ProximityPromptService")
local tween = game:GetService("TweenService")
local players = game:GetService("Players")
local buildings = workspace.Campus.Buildings
local busy = {}

local function occupied(cf, width)
 for _, other in players:GetPlayers() do
  local root = other.Character and other.Character:FindFirstChild("HumanoidRootPart")
  if root then
   local q = cf:PointToObjectSpace(root.Position)
   if math.abs(q.X)<width*.5+1.4 and math.abs(q.Y)<5.5 and math.abs(q.Z)<2.6 then
    return true
   end
  end
 end
 return false
end

local function slide(door, target)
 local timing=TweenInfo.new(.42)
 for _,fitting in door:GetChildren() do
  if fitting:IsA("BasePart") then
   local offset=door.CFrame:ToObjectSpace(fitting.CFrame)
   tween:Create(fitting,timing,{CFrame=target*offset}):Play()
  end
 end
 local animation=tween:Create(door,timing,{CFrame=target})
 animation:Play()
 animation.Completed:Wait()
end

local function operate(door,prompt)
 local atRest=door.CFrame
 local open=atRest*CFrame.new(door.Size.X,0,0)
 prompt.Enabled=false
 door.CanCollide=false
 repeat
  slide(door,open)
  task.wait(3)
  while occupied(atRest,door.Size.X) do task.wait(.18) end
  slide(door,atRest)
 until not occupied(atRest,door.Size.X)
 door.CanCollide=true
 prompt.Enabled=true
 busy[door]=nil
end

prompts.PromptTriggered:Connect(function(prompt,player)
 local part=prompt.Parent
 local char=player.Character
 if not char or not part or not part:IsA("BasePart") or not part:IsDescendantOf(buildings) then return end
 if (char:GetPivot().Position-part.Position).Magnitude>prompt.MaxActivationDistance+1 then return end
 if prompt.Name=="Lift" then
  local step=tonumber(part.Name:sub(5))
  if not step or math.abs(step)~=1 or busy[player] then return end
  busy[player]=true
  -- An arena concourse is taller than one residential floor. Read the rise
  -- from the generated server button and never from the player's input.
  local level=part:FindFirstChild("RiseMetres")
  local rise=if level and level:IsA("NumberValue") then level.Value else 3.7
  local cf=part.CFrame*CFrame.new(-step*1.27*3.57,step*rise*3.57,1.45*3.57)
  char:PivotTo(cf*CFrame.Angles(0,math.pi,0))
  local root=char:FindFirstChild("HumanoidRootPart")
  if root then root.AssemblyLinearVelocity=Vector3.zero end
  task.delay(.65,function() busy[player]=nil end)
 elseif prompt.Name=="Open" and prompt.Enabled and not busy[part] then
  busy[part]=true
  operate(part,prompt)
 end
end)

-- Tower III. Only use destinations bound to generated buttons on the server.
local tower=buildings:WaitForChild('a315870026')
local landings={}
for _,v in tower:GetChildren() do
 if v.Name=='Lift surround' then table.insert(landings,v) end
end
table.sort(landings,function(a,b) return a.Position.Y<b.Position.Y end)
if #landings==7 then
 for _,button in tower:GetChildren() do
  local index=tonumber(button.Name:match('^Select floor (%d)$'))
  local detector=button:FindFirstChild('Destination')
  local target=index and landings[index]
  if target and detector and detector:IsA('ClickDetector') then
   detector.MouseClick:Connect(function(player)
    local char=player.Character
    local root=char and char:FindFirstChild('HumanoidRootPart')
    local hum=char and char:FindFirstChildOfClass('Humanoid')
    if not root or not hum or hum.Health<=0 or busy[player] then return end
    local delta=button.CFrame:PointToObjectSpace(root.Position)
    if delta.Magnitude>detector.MaxActivationDistance+1 or delta.Z<0 or math.abs(delta.Y)>5 then return end
    busy[player]=true
    local destination=target.CFrame*CFrame.new(0,-.255*3.57,1.87*3.57)
    char:PivotTo(destination*CFrame.Angles(0,math.pi,0))
    root.AssemblyLinearVelocity=Vector3.zero
    task.delay(.65,function() busy[player]=nil end)
   end)
  end
 end
end
