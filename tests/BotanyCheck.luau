-- Studio Play client. A low-memory device can retain regular part-based trees.
local campus=workspace:WaitForChild("Campus")
local counts={detailed=0,background=0,ordinary=0,errors=0,textured=0}
for _,which in {"Botanical","Promenade","Landscape"} do
 for _,a in campus[which]:GetChildren() do
  local p=a:FindFirstChild("Foliage detail")
  if p then
   if which=="Botanical" then counts.detailed+=1 else counts.background+=1 end
   if not p.Anchored or p.CanCollide or p.Transparency>=1 or p.LocalTransparencyModifier>=1 then counts.errors+=1 end
   if p:FindFirstChildOfClass("SurfaceAppearance") then counts.textured+=1 end
   if which=="Botanical" then
    for _,v in a:GetChildren() do
     if v~=p and v:IsA("BasePart") and v.LocalTransparencyModifier~=1 then counts.errors+=1 end
    end
   elseif a.LocalTransparencyModifier~=1 then counts.errors+=1 end
  elseif a.Name:match("^Crown ") then counts.ordinary+=1 end
 end
end
return counts
