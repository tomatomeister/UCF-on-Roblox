local fill=require(script.Parent:WaitForChild("ReflectingPool"))
local pond=workspace.Campus:WaitForChild("ReflectingPond")
fill(pond)

-- The six raised plaza troughs are too shallow for terrain voxels. The
-- cylinder length gives each small jet its own speed and return time.
for _,nozzle in workspace.Campus:WaitForChild("KnightsPlaza"):GetChildren() do
 if nozzle.Name~="Bubbler" then continue end
 local gravity=9.81*3.57
 local speed=math.sqrt(2*gravity*nozzle.Size.X)
 local base=Instance.new("Attachment")
 base.Name="Spout"
 base.Position=Vector3.new(-nozzle.Size.X*.5,0,0)
 base.Parent=nozzle
 local drops=Instance.new("ParticleEmitter")
 drops.Name="Fountain drops"
 drops.Texture="rbxasset://textures/particles/sparkles_main.dds"
 drops.Color=ColorSequence.new(Color3.fromRGB(201,232,240),Color3.fromRGB(241,251,254))
 drops.Size=NumberSequence.new(.086,.149)
 drops.Transparency=NumberSequence.new(.16,.76)
 drops.LightInfluence=.27
 drops.EmissionDirection=Enum.NormalId.Right
 drops.Acceleration=Vector3.new(0,-gravity,0)
 drops.SpreadAngle=Vector2.new(7,7)
 drops.Rate=14
 drops.Speed=NumberRange.new(speed*.986,speed*1.063)
 drops.Lifetime=NumberRange.new(1.924*speed/gravity,2.049*speed/gravity)
 drops.Parent=base
end
