local t=workspace.Campus.Buildings.a315870026
local carpets,desks={},{}
for _,v in t:GetChildren() do
 if v.Name=='Carpet' and math.abs(v.Size.X-16*3.57)<.01 then table.insert(carpets,v) end
 if v.Name=='Desk' then table.insert(desks,v) end
end
assert(#carpets==12,#carpets)
local n=0
for _,c in carpets do
 for _,xy in {{2.29,5.42},{5.04,5.42},{10.82,2.48},{13.41,5.09}} do
  local target=c.CFrame:PointToWorldSpace(Vector3.new(xy[1]-8,.757,2.94-xy[2])*3.57)
  local matches=0
  for _,d in desks do
   if (d.Position-target).Magnitude<.01 then matches+=1 end
  end
  assert(matches==1,'Desk position '..xy[1]..' '..matches)
  n+=1
 end
end
return n
