-- The server repeats these checks with its own character and the directly
-- parented seat in the model selected from the player's current footprint.
local choice={radius=6.32}
local sites={[3]="a315876460",[9]="a308490528"}
function choice.hall(buildings,region)
 local name=sites[region]
 return name and buildings:FindFirstChild(name)
end
function choice.available(arena,chair)
 return arena~=nil and typeof(chair)=="Instance" and chair:IsA("Seat") and chair.Parent==arena
  and not chair.Disabled and not chair.CanTouch and not chair.Occupant and not chair:FindFirstChild("SeatWeld")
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
