local pond=workspace.Campus.ReflectingPond
local center=pond["Still surface"]
local origin=center.Position
local heights={}
local filter=RaycastParams.new()
filter.FilterDescendantsInstances={workspace.Terrain}
filter.FilterType=Enum.RaycastFilterType.Include
filter.IgnoreWater=false
for _,x in {0,6,12,18,21,26} do
 local p=center.CFrame:PointToWorldSpace(Vector3.new(x*3.57,30,0))
 local hit=workspace:Raycast(p,-Vector3.yAxis*55,filter)
 table.insert(heights,hit and hit.Material.Name.." "..hit.Position.Y or "dry")
end
return {heights=heights,source=tostring(origin),brightness=game.Lighting.Brightness,profile=game.Lighting.LightingStyle.Name,
quality=game.Lighting.PrioritizeLightingQuality,env=game.Lighting.EnvironmentDiffuseScale,ambient=tostring(game.Lighting.Ambient),water=workspace.Terrain.WaterTransparency}
