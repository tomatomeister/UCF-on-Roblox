"""Verify recessed sink dimensions and preserve walk clearance across versions."""
import json,zipfile
from pathlib import Path
file=Path("world/Buildings/a315870026.model.json")
with zipfile.ZipFile("UCF Source 1.13.zip") as src:
 old=json.loads(src.read(str(file)))["Children"]
new=json.loads(file.read_bytes())["Children"]
def obstacles(items):
 return [o for o in items if o["Properties"].get("CanCollide",True) and o["Name"] not in ("Base cabinet","Countertop")]
assert obstacles(old)==obstacles(new)
for name in ["Base cabinet","Countertop"]:
 before=[p["Properties"] for p in old if p["Name"]==name]
 after=[p["Properties"] for p in new if p["Name"]==name]
 def contained(p,b):
  r=b["CFrame"]
  offset=[a-c for a,c in zip(p["CFrame"][:3],r[:3])]
  return r[3:]==p["CFrame"][3:] and all(2*abs(sum(v*w for v,w in zip(offset,r[3+i::3])))+p["Size"][i]<=b["Size"][i]+.001 for i in range(3))
 assert all(any(contained(p,b) for b in before) for p in after)
print("All Tower III collision volumes unchanged or reduced")
