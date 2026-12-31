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
  elseif x>19.11 and y>34.068 and y<43.08 then
   return label,"Conference room · 223","The west door leads back to the lifts."
  elseif x>13.4 and y>19.8 and y<26.1 then
   return label,"Games","The shelves face the café near rooms 224 and 227."
  elseif x>1 and x<15.31 and y>=20.319 and y<=37.7 then
   return label,x<2.568 and "Art Wall" or "Document Delivery and Resource Sharing","The lifts are just north of the office."
  elseif x< -4 and y>=21.35 and y<34.3 then
   return label,"Group study","The round tables are between technology lending and the west stairs."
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
  if x>4.87 and x<9.91 and y>7.3 and y<11.43 then
   title="375B · Study Commons approach"
  elseif x>4.87 and y>7.3 and y<36.62 then
   title="360 Study Commons"
   if x<9.91 and y>=11.43 and y<28.12 then
    title=y>=19.773 and "Conference room · 360F" or "Conference room · 360H"
   elseif x>=9.951 and x<27.991 and y<11.162 then
    title="Study room · 360"..string.char(74+math.floor((x-9.951)/3.608))
   elseif x>=9.951 and x<24.383 and y>=24.166 and y<28.018 then
    title="Study room · 360"..string.char(69-math.floor((x-9.951)/3.608))
   elseif x>=9.954 and x<14.118 and y>=28.086 and y<31.938 then
    title="Study room · 360A"
   end
  elseif x>=1.184 and x<=25.244 and y<4.273 then
   local bay=math.floor((x-4.23)/8.984+.5)
   if math.abs(x-4.23-8.984*bay)<3.046 then title="Study room · "..(371+bay) end
  elseif x< -23.9 and y>=1.406 and y<30.12 then
   local bay=math.floor((y-4.031)/7.817+.5)
   if math.abs(y-4.031-7.817*bay)<2.625 then title="Study room · "..(386+bay) end
  elseif x> -17.226 and x< -10.362 and y>3.676 and y<25.545 then
   local bay=math.floor((y-5.856)/4.377+.5)
   local depths={6.864,4.191,4.871,4.871,5.889}
   if x< -17.226+depths[bay+1] then title="Study room · "..(381-bay) end
  elseif x>=-8.261 and x<=-3.633 and y>=9.18 and y<=23.655 then
   title=y>16.417 and "Study room · 370A" or "Study room · 370B"
  elseif x< -2 and y>26 and y<39.5 then
   title="Group study · 302"
  elseif x>1 and y>=48 and y<54.5 then
   title="Ready Reference"
  elseif x>1 and y>=54.5 and y<73 then
   title="General Collection"
  elseif x< -6 and y>=48 and y<68.5 then
   title="Academic Engagement"
  elseif y>=73 then
   title="Collaborative study · 301"
  end
  return label,title,"Explore the study suites on the west or the Commons on the east. Both exits are on floor 2."
 elseif n==4 then
  if y>112 then return label,"Grant Reading Room · 405","Take the aisle beside the gallery to the north lifts. Both exits are on floor 2." end
  if x<9.26 and y>92.32 then return label,"Solarium · 402","Leave by the catering counter. Turn toward the study booths for the aisle to room 405." end
  if x>=9.27 and x<=12.94 and y>=92.295 and y<=108.724 then
   return label,"Gallery · 403","Leave through the side doorway. Turn left for the reading room or right for the study booths."
  end
  if x>=9.26 and y>=91 then
   return label,"Gallery study area","The aisle between the gallery and the blue chairs leads to the Grant Reading Room."
  end
  if x>=0 and x<24 and y>=84 and y<89 then
   return label,"Study booths","Follow the curve toward the Gallery sign for room 405. The north lifts are at the west end."
  end
  if x>3.22 and y>9.236 and y<36.63 then return label,"Silent study · 450","The northwest opening leads to the elevators. Use floor 2 to exit." end
  if x< -10.7 and y>44 and y<77.2 then
   local studio="Digital Exploration Center · 425"
   local along=(x+26.76+y-59.134)*.70710678
   local depth=(y-59.134-x-26.76)*.70710678
   if along>0 and along<13.912 and depth>0 and depth<5.529 then
    studio=along<4.219 and "Production Studio · 431" or along<9.697 and "Instruction Room · 429" or "Immersion Studio · 427"
   elseif x>=-19.819 and x<=-13.875 and y>=51.277 and y<=57.881 then
    studio=y<52.891 and "Hitt Maker Control Room" or "Hitt Maker Podcast Studio"
   elseif x> -22.392 and x< -20.07 and y>53.255 and y<58.385 then
    studio=y<55.82 and "Sound Booth 1" or "Sound Booth 2"
   end
   return label,studio,"Leave through the computer area to return to quiet study and the lifts."
  end
  local room
  if x< -24.29 then
   for i,center in {30.046,20.439,9.786} do
    if math.abs(y-center)<2.636 then room=499-i*6 end
   end
  elseif x>=-22.792 and x< -19.14 and y>=29.627 and y<33.443 then
   room=496
  elseif x>=-21.344 and x< -14.66 and y>=2.922 and y<33.443 then
   local index=math.floor((33.4425-y)/3.815)
   if x>=-19.14 or index>=6 then room=457+2*index end
  elseif x>=-9.683 and x< -5.17 and y>=6.702 and y<25.777 then
   room=460+2*math.floor((25.7775-y)/3.815)
  end
  if room then return label,"Study room · "..room,"The west aisle leads to the south lifts. Use floor 2 for the exits." end
  if x>0 and y<9.2 then return label,"Quiet study · 470","The silent study area is behind the booths. The south lifts serve all five floors." end
  return label,"Quiet study","Find room 405 beyond the gallery or room 450 toward the pond."
 end
 local title="Quiet study · 520"
 if x>=-10.75 and x<4 and y>16.94 and y<37.39 then title="Special Collections · 501"
 elseif x>=2.35 and x<9.1 and y>=14 and y<16.93 then title="Quiet booths · 520"
 elseif x>5.68 and y<10.99 then title="Administration · 510"
 elseif x>=-2.52 and x<5.68 and y<10.99 then title="Conference room · 511"
 elseif x>-10.75 and y>37.39 then title="South lifts" end
 return label,title,"Quiet study overlooks the pond. Use the south lift to reach the entrances on floor 2."
end
