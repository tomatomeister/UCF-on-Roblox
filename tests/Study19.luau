local b=workspace.Campus.Buildings
local function count(model,name)
 local n=0
 for _,obj in model:GetChildren() do
  if obj.Name==name then n+=1 end
 end
 return n
end
local tower=b.a315870026
assert(count(tower,'Mail slot')==0)
assert(count(tower,'Reception casework')==2)
assert(count(tower,'Spine label')==30)
assert(count(b.a542581704,'Vertical fin')>10)
assert(count(b.a542581696,'Hip facet')==8)
assert(count(b.a319837354,'Service panel')>0)
local roof=count(b.a1652843846,'Hip facet')
assert(roof==24)
return {roof=roof,binders=count(tower,'Binder')}
