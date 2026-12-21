local stops=require(script.Parent:WaitForChild("Tour")).stops
return function(pos)
 for i=1,13 do
  local st=stops[i]
  if st.rings and math.abs(pos.X-st.target[1])<700 and math.abs(pos.Z-st.target[2])<700 then
   local inside=false
   for _,ring in st.rings do
    local a=ring[#ring]
    for _,b in ring do
     if (a[2]>pos.Z)~=(b[2]>pos.Z) and pos.X<a[1]+(b[1]-a[1])*(pos.Z-a[2])/(b[2]-a[2]) then
      inside=not inside
     end
     a=b
    end
   end
   if inside then return i end
  end
 end
end
