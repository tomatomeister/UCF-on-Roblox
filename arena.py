"""Build only the public area of the arena and a general basketball setup."""
import arena_bowl,arena_floor,arena_rig,arena_lobby

def public(put,parts,fill):
 index=len(parts)
 s=arena_bowl.site(put,parts)
 arena_bowl.stands(s)
 arena_floor.build(s)
 arena_rig.build(s)
 arena_lobby.build(s,fill)
 seats=sum(o["ClassName"]=="Seat" for o in parts[index:])
 assert seats==9400,seats
 print('Arena basketball setup',seats,'interactive positions')
