local p=game.Players.LocalPlayer
local report={}
for _,name in {'LibraryReport','HittReport'} do
 local v=p:FindFirstChild(name)
 if v then report[name]=v.Value end
end
return report
