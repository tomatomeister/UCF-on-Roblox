local b=workspace.Campus.Buildings
local function verify(model,targets)
 local roses,tiles={},{}
 for _,p in model:GetChildren() do
  if targets[p.Name] then
   assert(p.Anchored)
   targets[p.Name]-=1
   if p.Name=="Bath tub" or p.Name=="Chrome rail" then assert(math.abs(p.Size.Z/3.57/.0254-59)<.01) end
   if p.Name=="Shower rose" then table.insert(roses,p) end
   if p.Name=="Tile" then table.insert(tiles,p) end
  end
 end
 for name,n in pairs(targets) do assert(n==0,name.." difference "..n) end
 for _,rose in roses do
  local found=false
  for _,tile in tiles do
   local q=tile.CFrame:PointToObjectSpace(rose.Position)
   if math.abs(q.X)<tile.Size.X/2 and math.abs(q.Z)<tile.Size.Z/2 and math.abs((q.Y+(rose.Size.Y-tile.Size.Y)/2)/3.57/.0254-77)<.01 then found=true break end
  end
  assert(found,"shower height")
 end
end
verify(b.a315870026,{["Sham liner"]=24,["Bath tub"]=24,["Chrome rail"]=24,["Shower rose"]=24,Tile=24,["Curtain fold"]=216,["Quartz upstand"]=24})
verify(b.a788508744,{["SPRK light"]=126,["Terrace cafe table"]=6})
verify(b.a309479732,{["Vestibule door"]=2,["Vestibule paving"]=1})
verify(b.a309480216,{["Tank pier"]=19})
return "24 showers, 12 bedroom sets and three exterior studies passed"
