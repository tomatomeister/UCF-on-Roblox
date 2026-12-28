-- Studio Play client. One starting pivot, then continuous walking through BHC.
local player=game.Players.LocalPlayer
local char=player.Character or player.CharacterAdded:Wait()
local root=char:WaitForChild("HumanoidRootPart")
local human=char:WaitForChild("Humanoid")
local saved=human.WalkSpeed
local status=player:FindFirstChild('BHCWalk') or Instance.new('StringValue')
status.Name='BHCWalk'
status.Parent=player
local height=require(game.ReplicatedStorage.Tour).stops[8].ground+4
local function point(x,y) return Vector3.new(x*3.57,height,-y*3.57) end
local n=0
local function go(x,y)
 local p=point(x,y)
 local t=time()
 human:MoveTo(p)
 repeat task.wait(.045) until ((root.Position-p)*Vector3.new(1,0,1)).Magnitude<1.06 or time()-t>5
 assert(time()-t<5,("blocked at %.2f %.2f near %s"):format(x,y,tostring(root.Position)))
 assert(math.abs(root.Position.Y-height)<2.34,"height")
 n+=1
 status.Value=("%d   %.2f %.2f"):format(n,x,y)
end
local function walk()
 local p=point(-227.2,31.3)
 player:RequestStreamAroundAsync(p,6)
 char:PivotTo(CFrame.new(p))
 root.AssemblyLinearVelocity=Vector3.zero
 task.wait(1)
 human.WalkSpeed=16
 go(-225.2,31.27)
 go(-225.2,36.1)
 go(-228.3,36.1)
 go(-231.42,36.1)
 go(-228.3,36.1)
 go(-225.2,36.1)
 go(-225.2,41.77)
 go(-225.2,45.78)
 go(-225.2,37)
 go(-225.2,29)
 go(-225.2,19.7)
 go(-225.2,12.7)
 go(-225.2,9.49)
 go(-225.2,17.51)
 go(-225.2,24.95)
 go(-225.2,30.63)
 go(-216,30.63)
 for i=0,2 do
  local x=-214.22+(i*2+1)*7.765
  go(x,30.63)
  go(x,32.78)
  for _,sign in {-1,1} do
   go(x+sign*3.88,32.78)
   go(x+sign*3.88,33.92)
   go(x+sign*3.88,32.78)
   go(x,32.78)
  end
  go(x,30.63)
 end
 go(-166.63,30.63)
end
task.spawn(function()
 local ok,err=pcall(walk)
 human.WalkSpeed=saved
 status.Value=tostring(n)..(ok and ' Completed' or ' '..tostring(err))
end)
return 'started'
