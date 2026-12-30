-- The server repeats these checks with its own character and the directly
-- parented seat in the model selected from the player's current footprint.
local choice={radius=6.32}
local sites={[1]="a315870026",[3]="a315876460",[8]="a308490448",[9]="a308490528",[10]="a308490548"}
-- Washington Center is outside BuildingAt's thirteen tour footprints.
-- Bound the lookup to its occupied ground-floor dining and retail strip.
local washington=CFrame.new(-190.9270423*3.57,.245*3.57,139.931412*3.57)*CFrame.Angles(0,.452,0)
-- TowerCourt is a sibling of Buildings. Limit the extra lookup to
-- the two umbrella clusters and the shuttle stop on Mensa Lane.
local towerCourt=CFrame.new(351.3566835*3.57,0,-509.6536464*3.57)
 *CFrame.Angles(0,math.atan2(.861,.509),0)
function choice.hall(buildings,region,position)
 if position and (not region or region==1) then
  local court=towerCourt:PointToObjectSpace(position)/3.57
  local shuttle=court.X>-11 and court.X<0 and court.Z>68 and court.Z<75
  local patio=court.X>-27 and court.X<27 and court.Z>0 and court.Z<48
  if court.Y>0 and court.Y<2.6 and (patio or shuttle) then
   return buildings.Parent:FindFirstChild("TowerCourt")
  end
 end
 local name=sites[region]
 if not region and position then
  -- BHC's outdoor benches sit south of the Honors footprint.
  local east,north=position.X/3.57,-position.Z/3.57
  if east>=-208 and east<=-165 and north>=15 and north<=27.9 then
   return buildings:FindFirstChild(sites[8])
  end
  -- The boardwalk, north terrace and library walk share UnionGrounds.
  -- Limit this lookup to ground-level outdoor positions.
  if position.Y>0 and position.Y<10 then
   local terrace=east>=-86 and east<=-46 and north>=-56 and north<=-36
   local walk=east>=-66 and east<=-39 and north>=30 and north<=41
   local boardwalk=east>=-14 and east<=80 and north>=27 and north<=128
   if terrace or walk or boardwalk then
    return buildings.Parent:FindFirstChild("UnionGrounds")
   end
  end
  local p=washington:PointToObjectSpace(position)/3.57
  local arcade=p.X>=-3.8 and p.X<=96 and p.Z>=-46 and p.Z<=2
  local ledge=p.X>=93.5 and p.X<=101.5 and p.Z>=.1 and p.Z<=4.2
  if (arcade or ledge) and p.Y>=0 and p.Y<4.2 then
   name="a308490434"
  end
 end
 return name and buildings:FindFirstChild(name)
end
function choice.available(arena,chair)
 return arena~=nil and typeof(chair)=="Instance" and chair:IsA("Seat") and chair.Parent==arena
  and not chair.Disabled and (not chair.CanTouch or
   (arena.Name=="TowerCourt" and (chair.Name=="Garden seat" or chair.Name=="Shuttle seat")) or
   (arena.Name=="UnionGrounds" and (chair.Name=="Garden seat" or chair.Name=="Boardwalk bench" or chair.Name=="Terrace bench")))
  and not chair.Occupant and not chair:FindFirstChild("SeatWeld")
end
function choice.clear(character,origin,chair)
 local v=chair.Position-origin
 if v.Magnitude>choice.radius or v.Y< -4.62 or v.Y>1.22 then return false end
 -- Aim above the cushion to clear the tread below it. Test walls, screens,
 -- guardrails and risers so the prompt cannot pull a player through them.
 local ray=RaycastParams.new()
 ray.FilterType=Enum.RaycastFilterType.Exclude
 ray.FilterDescendantsInstances={character,chair}
 ray.RespectCanCollide=true
 return workspace:Raycast(origin,v+Vector3.yAxis*.47,ray)==nil
end
function choice.near(character,root,arena)
 local at=root.Position
 local options=OverlapParams.new()
 options.FilterType=Enum.RaycastFilterType.Include
 options.FilterDescendantsInstances={arena}
 local candidates={}
 for _,p in workspace:GetPartBoundsInRadius(at,choice.radius,options) do
  if choice.available(arena,p) then
   local v=p.Position-at
   -- Prefer the closest chair at this tread, with a small penalty for
   -- reaching backwards. Keep the result independent of the camera mode.
   local score=v.Magnitude+.39*math.abs(v.Y+1.97)-.21*root.CFrame.LookVector:Dot(v)
   table.insert(candidates,{part=p,score=score})
  end
 end
 table.sort(candidates,function(a,b) return a.score<b.score end)
 for _,candidate in candidates do
  if choice.clear(character,at,candidate.part) then return candidate.part end
 end
 return nil
end
return choice
