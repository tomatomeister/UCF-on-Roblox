local rs=game:GetService("ReplicatedStorage")
local player=game.Players.LocalPlayer
local gui=Instance.new("ScreenGui")
gui.Name="Explorer"
gui.ResetOnSpawn=false
gui.DisplayOrder=4
gui.Parent=player:WaitForChild("PlayerGui")
local tour=require(rs:WaitForChild("Tour"))
local route=require(rs:WaitForChild("Route"))
local stops=tour.stops
local indoor=require(rs:WaitForChild("Indoor"))
local arenaGuide=require(rs:WaitForChild("ArenaGuide"))
local hittGuide=require(rs:WaitForChild("HittGuide"))
local unionGuide=require(rs:WaitForChild("UnionGuide"))
local notes={
 "Enter the lobby to visit a model apartment. V changes view. P hides the guide for photos.",
 "Explore the arcade. Search the map for East Plaza to visit the bookstore or Burger U.",
 "Enter through the glass doors. Explore the basketball layout, with estimated public corridors.",
 "Exterior stop at the west approach. Stadium gates are not verified.",
 "Follow the lawn south to the Veterans Commemorative Site and Student Union.",
 "Enter for a sample classroom. The exact floor plan is unverified.",
 "The four-story atrium connects the lab area with Engineering I.",
 "Follow the garden walk to the koi pond or enter through the garden doors. The west exit leads to the covered terrace.",
 "Find the food court and Pegasus Ballroom around the atrium. The lift serves three floors.",
 "Enter on floor 2. Find circulation by the north entrance or take a lift to reading room 405.",
 "Look south across the water toward Millican Hall.",
 "Visit the administration building beside the pond.",
 "Explore the sample gym. This is the last stop on the guided walk.",
 [132]="The flagpole marks the south end of Memory Mall. Follow the paths north to the arena."
}
local rgb=Color3.fromRGB
local ink=rgb(19,30,36)
local grey=rgb(42,56,62)
local gold=rgb(255,201,67)
local muted=rgb(189,205,204)
local paper=rgb(248,249,244)
local function new(kind,parent,props)
 local obj=Instance.new(kind)
 for k,v in props do obj[k]=v end
 obj.Parent=parent
 return obj
end
local function frame(parent,x,y,w,h,color,radius,kind)
 local obj=new(kind or "Frame",parent,{Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),BorderSizePixel=0,BackgroundColor3=color})
 if radius then new("UICorner",obj,{CornerRadius=UDim.new(0,radius)}) end
 return obj
end
local function text(parent,x,y,w,h,str,size,color,bold)
 local t=frame(parent,x,y,w,h,ink,nil,"TextLabel")
 t.Text=str t.TextColor3=color t.TextSize=size t.BackgroundTransparency=1
 t.Font=bold and Enum.Font.GothamBold or Enum.Font.Gotham
 t.TextXAlignment=Enum.TextXAlignment.Left t.TextWrapped=true
 return t
end
local function button(parent,x,y,w,h,label,color)
 local b=frame(parent,x,y,w,h,color,8,"TextButton")
 b.Text=label b.Font=Enum.Font.GothamBold b.TextSize=14 b.TextColor3=color==grey and paper or ink
 return b
end
local hud=frame(gui,14,10,334,154,ink,13)
hud.Name="Guide"
hud.AnchorPoint=Vector2.new(1,0)
hud.Position=UDim2.new(1,-12,0,10)
pcall(function() game.StarterGui:SetCore("ChatActive",false) end)
local scale=new("UIScale",hud,{})

local kicker=text(hud,15,8,232,19,"UCF   /   CAMPUS EXPLORER",12,gold,true)
local title=text(hud,15,29,264,26,"Welcome to Tower III",19,paper,true)
title.TextWrapped=false
title.TextTruncate=Enum.TextTruncate.AtEnd
local sub=text(hud,15,55,304,46,notes[1],13,muted,false)
local mini=button(hud,287,5,40,39,"–",grey)
mini.TextSize=18
local mapButton=button(hud,12,104,85,40,"Map",grey)
local nextButton=button(hud,104,104,127,40,"Start tour",gold)
local visit=button(hud,238,104,84,40,"Visit",paper)
local pace=button(hud,12,160,101,39,"Walk  •  1×",grey)
local cancel=button(hud,120,160,111,39,"End route",grey)
cancel.Visible=false
local speed=5
local view=button(hud,238,160,84,39,"1st view",grey)
view.TextSize=13
local function swapView()
 local enter=player.CameraMode~=Enum.CameraMode.LockFirstPerson
 player.CameraMode=enter and Enum.CameraMode.LockFirstPerson or Enum.CameraMode.Classic
 view.Text=enter and "3rd view" or "1st view"
 if not enter then
  local min=player.CameraMinZoomDistance
  player.CameraMinZoomDistance=8
  task.delay(.15,function() player.CameraMinZoomDistance=min end)
 end
