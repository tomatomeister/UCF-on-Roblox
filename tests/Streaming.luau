-- Studio client only. Observe frame intervals during traversal, without changing the player's speed.
local p = game.Players.LocalPlayer
local state = Instance.new("StringValue")
state.Name = "FrameReport"
state.Parent = p
task.spawn(function()
 local steps = {}
 local start = time()
 repeat
  table.insert(steps,game:GetService("RunService").RenderStepped:Wait())
 until time()-start >= 30
 table.sort(steps)
 local function ms(q)
  return math.round(1000*steps[math.ceil(q*#steps)])
 end
 state.Value = game:GetService("HttpService"):JSONEncode({
  fps=math.round(#steps/(time()-start)),p50ms=ms(.5),p95ms=ms(.95),p99ms=ms(.99),
  streaming=workspace.StreamingEnabled,loadedDescendants=#workspace:GetDescendants()
 })
end)
return "sampling"
