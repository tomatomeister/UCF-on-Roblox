-- Studio Edit only, on a disposable local preview. Run the exact Play initializer for camera checks.
local pool=workspace.Campus.ReflectingPond
require(game.ServerScriptService.ReflectingPool)(pool)
local center=pool["Still surface"]
local at=Vector3.new(center.Position.X,10,center.Position.Z)
local filter=RaycastParams.new()
filter.FilterDescendantsInstances={workspace.Terrain}
filter.FilterType=Enum.RaycastFilterType.Include
local hit=workspace:Raycast(at,Vector3.new(0,-30,0),filter)
return {water=hit and hit.Position.Y,material=hit and hit.Material.Name,profile=game.Lighting.LightingStyle.Name,
quality=game.Lighting.PrioritizeLightingQuality,hidden=center.Transparency}