end
view.Activated:Connect(swapView)
pace.Activated:Connect(function()
 speed=speed==5 and 14 or 5
 pace.Text=speed==5 and "Walk  •  1×" or "Run  •  2.8×"
 local char=player.Character
 if char then char:WaitForChild("Humanoid").WalkSpeed=speed end
end)
local map=frame(gui,0,0,750,510,ink,16)
map.Name="CampusMap"
map.AnchorPoint=Vector2.new(.5,.5)
map.Position=UDim2.fromScale(.5,.5)
map.Visible=false
map.Active=true
local zoom=new("UIScale",map,{})
local mapHeader=text(map,20,8,460,43,"Campus map",23,paper,true)
local close=button(map,671,13,63,30,"Close",grey)
close.Modal=true
local land=frame(map,15,56,402,410,rgb(189,205,179),9)
land.Name="Campus"
local artScale=new("UIScale",land,{})
land.ClipsDescendants=true
local function loc(x,z) return 164+x*.19,195+z*.19 end
local function line(parent,x,y,a,b,c,w)
 local obj=frame(parent,(x+a)/2,(y+b)/2,math.sqrt((a-x)^2+(b-y)^2)+1,w,c)
 obj.AnchorPoint=Vector2.new(.5,.5)
 obj.Rotation=math.deg(math.atan2(b-y,a-x))
 return obj
end
for _,t in tour.roads do
 local x,y=loc(t[1],t[2])
 local a,b=loc(t[3],t[4])
 line(land,x,y,a,b,rgb(237,234,215),2)
end
for _,t in tour.tiles do
 local x,z=loc(t[1],t[2])
 if x>0 and x<402 and z>0 and z<410 then
  local tile=frame(land,x,z,t[3]*.19,t[4]*.19,rgb(114,130,125))
  tile.AnchorPoint=Vector2.new(.5,.5) tile.Rotation=t[5]
 end
