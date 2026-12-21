-- Navigation for the basketball model only. Axes match arena_bowl.site.
local u, v = .8889934633091565, -.45791988621765645
local center = Vector3.new(270.1826715884, 0, -610.0072743217)
local hall = "ARENA    /    LOBBY LEVEL"
local gallery = "ARENA    /    CONCOURSE"
local bowl = "ARENA    /    BASKETBALL"
return function(position)
 local point = position / 3.57 - center
 local x, y, z = point.X*u - point.Z*v, -point.X*v - point.Z*u, point.Y
 if y < -73.15 or (y < -58.32 and z < 2.01) then
  return hall, "Knights Plaza lobby", "Go between the two elevators for the court. Take either staircase or elevator up to seating."
 end
 if y < -58.32 and z < 7.16 then
  return hall, "Main stairs", "Go up to concessions and seating. The glass doors to Knights Plaza are at the foot of the stairs."
 end
 if z > 7.15 and (y < -38.835 or x < -32.96 or x > 34.07) then
  if x < -32.96 and y > -31 and z < 9.31 then
   return gallery, "West concourse", "Use either tunnel for seating. Follow signs south to the lobby stairs and elevators."
  end
  if x > 34.07 then
   return gallery, "East concourse", "Follow the counters south and turn toward the main lobby to reach the elevators."
  end
  if z < 9.52 then
   return gallery, "South concourse", "Use the two openings beside the food counter for seats. Go down one level to reach Knights Plaza."
  end
 end
 if x > 32.98 and y > -22.65 and y < -17.43 and z < 5.05 then
  return hall, "East Plaza entrance", "Follow the signed hallway toward the court or leave through the glass doors to East Plaza Drive."
 end
 if z < 3.2 and (y < -29.02 or x > 24.9 or x < -25.65 or y > 30.45) then
  if x > 24.9 and y > -36.7 then
   return hall, "East passage", "The east exit is in the side hall. Follow the court signs around the corner for the main lobby."
  end
  return hall, "Courtside passage", "Follow the court signs to the corner opening. For Knights Plaza, use the main lobby."
 end
 if z < 2.83 and math.abs(x) < 13.04 and math.abs(y) < 19.13 then
  return bowl, "Arena floor", "Look for EXIT in the corners. The two openings by the courtside tables lead toward the lobby."
 end
 if z < 2.84 and math.abs(x) < 12.48 and y < -19 then
  return bowl, "Courtside club", "Walk past the tables toward a corner opening for the passage to the lobby."
 end
 return bowl, "Arena seating", "Stop beside a chair and use Sit. Jump to stand. The south and west tunnels lead out."
end
