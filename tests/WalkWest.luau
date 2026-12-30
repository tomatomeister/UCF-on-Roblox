-- Play client. One stream and start per site, then ordinary MoveTo through
-- the full crossing and around the corner, and through the west landing.
local player = game.Players.LocalPlayer
local char = player.Character or player.CharacterAdded:Wait()
local root = char:WaitForChild("HumanoidRootPart")
local hum = char:WaitForChild("Humanoid")
local results = {}
local function walk(name, elevation, points)
 local function at(p)
  return Vector3.new(p[1], elevation + 1.2, -p[2]) * 3.57
 end
 local start = at(points[1])
 player:RequestStreamAroundAsync(start, 8)
 char:PivotTo(CFrame.new(start))
 root.AssemblyLinearVelocity = Vector3.zero
 task.wait(1.3)
 local distance = 0
 for j = 2, #points do
  local goal = at(points[j])
  local d = (goal - at(points[j-1])).Magnitude
  local deadline = time() + d / hum.WalkSpeed + 3
  hum:MoveTo(goal)
  repeat
   task.wait(.05)
   assert(hum.Health > 0 and not hum.Sit and root.Position.Y > -1, name.." lost footing")
   assert(time() < deadline, name.." blocked at "..j.." near "..tostring(root.Position / 3.57))
  until ((goal - root.Position) * Vector3.new(1,0,1)).Magnitude < 1.05
  distance += d
 end
 results[name] = math.round(distance / 3.57 * 10) / 10
end
walk("Garage E", 0, {
 {429.3,465.85},{434.3,465.95},{440.33,467.66},{441.42,469.47},
 {451.6,469.54},{460.94,469.63},{471.82,469.74},{484.88,469.84},
 {490,469.56},{490.42,466.57},{503.05,466.59},{506.54,468.03},{508.62,469.47}
})
walk("Union", .245, {
 {-64.39,-48.4},{-74.71,-42.47},{-77.65,-40.83},{-87.15,-35.4},
 {-101.43,-27.57},{-102.42,-29.62},{-107.59,-27.23},{-105.98,-26.06},
 {-107.59,-27.23},{-109.12,-28.37},{-114.3,-32.25}
})
return results