end
text(land,11,8,68,22,"N  ↑",16,ink,true)
local credit=text(map,16,470,400,30,"",12,muted,false)
local search=frame(map,432,56,301,39,grey,8,"TextBox")
search.Name="Search"
search.PlaceholderText="Search "..#stops.." places"
search.Text="" search.TextColor3=paper search.PlaceholderColor3=muted search.TextSize=15
search.ClearTextOnFocus=false search.Font=Enum.Font.Gotham
local list=frame(map,432,103,301,264,ink,nil,"ScrollingFrame")
list.Name="Destinations"
list.ScrollBarThickness=4 list.ScrollBarImageColor3=gold
list.ScrollingDirection=Enum.ScrollingDirection.Y
list.AutomaticCanvasSize=Enum.AutomaticSize.Y list.CanvasSize=UDim2.fromOffset(0,0)
new("UIListLayout",list,{Padding=UDim.new(0,4),SortOrder=Enum.SortOrder.LayoutOrder})
local selected=text(map,433,369,304,26,"",14,paper,true)
selected.Name="Selected"
selected.TextWrapped=false
selected.TextTruncate=Enum.TextTruncate.AtEnd
local metrics=text(map,433,394,304,20,"",12,gold,false)
local walk=button(map,432,420,149,43,"Walk here",gold)
local go=button(map,588,420,145,43,"Visit now",paper)
local disclaimer=text(map,433,471,294,27,"Unofficial   /   Approximate interiors",12,muted,false)
local noResults=text(map,432,103,300,44,"No places found. Try a shorter name.",14,muted,false)
noResults.Name="NoResults"
noResults.Visible=false
local rowStep=44
local choices,pins={},{}
local current,choice=1,1
local me=frame(land,0,0,11,11,rgb(34,104,236),7)
me.ZIndex=7
new("UIStroke",me,{Thickness=2,Color=paper})
local focus=frame(land,0,0,18,18,gold,10)
focus.ZIndex=4
local mapPath=new("Folder",land,{Name="Active path"})
local function drawMapPath(path)
 mapPath:ClearAllChildren()
 local first=path[#path]
 if first then
  for j=#path-1,1,-1 do
   local pt=path[j]
   if (pt-first).Magnitude>42 or j==1 then
    local x,y=loc(pt.X/3.57,pt.Z/3.57)
    local a,b=loc(first.X/3.57,first.Z/3.57)
    line(mapPath,x,y,a,b,gold,3).ZIndex=3
    first=pt
   end
  end
 end
end
local function choose(i)
 choices[choice].BackgroundColor3=grey
 choices[choice].TextColor3=paper
 choice=i
 local st=stops[i]
 selected.Text=st.name
 local char=player.Character
 if char then
  local path,length=route(char:GetPivot().Position,st.node,st.approaches)
  drawMapPath(path)
  local meters=math.round(length/3.57)
  metrics.Text=string.format("%d m   ·   %d min walk   ·   Elev. ~%d m",meters,math.ceil(meters/84),math.round(st.elevation))
 end
 choices[i].BackgroundColor3=gold choices[i].TextColor3=ink
 local x,y=loc(st.point[1]/3.57,st.point[2]/3.57)
 focus.Position=UDim2.fromOffset(x-9,y-9)
 focus.Visible=i>13
 for j,p in pins do p.BackgroundColor3=j==i and gold or paper end
end
local offsets={{8,13},{-8,9},{0,-13},{0,0},{0,0},{10,4},{9,-5},{-14,-11},{2,-5},{-6,2},{-11,0},{4,10},{0,0}}
for i,st in stops do
 local b=button(list,0,0,293,36,"   "..(i<=13 and string.format("%02d   ",i) or "")..st.name,grey)
 b.TextXAlignment=Enum.TextXAlignment.Left b.TextSize=13 b.TextTruncate=Enum.TextTruncate.AtEnd
 b.LayoutOrder=i choices[i]=b
 b.Activated:Connect(function() choose(i) end)
 if i<=13 then
  local x,y=loc(st.point[1]/3.57,st.point[2]/3.57)
  local pin=button(land,x-11+offsets[i][1],y-11+offsets[i][2],22,22,tostring(i),paper)
  pin.TextSize=12 pin.ZIndex=5 pins[i]=pin
  pin.Activated:Connect(function()
   search.Text="" choose(i)
   list.CanvasPosition=Vector2.new(0,math.max(0,(i-2)*rowStep))
  end)
 end
end
local aliases={[1]="tower 3 towers iii",[3]="addition arena",[4]="football stadium",
 [5]="memory mall",[6]="engineering 1",[7]="engineering 2",[8]="bhc honors garden",
 [9]="su food court pegasus ballroom",[10]="library hitt",[11]="reflection pond",
 [13]="rwc gym",[132]="memory mall veterans memorial flagpole"}
local function normalize(q)
 return string.lower(q):gsub("[%s%p]+"," "):match("^%s*(.-)%s*$")
end
local terms={}
for i,st in stops do terms[i]=normalize(st.name.." "..(aliases[i] or "")) end
search:GetPropertyChangedSignal("Text"):Connect(function()
 local query=normalize(search.Text)
 local first=nil
 for i,b in choices do
  b.Visible=terms[i]:find(query,1,true)~=nil
  if b.Visible and not first then first=i end
 end
 noResults.Visible=first==nil
 for _,obj in {walk,go,metrics,selected} do obj.Visible=first~=nil end
 if first and not choices[choice].Visible then choose(first) end
 list.CanvasPosition=Vector2.zero
end)
local trail=new("Folder",workspace,{Name="Walking route"})
local onTour=false
local walking=false
local lastPos=nil
local walkingArrival
local function position()
 return player.Character and player.Character:GetPivot().Position or Vector3.zero
end
local function mark(st,entry)
 local pt=entry and st.target or st.point
 local anchor=new("Part",trail,{Anchored=true,CanQuery=false,CanTouch=false,CanCollide=false,Transparency=1,Position=Vector3.new(pt[1],st.ground+(entry and 17 or 11),pt[2])})
 local sign=new("BillboardGui",anchor,{Size=UDim2.fromOffset(228,32),AlwaysOnTop=true,MaxDistance=800})
 if entry then
  game:GetService("Debris"):AddItem(anchor,25)
  sign.Size=UDim2.fromOffset(108,25)
  sign.MaxDistance=215
 end
 local tag=button(sign,0,0,entry and 108 or 228,entry and 25 or 32,entry and "Entrance  ↓" or st.name,gold)
 tag.TextSize=12 tag.TextTruncate=Enum.TextTruncate.AtEnd
end
local dir=text(hud,247,7,39,21,"",21,gold,true)
local towards
local buildingAt=require(rs:WaitForChild("BuildingAt"))
local function update()
 local st=stops[current]
 local pos=position()
 local arrival=walkingArrival or st
 local dest=Vector3.new(arrival.point[1],pos.Y,arrival.point[2])
 local inside=buildingAt(pos)
 if walking and inside then
  trail:ClearAllChildren()
  if not map.Visible then mapPath:ClearAllChildren() end
  lastPos=nil towards=nil dir.Text=""
  kicker.Text="INDOORS    /    ROUTE PAUSED"
  if inside==1 and (select(1,indoor(pos)) or ""):find("EAST PLAZA") then
   sub.Text="Leave through the glass shop doors to continue along East Plaza Drive."
  elseif inside==1 then
   if current==2 or current==3 or current==5 or current==8 or current==9 or current==10 or st.name=="John T. Washington Center" then
    sub.Text="On floor 1, follow East Plaza Exit around the elevator. The gold route resumes outside."
   else
    sub.Text="Exit Tower III on floor 1. The gold route resumes outside any lobby or side door."
   end
  elseif inside==3 then
   sub.Text="Leave through the main lobby to Knights Plaza or use the East Plaza exit on the lower level."
  elseif inside==8 then
   sub.Text="Use the main entrance or garden exit. The outdoor route resumes as you leave Honors."
  elseif inside==10 then
   sub.Text="Both library exits are on floor 2. Leave through the pond or Student Union entrance to resume."
  elseif inside==9 then
   sub.Text="Use the atrium stairs or elevator to floor 1. The gold route resumes outside any exit."
  else
   sub.Text="Return through an exit to resume the outdoor route. Visit jumps to your destination."
  end
  return
 end
 local reached=(dest-pos).Magnitude<25
 if reached then
  trail:ClearAllChildren()
  if not map.Visible or choice==current then mapPath:ClearAllChildren() end
  if arrival.entry then mark(arrival,true) end
  cancel.Visible=onTour and title.Visible
  walking=false towards=nil dir.Text=""
  sub.Text=st.retail and "Use the glass doors under the shop sign. The Tower III lobby has a separate entrance." or notes[current] or "You’re near the building. Exterior model only."
  if walkingArrival then
   sub.Text=walkingArrival.name.." · Follow the entrance marker to "..st.name.."."
  end
  kicker.Text=onTour and string.format("TOUR   /   %02d OF 13     •     ARRIVED",current) or "UCF   /   ARRIVED"
  if onTour and current==13 then nextButton.Text="Finish tour" end
  return
 end
 if not walking or (lastPos and (lastPos-pos).Magnitude<12) then return end
 lastPos=pos
 local path,length,option=route(pos,st.node,st.approaches)
 walkingArrival=option
 arrival=option or st
 dest=Vector3.new(arrival.point[1],pos.Y,arrival.point[2])
 trail:ClearAllChildren()
 mark(arrival)
 if map.Visible and choice==current then drawMapPath(path) end
 towards=dest
 for j=#path,1,-1 do
  if (pos-path[j]).Magnitude>16 then towards=path[j] break end
 end
 local distance=math.round(length/3.57)
 local minutes=math.max(1,math.ceil(distance/84))
 kicker.Text=string.format("%d M    /    %d MIN WALK",distance,minutes)
 sub.Text=option and ("Follow the gold line to the "..option.name..".") or "Follow the gold line to the outdoor stop."
 if #path>0 and (pos-path[#path]).Magnitude>40 then sub.Text="Return to the nearest outdoor path to join the route." end
 for j=#path,2,-1 do
  local a,b=path[j],path[j-1]
  local d=(a-b).Magnitude
  if d>.02 and (a-pos).Magnitude<470 then
   new("Part",trail,{Name="Walk",Anchored=true,CanCollide=false,CanTouch=false,CanQuery=false,CastShadow=false,Material=Enum.Material.Neon,Color=gold,Size=Vector3.new(.79,.07,d+.1),CFrame=CFrame.lookAt((a+b)/2,b)})
  end
 end
end
local function locate()
 local v=position()
 local x,z=loc(v.X/3.57,v.Z/3.57)
 me.Position=UDim2.fromOffset(x-5,z-5)
end
local function showMap(value)
 map.Visible=value hud.Visible=not value
 if value then
  locate() search.Text="" choose(current)
  list.CanvasPosition=Vector2.new(0,math.max(0,(current-2)*rowStep))
 end
end
-- Preserve the walk and the previous prompt setting during desktop photos.
local prompts=game:GetService("ProximityPromptService")
local inputs=game:GetService("UserInputService")
local takingPhoto=false
local hadPrompts=true
local function photoMode(value)
 if value==takingPhoto then return end
 takingPhoto=value
 if value then hadPrompts=prompts.Enabled end
 gui.Enabled=not value
 prompts.Enabled=not value and hadPrompts
 trail.Parent=if value then nil else workspace
end
player.CharacterAdded:Connect(function() photoMode(false) end)
inputs.InputBegan:Connect(function(input,handled)
 if handled then return end
 if input.KeyCode==Enum.KeyCode.P and not map.Visible then
  if inputs:IsKeyDown(Enum.KeyCode.LeftShift) or inputs:IsKeyDown(Enum.KeyCode.RightShift) then return end
  photoMode(not takingPhoto)
 elseif input.KeyCode==Enum.KeyCode.M then
  photoMode(false)
  showMap(not map.Visible)
 elseif input.KeyCode==Enum.KeyCode.V then swapView()
 elseif input.KeyCode==Enum.KeyCode.F and not map.Visible then
  if takingPhoto then photoMode(false) return end
  mini.Visible=true
  hud.Visible=not hud.Visible
 end
end)
local previous
local cameraRequest=0
rs:WaitForChild("Visit").OnClientEvent:Connect(function(i,char)
 local st=stops[i]
 if not st or char~=player.Character then return end
 walkingArrival=nil
 cameraRequest+=1
 local ticket=cameraRequest
 local root=char:FindFirstChild("HumanoidRootPart")
 local dest=Vector3.new(st.point[1],st.ground+4,st.point[2])
 local delta=Vector3.new(st.target[1]-st.point[1],0,st.target[2]-st.point[2])
 if not root or delta.Magnitude<.1 then return end
 local deadline=os.clock()+2.5
 -- The remote can arrive a few frames ahead of the character transform.
 repeat
  game:GetService("RunService").RenderStepped:Wait()
  if cameraRequest~=ticket or player.Character~=char or not root.Parent then return end
 until (root.Position-dest).Magnitude<8 or os.clock()>=deadline
 if (root.Position-dest).Magnitude>=8 then return end
 local camera=workspace.CurrentCamera
 if not camera or camera.CameraType==Enum.CameraType.Scriptable then return end
 local head=char:FindFirstChild("Head")
 local eye=head and head.Position or root.Position+Vector3.yAxis*1.5
 local near=player.CameraMode==Enum.CameraMode.LockFirstPerson or (camera.CFrame.Position-camera.Focus.Position).Magnitude<1
 local from=near and eye or eye-delta.Unit*11+Vector3.yAxis*2
 -- The touch camera keeps its own yaw. Hand back the new pose and focus
 -- together on the next frame, before the player starts walking.
 local before=camera.CameraType
 camera.CameraType=Enum.CameraType.Scriptable
 camera.CFrame=CFrame.lookAt(from,eye+delta.Unit*4)
 camera.Focus=CFrame.new(near and eye+delta.Unit*.4 or eye)
 game:GetService("RunService").RenderStepped:Wait()
 if camera.Parent and camera.CameraType==Enum.CameraType.Scriptable then camera.CameraType=before end
end)
local function selectStop(i,touring,teleport)
 previous=nil
 current=i onTour=touring
 walkingArrival=nil
 showMap(false)
 trail:ClearAllChildren()
 title.Text=stops[i].name
 title.TextSize=#title.Text>32 and 12 or #title.Text>23 and 16 or 19
 nextButton.Text=touring and "Next stop" or "Start tour"
 walking=true lastPos=nil cancel.Visible=true
 if teleport then rs.Visit:FireServer(i) end
 update()
end
mapButton.Activated:Connect(function() showMap(true) end)
close.Activated:Connect(function() showMap(false) end)
walk.Activated:Connect(function() selectStop(choice,false,false) end)
go.Activated:Connect(function() selectStop(choice,false,true) end)
visit.Activated:Connect(function() selectStop(current,onTour,true) end)
local function finish()
 previous=nil
 trail:ClearAllChildren() mapPath:ClearAllChildren() walking=false onTour=false
 cancel.Visible=false
 kicker.Text="UCF   /   CAMPUS EXPLORER" title.Text="Free exploration" title.TextSize=19
 sub.Text="Choose a destination on the map or start a guided walk." nextButton.Text="Start tour"
end
cancel.Activated:Connect(finish)
nextButton.Activated:Connect(function()
 if onTour and current==13 then
  finish()
 elseif onTour then selectStop(current+1,true,false)
 else selectStop((position()-Vector3.new(1271,5,-1810)).Magnitude<40 and 2 or 1,true,false) end
end)
mini.Activated:Connect(function()
 local small=title.Visible
 cancel.Visible=not small and (walking or onTour)
 for _,v in {title,sub,mapButton,visit,nextButton,pace,view} do v.Visible=not small end
 hud.Size=UDim2.fromOffset(334,small and 49 or 154)
 mini.Text=small and "+" or "–"
end)
local arrange=require(rs:WaitForChild("MapLayout"))
local elements={
 map=map,zoom=zoom,land=land,artScale=artScale,mapHeader=mapHeader,credit=credit,
 search=search,list=list,noResults=noResults,selected=selected,metrics=metrics,close=close,
 walk=walk,go=go,disclaimer=disclaimer,choices=choices
}
local function resize()
 local v=gui.AbsoluteSize
 rowStep=arrange(elements,v) or rowStep
 hud.Position=UDim2.new(1,-9,0,6)
 scale.Scale=math.clamp(math.min(v.X/356,v.Y/298),.68,1)
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(resize)
resize()
local function spawned(char)
 char:WaitForChild("Humanoid").WalkSpeed=speed
 local root=char:WaitForChild("HumanoidRootPart")
 task.wait(.35)
 local cam=workspace.CurrentCamera
 local v=root.Position
 if (v-Vector3.new(1271,5,-1810)).Magnitude<45 then
  cam.CFrame=CFrame.lookAt(v+Vector3.new(12,5,7),v+Vector3.new(-6,2,-3))
 end
 if walking then lastPos=nil end
end
player.CharacterAdded:Connect(spawned)
if player.Character then task.spawn(spawned,player.Character) end
game:GetService("RunService").RenderStepped:Connect(function()
 if not walking or not towards then dir.Text="" return end
 local c=workspace.CurrentCamera
 local heading=c.CFrame.LookVector
 local v=towards-position()
 dir.Text="↑"
 dir.Rotation=math.deg(math.atan2(heading.X*v.Z-heading.Z*v.X,heading.X*v.X+heading.Z*v.Z))
end)
while task.wait(.36) do
 if map.Visible then
  locate()
 end
 if walking then
  update()
 else
  local point=position()
  local id=buildingAt(point)
  local label,place,hint
  if id==1 then label,place,hint=indoor(point)
  elseif id==3 then label,place,hint=arenaGuide(point)
  elseif id==9 then label,place,hint=unionGuide(point)
  elseif id==10 then label,place,hint=hittGuide(point) end
  if label then
   if not previous then previous={kicker.Text,title.Text,sub.Text,title.TextSize} end
   kicker.Text=label title.Text=place title.TextSize=18 sub.Text=hint
  elseif previous then
   kicker.Text=previous[1] title.Text=previous[2] sub.Text=previous[3] title.TextSize=previous[4]
   previous=nil
  end
 end
end
