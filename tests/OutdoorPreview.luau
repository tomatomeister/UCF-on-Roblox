local rs=game.ReplicatedStorage
local apply=require(rs.OutdoorFinishes)
return {
 tower=apply(workspace.Campus.TowerCourt,require(rs.TowerGround),true),
 union=apply(workspace.Campus.UnionGrounds,require(rs.UnionGround),true),
 mall=apply(workspace.Campus.MemoryMall,require(rs.MallGround),true),
 plaza=apply(workspace.Campus.KnightsPlaza,require(rs.PlazaGround),true),
 arena=apply(workspace.Campus.Buildings.a315876460,require(rs.ArenaGround),true),
}
