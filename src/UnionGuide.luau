-- Visitor-map districts in the same metre frame as union_space.py.
-- Show these cues only after the building polygon test has passed.
local ground=require(script.Parent:WaitForChild("Tour")).stops[9].ground
local origin=Vector3.new(-37.95803166,ground/3.57,10.83896315)
local axis=math.sqrt(.75)
local rooms={
 {"Sand Key · 220",.438,40.817,4.268,3.658},
 {"Garden Key · 221",12.597,40.817,7.62,3.658},
 {"Pensacola · 222",25.666,40.817,5.182,3.658},
 {"Cedar Key · 223",37.062,33.532,3.353,3.81},
 {"Egmont Key · 224",37.062,24.083,3.353,5.334},
 {"Siesta Key · 225",37.062,15.802,3.353,2.591},
 {"Sanibel · 219",-3.771,21.238,2.286,3.962},
}
local back="Return to the gallery above the seal. The main stairs and elevators lead to the first-floor exits."
local function north(x,y) return (x+12.65)*.94+(y-17.37)*.342, -(x+12.65)*.342+(y-17.37)*.94 end
return function(position)
 local v=position/3.57-origin
 local x,y=v.X*axis+v.Z*.5,v.X*.5-v.Z*axis
 local level=if v.Y>=8.48 then 3 elseif v.Y>=4.513 and not(x< -42 and y> -25) then 2 else 1
 local title="STUDENT UNION    /    FLOOR "..level
 local dx,dy=x+6.83,y+3.16
 local sx,sy=north(x,y)
 if level<3 and math.abs(sx)<1.47 and sy>-.4 and sy<10.76 then
  return title,"Food court stairs","These stairs connect the two dining floors. For floor 3, use the stairs or elevator beside the atrium."
 end
 if math.abs(x+21.77)<1.42 and math.abs(y+9.17)<3.593 then
  return title,"Elevators","Use the floor prompts to change levels. Floor 1 leads to the atrium and all outside doors."
 end
 if level==1 then
  if x< -57.394 and math.abs(y+1.4)<18.013 then
   return title,"Pegasus Ballroom · 140","Both open pairs of doors lead into Pegasus Hall. Follow the hall toward the atrium."
  elseif x>3.57 and y< -23.91 then
   return title,"South patio","Look for Smoothie King near the two patio doors. The atrium is beyond Local Bites."
  elseif x> -47.31 and x< -39.65 and y> -28.58 and y< -19.2 then
   return title,"Reflection Room","This quiet first-floor room is for reflection, prayer and meditation. Return through the double doors to Knights Mall."
  elseif y< -18.74 and x< -10.34 then
   return title,"Knights Mall","Find Launch Pad and Knightstop opposite Purple Ocean. The elevators are beside the curved stair near the seal."
  elseif x< -40 then
   return title,"Pegasus Hall","The ballroom has two entrances along this hall. Head toward the round skylight for the atrium."
  elseif x>4.75 and y< -9.08 then
   return title,"Local Bites","Follow the information desk back to the atrium. The glass doors lead out to the patio."
  elseif y>9.21 or (x< -13.71 and y>5.4) then
   return title,"Food court","Use the stairs by the windows for upstairs seating and coffee. Follow the open aisle to the atrium."
  elseif x>4.38 and math.abs(y+3.48)<5.74 then
   return title,"Information desk","The main entrance faces the library. Walk past the seal toward the curved stair for the elevators."
  end
  return title,"Atrium","Go around the seal to reach the food court. The elevators are beside the curved stair."
 elseif level==2 then
  for _,r in rooms do
   if math.abs(x-r[2])<r[4] and math.abs(y-r[3])<r[5] then return title,r[1],back end
  end
  if math.abs(x-15.51)<12.808 and math.abs(y-24.3)<8.85 then return title,"Key West Ballroom · 218",back end
  if y>11.56 and x> -6.68 then return title,"Meeting rooms · 218–225",back end
  if x< -23 and y>.7 and y<10.16 then return title,"Starbucks",back end
  if y>7.87 and x< -8.81 then return title,"Food court seating","Take the straight stair to the food court. The atrium stairs continue to floor 3." end
  if x< -30 and y< -25 then return title,"Ginsburg Lounge",back end
  if x>4.47 and y< -10.966 then return title,"Cultural Center · 214",back end
  if x>6.24 and y<.87 then return title,"Activity & Service Fee · 215",back end
  if x< -22 and y< -15.39 then return title,"Student Involvement · 208",back end
 else
  if math.abs(x-15.51)<12.24 and math.abs(y-24.3)<8.85 then return title,"Cape Florida Ballroom · 316",back end
  if (x+26.054)^2+(y-17.671)^2<87.3 then return title,"Charge On Chamber · 340",back end
  if x< -9.17 and y>12.39 then return title,"Student Government",back end
  if x>4.47 and y< -9.89 then return title,"Union Administration · 312",back end
  if y< -18.2 then
   return title,if x> -25.4 then "Esports Lab" else "Open study",back
  end
 end
 return title,if dx*dx+dy*dy<264 then "Atrium gallery" else "Public corridor",back
end
