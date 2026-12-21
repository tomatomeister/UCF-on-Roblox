-- In a local Studio Play test, inspect the server copy of the jets.
local count=0
for _,p in workspace.Campus.KnightsPlaza:GetChildren() do
 if p.Name~="Bubbler" then continue end
 local head=p:FindFirstChild("Spout")
 local drops=head and head:FindFirstChild("Fountain drops")
 assert(drops and drops.Enabled and drops:IsA("ParticleEmitter"))
 assert(p.CFrame.XVector:Dot(Vector3.yAxis)>.999)
 assert(drops.EmissionDirection==Enum.NormalId.Right)
 local peak=drops.Speed.Min^2/(2*-drops.Acceleration.Y)
 assert(math.abs(peak-p.Size.X)<.05)
 assert(math.abs(head.WorldPosition.Y-p.Position.Y+p.Size.X*.5)<.002)
 count+=1
end
assert(count==24)
return count
