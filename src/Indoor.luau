-- Local coordinates in metres. Model labels refer to the housing diagram only.
local origin=CFrame.new(1254.34336,0,-1819.4635,.5089,0,.8608,0,1,0,-.8608,0,.5089)
return function(position)
 local pt=origin:PointToObjectSpace(position)/3.57
 local x,y,z=pt.X,-pt.Z,pt.Y
 if z>=0 and z<3.7 then
  if x< -14 and x> -53.4 and y>30.7 and y<46.3 then
   return "EAST PLAZA    /    BOOKSTORE","Campus bookstore","Return through the glass doors for the plaza. Follow the building toward the central passage for Tower III."
  elseif x>33.6 and x<41.8 and y>34.9 and y<46.2 then
   return "EAST PLAZA    /    DINING","Burger U","Exit to the plaza through the glass doors. The residence has a separate entrance."
  end
  local side=math.abs(x)
  if (side>26 and side<36.4 and y>11.5 and y<15.1) or (side>33 and side<36.5 and y> -27 and y<=11.5) or (side>=36.5 and side<41.6 and math.abs(y+(x>0 and 26.36 or 24.38))<1.5) then
   return "TOWER III    /    FLOOR 1","Side entrance","Follow the Lobby signs around the corner to the central hall. The elevator is opposite the courtyard."
  end
  if (y>15.5 and y<20 and x> -6.4 and x< -2.8) or (y>17 and y<25.6 and math.abs(x)<3) then
   return "TOWER III    /    FLOOR 1","East Plaza entrance","Exit here for Knights Plaza or follow Lobby around the elevator for Mensa Lane."
  end
 end
 if math.abs(x)>27.1 or y>22 or y<.25 or (y<4.96 and math.abs(x)>5.1) or z>25.9 then return end
 local floor=math.clamp(math.floor(z/3.7)+1,1,7)
 local tag="TOWER III    /    FLOOR "..floor
 if y>15.58 and math.abs(x+(if floor==1 then 20.75 else 22))<4 then
  return tag,"Laundry","Each floor has laundry. Return through the door marked Hall and turn toward the elevators."
 end
 if floor==1 then
  return "TOWER III    /    LOBBY","Model apartment tour","Select 2 on the panel left of the elevator or hold the Floor 2 prompt. Try 1st view in the apartment."
 end
 if y>15.5 and math.abs(x-12)<4 and floor<=6 then
  if floor==2 then return tag,"Honors Lab 233","Computers, printing and scanning are modeled here. The apartment is across the hall." end
  return tag,"Study room","Find study rooms on floors 3–6. The model apartment is across the hall."
 end
 if y>15.3 and x>23 then return tag,"Stairs","Floor 1 leads to the courtyard. Follow the hall past the study area to reach the elevator." end
 local north=x>0
 local dx=x-(north and 24.312 or -8.027)
 local dy=y-(north and 10.986 or 10.532)
 local angle=north and .02457 or .00652
 local a,b=-dx*math.cos(angle)-dy*math.sin(angle),dx*math.sin(angle)-dy*math.cos(angle)
 if a>0 and a<16 and b>.06 and b<5.91 then
  if b>2 and (a<6.1 or a>9.9) then
   local id=if a<3.05 then "A" elseif a<6.1 then "B" elseif a<12.95 then "C" else "D"
   return tag,"Model bedroom "..id,"Full bed, desk, dresser and closet. Return toward the kitchen for the apartment exit."
  end
  if b<2 and (a<4 or a>12) then return tag,"Shared bath","Two bedrooms share this bath. The double vanity sits outside the tub and toilet area." end
  if b<2 and a<8.4 then return tag,"Kitchen","The kitchen faces the living room. Look beside the refrigerator for the way back to the hall." end
  return tag,"4 bed • 2 bath model","The living room faces the courtyard. Explore the bedrooms and shared baths on both sides."
 end
 return tag,"Residential hall",floor==7 and "Look for the 4 / 2 doors. Laundry is at the south end." or "Look for the 4 / 2 doors. Laundry is at the south end. Floor 1 leads outside."
end
