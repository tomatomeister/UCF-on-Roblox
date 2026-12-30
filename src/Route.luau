-- A* on OSM pedestrian segments. Positions and edge lengths use studs.
local vertices,edges={},{}
for line in require(script.Parent:WaitForChild("Network")):gmatch("[^\n]+") do
 local fields=string.split(line,",")
 local links={}
 for j=4,#fields do table.insert(links,tonumber(fields[j])) end
 table.insert(vertices,Vector3.new(tonumber(fields[1]),tonumber(fields[3])+.65,tonumber(fields[2])))
 table.insert(edges,links)
end
local function solve(position,destination,alternatives)
 local start,best=1,math.huge
 for i,v in vertices do
  local d=(v-position).Magnitude
  if d<best then best=d start=i end
 end
 local target=vertices[destination]
 local function estimate(n)
  local distance=(vertices[n]-target).Magnitude
  if alternatives then
   for _,arrival in alternatives do
    distance=math.min(distance,(vertices[n]-vertices[arrival.vertex]).Magnitude)
   end
  end
  return distance
 end
 local heap={{0,start}}
 local cost={[start]=0}
 local parent={}
 local done={}
 while #heap>0 do
  local here=heap[1][2]
  local tail=table.remove(heap)
  if #heap>0 then
   local j=1
   while 2*j<=#heap do
    local child=j*2
    if heap[child+1] and heap[child+1][1]<heap[child][1] then child+=1 end
    if tail[1]<=heap[child][1] then break end
    heap[j]=heap[child] j=child
   end
   heap[j]=tail
  end
  local arrival
  if alternatives then
   for _,candidate in alternatives do
    if candidate.vertex==here then arrival=candidate break end
   end
  end
  if here==destination or arrival then
   local path={}
   while here do table.insert(path,vertices[here]) here=parent[here] end
   return path,cost[here],arrival
  end
  if done[here] then continue end
  done[here]=true
  for _,n in edges[here] do
   local g=cost[here]+(vertices[n]-vertices[here]).Magnitude
   if g>=(cost[n] or math.huge) then continue end
   parent[n]=here cost[n]=g
   local f=g+estimate(n)
   local j=#heap+1
   while j>1 and heap[math.floor(j/2)][1]>f do
    heap[j]=heap[math.floor(j/2)] j=math.floor(j/2)
   end
   heap[j]={f,n}
  end
 end
 return {},math.huge
end
return solve
