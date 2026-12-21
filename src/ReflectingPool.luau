-- Native terrain water in Play. The editor and non-terrain preview retain a still surface.
-- Keep this local to the pool. The terrain of the rest of the world is the USGS mesh.
local function fill(pool)
 local surface=pool:FindFirstChild("Still surface")
 if not surface or surface.Transparency>=1 then return end
 local terrain=workspace.Terrain
 local cf=surface.CFrame
 local top=math.round((surface.Position.Y+surface.Size.Y/2)/4)*4
 local scale=3.57
 -- Water is sampled on large LOD tiles. Extend the hidden layer under the level
 -- pad or the coarse shore cuts triangular holes through the visible corners.
 -- This project has no other voxel terrain within the level pad.
 local volume=CFrame.new(cf.X,top-8,cf.Z)*cf.Rotation
 terrain:FillBlock(volume,Vector3.new(112*scale,16,91*scale),Enum.Material.Water)
 terrain.WaterColor=Color3.fromRGB(71,128,127)
 terrain.WaterTransparency=.293
 terrain.WaterReflectance=.333
 terrain.WaterWaveSize=.031
 terrain.WaterWaveSpeed=8
 surface.Transparency=1
 for _,part in pool:GetChildren() do
  if part.Name~="Plume" then continue end
  local mist=part:FindFirstChildOfClass('ParticleEmitter')
  if not mist then continue end
  mist.Color=ColorSequence.new(Color3.fromRGB(215,239,247),Color3.fromRGB(250,252,255))
  mist.Size=NumberSequence.new(.61,2.75)
  mist.Transparency=NumberSequence.new(.76,1)
  mist.Rotation=NumberRange.new(0,360)
  mist.RotSpeed=NumberRange.new(-50,50)
  local head=Instance.new("Attachment")
  head.Name="Jet head"
  head.Position=Vector3.new(part.Size.X*.454,0,0)
  head.Parent=part
  mist.Parent=head
  local drops=Instance.new("ParticleEmitter")
  drops.Name="Falling spray"
  drops.Texture="rbxasset://textures/particles/sparkles_main.dds"
  drops.Size=NumberSequence.new(.28,.7)
  drops.Rate=part.Size.X>18 and 58 or 21
  drops.EmissionDirection=Enum.NormalId.Right
  drops.LightInfluence=.31
  drops.Transparency=NumberSequence.new(.18,.87)
  drops.Acceleration=Vector3.new(1.18,-9.81*scale,-.15)
  drops.SpreadAngle=Vector2.new(27,27)
  drops.Speed=NumberRange.new(5,12)
  drops.Lifetime=NumberRange.new(.56,1.12)
  drops.Parent=head
 end
end
return fill
