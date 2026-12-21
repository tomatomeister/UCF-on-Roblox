-- Visible buttons must fit the safe area, excluding clipped scrolling content.
local gui=game.Players.LocalPlayer.PlayerGui.Explorer
local bounds=gui.AbsoluteSize
local shown,issues={},{}
for _,b in gui:GetDescendants() do
 if not b:IsA("TextButton") then continue end
 local p=b
 local visible=true
 while p~=gui do
  if p:IsA("GuiObject") and (not p.Visible or p:IsA("ScrollingFrame")) then visible=false break end
  p=p.Parent
 end
 if visible then
  local a=b.AbsolutePosition-gui.AbsolutePosition
  local z=a+b.AbsoluteSize
  if a.X< -1 or a.Y< -1 or z.X>bounds.X+1 or z.Y>bounds.Y+1 or not b.TextFits then table.insert(issues,b.Text) end
  shown[b.Text]=tostring(b.AbsolutePosition+b.AbsoluteSize*.5)
 end
end
return {shown=shown,issues=issues,bounds=tostring(bounds)}
