-- Layout in CoreUISafeInsets coordinates. Only the artwork scales down on
-- landscape phones. Keep the list, search and visit controls at reading size.
local function put(obj,x,y,w,h)
 obj.Position=UDim2.fromOffset(math.floor(x),math.floor(y))
 obj.Size=UDim2.fromOffset(math.floor(w),math.floor(h))
end

return function(ui,view)
 if view.X<1 or view.Y<1 then return end
 local stacked=view.Y>view.X*1.08 or (view.X<570 and view.Y>=485)
 local pad=math.min(11,math.floor(math.min(view.X,view.Y)*.019))
 local wide,tall=view.X-2*pad,view.Y-2*pad
 local minW,minH=if stacked then 336 else 548, if stacked then 572 else 260
 local maxW,maxH=if stacked then 464 else 840, if stacked then 884 else 536
 local factor=math.clamp(math.min(wide/minW,tall/minH),.2,1)
 if factor==1 then factor=math.clamp(math.min(wide/maxW,tall/maxH),1,1.4) end
 local w=math.min(maxW,math.floor(wide/factor))
 local h=math.min(maxH,math.floor(tall/factor))
 ui.zoom.Scale=factor
 ui.map.Size=UDim2.fromOffset(w,h)
 local compact=h<435 or w<708
 local edge=compact and 9 or 15
 local space=compact and 9 or 15
 local row=compact and 40 or 42
 local head=compact and 32 or 52
 local foot=compact and 37 or 46
 local areaH=stacked and math.min(h-362,w-2*edge) or h-head-foot
 local artScale=math.min(1,areaH/410,(stacked and w-edge*2 or math.min(w*.475,w-293-edge*3))/402)
 local artW=math.floor(artScale*402)
 local artH=math.floor(artScale*410)
 local leftW=stacked and w-2*edge or math.max(artW,math.floor(math.min(w*.418,w-293-edge*3)))
 local right=stacked and edge or leftW+edge+space
 local column=w-right-edge
 local top=stacked and (head+artH+foot) or edge
 local closeWidth=compact and 68 or 80
 ui.mapHeader.TextSize=compact and 18 or 23
 put(ui.mapHeader,edge+2,2,leftW-(stacked and closeWidth or 0),head-4)
 ui.artScale.Scale=artScale
 ui.land.Position=UDim2.fromOffset(edge+math.floor((leftW-artW)/2),head)
 -- Put the credit below the map even when the viewport changes orientation.
 ui.credit.TextSize=compact and 11 or 12
 ui.credit.TextXAlignment=Enum.TextXAlignment.Center
 ui.credit.Text="Blue dot = you   ·   Approximate map\n© OpenStreetMap contributors"
 put(ui.credit,edge,head+artH,leftW,foot)
 if stacked then
  put(ui.close,w-edge-closeWidth,6,closeWidth,row)
  ui.mapHeader.Size=UDim2.fromOffset(w-edge*3-closeWidth,row)
  ui.land.Position+=UDim2.fromOffset(0,18)
  ui.credit.Position+=UDim2.fromOffset(0,18)
  top+=18
  put(ui.search,right,top,column,row)
 else
  put(ui.close,w-edge-closeWidth,top,closeWidth,row)
  put(ui.search,right,top,column-closeWidth-7,row)
 end
 local searchBottom=top+row+7
 local buttons=h-edge-row
 local half=math.floor((column-7)/2)
 local disclaim=compact and 0 or 23
 local details=buttons-53-disclaim
 put(ui.list,right,searchBottom,column,details-searchBottom-4)
 put(ui.noResults,right+6,searchBottom,column-12,44)
 put(ui.selected,right+1,details,column-2,24)
 put(ui.metrics,right+1,details+24,column-2,21)
 put(ui.walk,right,buttons,half,row)
 put(ui.go,right+half+7,buttons,column-half-7,row)
 ui.disclaimer.Visible=disclaim>0
 put(ui.disclaimer,right+1,buttons-disclaim-3,column-2,disclaim)
 ui.search.TextSize=column<330 and 14 or 16
 ui.metrics.TextSize=column<326 and 12 or 13
 ui.selected.TextSize=column<326 and 14 or 16
 for _,obj in ui.choices do
  obj.Size=UDim2.new(1,-9,0,row)
  obj.TextSize=compact and 14 or 15
 end
 return row+4
end
