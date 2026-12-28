-- The public maps number both entrances as level 2 and the lower level as 1.
-- Descriptions reflect the modeled rooms, not live directions or room availability.
local origin=CFrame.new(-571.2,1.40658,746.13,.8660254,0,-.5,0,1,0,.5,0,.8660254)
return function(position)
 local v=origin:PointToObjectSpace(position)/3.57
 local n=math.clamp(math.floor((v.Y+.11)/3.7)+2,1,5)
 local x,y=v.X,-v.Z
 local label="HITT LIBRARY    /    FLOOR "..n
 if n==1 then
  local title=y>85 and "Group study" or "General collection"
  if x>-.81 and x<10.22 and y>84.97 and y<94.56 then title="Instruction · 170" end
  if x>13.26 and x<22.98 and y>91.59 and y<101.68 then title="Computer instruction · 175" end
  return label,title,"The classrooms share an aisle. Use a lift or stairs to reach both exits on floor 2."
 elseif n==2 then
  if y>89 then
   return label,"Circulation","The north exit faces the Student Union. Follow the center aisle south to the pond."
  elseif y<22 then
   return label,x< -10 and "Technology lending" or x>5 and "Barnie’s" or "Pond entrance","Exit toward the fountain or follow the center aisle north for circulation."
  end
  if x< -3.5 and y>=55 and y<79 then
   return label,"Curriculum Materials Collection","The diagonal stacks are between the Print Zone and the north stairs."
  end
  if x>12 and y>79 then
   return label,"Graphic novels and new books","Follow the study tables north to the circulation desk."
  end
  return label,y<55 and "Print Zone and lifts" or "Knowledge Commons","The south lifts serve all five floors. Take the north lifts for reading room 405."
 elseif n==3 then
  local title=y<35 and "Study suites" or "Collaborative study"
  if x>4.87 and y>7.3 and y<36.62 then
   title="360 Study Commons"
   if y<13.3 and x<24.9 then title=x<15 and "Conference room · 360F" or "Conference room · 360H" end
  end
  return label,title,"Explore the study suites on the west or the Commons on the east. Both exits are on floor 2."
 elseif n==4 then
  if y>112 then return label,"Reading room · 405","Return through the gallery to the north lift. Both exits are on floor 2." end
  if x<9.26 and y>92.32 then return label,"Solarium · 402","Leave through the opening by the catering counter. The gallery leads to room 405." end
  if x>3.22 and y>9.236 and y<36.63 then return label,"Silent study · 450","The northwest opening leads to the elevators. Use floor 2 to exit." end
  return label,y>91 and "Gallery · 403" or "Quiet study","Find room 405 beyond the gallery or room 450 toward the pond."
 end
 local title="Quiet study · 520"
 if x>=-10.75 and x<4 and y>16.94 and y<37.39 then title="Special Collections · 501"
 elseif x>5.68 and y<10.99 then title="Administration · 510"
 elseif x>=-2.52 and x<5.68 and y<10.99 then title="Conference room · 511"
 elseif x>-10.75 then title="South lifts" end
 return label,title,"Quiet study overlooks the pond. Use the south lift to reach the entrances on floor 2."
end
