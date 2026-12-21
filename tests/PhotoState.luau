-- Client readback for the P/P, P/M, P/F and V key sequences in desktop Play.
local p=game.Players.LocalPlayer
local guide=p.PlayerGui:WaitForChild("Explorer",8)
local map=guide:WaitForChild("CampusMap",4)
local trail=workspace:FindFirstChild("Walking route")
return game.HttpService:JSONEncode({
 guide=guide.Enabled,
 map=map.Visible,
 prompts=game:GetService("ProximityPromptService").Enabled,
 route=trail~=nil,
 marks=if trail then #trail:GetChildren() else -1,
 first=p.CameraMode==Enum.CameraMode.LockFirstPerson,
})
