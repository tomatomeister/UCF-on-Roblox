"""Record the limits of each reference for the 122 original shell records."""
import csv
from pathlib import Path

evidence={}
def group(ids,kind,scope):
 for i in ids.split():
  assert 'a'+i not in evidence
  evidence['a'+i]=(kind,scope)

group('308490426 309479786 309479808 309479844 309480188 315870004 315876478 342122474 342122476 542574626 1654448016','Campus photograph','Visible elevation only. Exact materials and hidden faces inferred.')
group('309479800','Campus photograph of entrance','Office entry only. Other bays borrow Garage D proportions.')
group('308490436 319837386 609830006','Street View','Roadside elevation. Details away from the street are approximate.')
group('1839585486','Street View through trees','Massing and visible canopy. Much of the elevation was obscured.')
group('308490634 319837332','Historic photographs','Exterior study. Current finishes remain unverified.')
group('319837382','Historic construction photographs','Theatre wing interpreted from photographs of the wider complex.')
group('309479642 309479950 319837340','Housing community photograph','Shared architectural details. No individual facade match.')
group('319837354 542581696','Aerial photograph','Footprint and roof shape only. Walls and openings are illustrative.')
group('542581700','Aerial and pool photograph','Context only. Service windows and height are estimates.')
group('542581704 1652843846','Aerial and architect description','Building type and roof treatment. Exact elevation unresolved.')
group('309479674','University energy directory','Image and directory coordinates. Conflicting building number.')
group('922992000','University project photograph','Window grid and brick piers. Unseen walls inferred.')
group('4228005','Athletics rendering and historical aerial','New west tower concept and bowl. Dimensions and circulation inferred.')
group('2698113458','Athletics description and aerial','West grandstand footprint and press cabin function. Finishes inferred.')

group('1216307586 1216307588','Street View','Front porch and roof profile only. Dimensions and side elevations estimated.')
group('1216307590','Street View through trees','Red entrance and pale exterior visible. Roof and window placement inferred.')
group('315876490','Athletics and contractor photos plus Street View','Tower, double deck and dugouts. Field placement, stands and rear bays approximate.')
group('1839585488','Street View','Low lobby elevation, canopy, glazing and piers. Unseen ends and roof depth inferred.')
group('309480096','Street View','West facade with two red doors. Roof and rear walls inferred.')
group('2935779024 2935779026 2935779028 2935779030','Street View and transit photograph','Shared canopy study. Bench locations and details inferred. Numbers denote west-to-east order only.')
group('788508744','Street View and architectural photographs','Three storeys and south glazing. Other elevations interpreted from exterior photos.')
group('309479732','Historic Street View','December 2018 vestibule only. Tenant and remaining window positions unconfirmed.')
group('309480216','Street View through trees','Brick lower enclosure, piers and belt only. Upper tank obscured.')
group('2833561050','University photograph, aerial and construction report','Proportion of open rehearsal space and brick room. Details, field markings and precise orientation estimated.')
group('619689180','University kiosk photograph','Service counter and canopy. Orientation and depth estimated.')
group('319837326','Street View and university photograph','Front portico, shutters and finish. Conflicting chapter names, tenancy not established.')
group('542574628 542574632 542574634','Street View of Ara Drive laboratory row','Road-facing elevations. Facility labels and hidden faces uncertain.')
group('1373670860','Campus photograph, aerial and UCF project record','East front and three levels. Footprint inferred from projecting bay and floor area. Other elevations approximate.')
group('2732683656','Historical UCF Commons photograph','Entrance canopy and vent. Current use, signage and wall heights uncertain.')
group('1113519478','March 2020 Street View and aerial','Open bays and south entrance. Other faces and overall height estimated.')
group('613254396','April 2026 Street View and aerial','North brick wall and green roof. Side awnings approximate.')
group('2852180376','UCF Arboretum entrance, side and interior photographs','Greenhouse frame, vents and brickwork. Plant arrangement and bench positions inferred.')
rows=list(csv.DictReader(Path('refinements.csv').open()))
assert len(rows)==122
assert set(evidence)=={r['area'] for r in rows if r['current evidence']=='photo-informed exterior'}
with Path('evidence.csv').open('w',newline='') as file:
 writer=csv.writer(file)
 writer.writerow(['area','name','reference type','limits'])
 for row in rows:
  key=row['area']
  name='West track grandstand' if key=='a2698113458' else row['name']
  writer.writerow([key,name,*evidence.get(key,('Estimate','No building-specific visual study recorded.'))])
print(len(evidence),'reference studies and',len(rows)-len(evidence),'estimates')
