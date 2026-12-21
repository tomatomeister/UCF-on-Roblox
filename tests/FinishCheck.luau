local count,bad=0,0
for _,v in workspace.Campus.Buildings.a308490548:GetChildren() do
 local p=v:FindFirstChild("Carpet finish")
 if p then
  count+=1
  if p.CanCollide or p.CanTouch or not p.Anchored or math.abs(p.Size.X-v.Size.X)>.01 then bad+=1 end
 end
end
return {visible=count,errors=bad}
