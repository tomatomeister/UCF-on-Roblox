# Geographic validation • unresolved flags carried into prototype

The study rectangle spans 28.581–28.623 N and 81.217–81.174 W. It includes neighboring properties and is not a campus boundary. The Orlando extract yielded 12,557 feature records including 5,011 building areas in this window. Four invalid regional areas could not be assembled before spatial filtering. See cache/extract.log. No claim of complete coverage.

## Evidence

* inventory.csv contains 197 geolocated records classified as buildings by map.ucf.edu inside the window, including some fields and services. UCF keys identify records. OSM area IDs are osmium IDs. Even IDs are twice the way ID, odd IDs are twice the relation ID plus one. Candidate matching uses nearest non-roof building with explicit exceptions in validate.py. A candidate is not a verified identity. 28 markers are over 5 m from candidates. Millican's marker is on its canopy, 6.95 m from the main footprint. The writing center's own page places it inside Trevor Colbourn Hall.
* Coordinates use WGS84 azimuthal equidistant centered at 28.602 N, 81.2 W. X is east and Z south at 3.57 studs/m. DEM_m samples USGS 1/3 arc-second ground elevation near the pin, unsuitable for doorway thresholds. No building heights inferred.
* overlap.csv compares Buildings_2017 from the ArcGIS UCF study space service with OSM by maximum intersection over union. 29 usable polygons, one null. Six fall below the 80% review threshold. This historical subset cannot certify current campus coverage. See cache/check40.png and check91.png for different internal divisions of the adjoining Engineering buildings. The library's 73% overlap needs assessment against the 2020 Connector addition documented by UCF Libraries. Tower III aligns visually in check132.png.
* priority.csv and access.csv cover 13 geographic targets. The pedestrian graph tests shared node IDs on selected ways, undirected, from all four mapped Tower III entrances. It excludes explicitly private or forbidden ways but does not certify access, schedules, accessible routes or walking times. Entrance matches use a 2 m boundary tolerance. Outdoor landmarks need no door.
* cache/access135.png shows missing pedestrian segments around the stadium. The connected subset stops 11.95 m short of the stadium site. UCF Athletics reports a new Roth Tower in 2026. The tile acquisition date is unknown. A current surveyed outline and public gate connections remain unverified. Knights Plaza I has adjacent paths but no matching connected entrance. In cache/access319.png the UCF Engineering Research Pavilion pin is near the nature pavilion. The 2021 UCF survey lists 319 separately. Reject the nearest building result, Parking Garage C. Do not assign both pavilion IDs to one outline without evidence.
* Overlay key — cyan OSM buildings, yellow historical GIS, red official pin, magenta selected paths on access images. Esri imagery is for comparison only.

The 80% overlap and 10 m gap filters are review heuristics, not UCF standards. Some flags concern non-buildings. Resolve feature types, dated geometry, entrances and network omissions before accepting the base. No candidate or estimated detail has been promoted to finished geometry.

The survey URL returned HTML. Only the indexed survey excerpt was available for the 319 check. The cached survey-response.html is not the PDF.

## Studio build checks

User authorized progression with unresolved discrepancies. Studio loaded 236 models and 13 stops. Tower III spawn tested at X 1270.92, Z -1809.99 on concrete. Streaming was enabled. Client HUD loaded at WalkSpeed 5. Visit remote tested from Tower III to Recreation and Wellness Center, landing on concrete at X 284.2, Z 2283.9. Full walk-through and visual comparison remain pending.

## Playtest beta update

The preceding checks describe the outdoor prototype. In the beta, campus paths are subdivided and links through building interiors are excluded from the navigation graph. The additional business doors at Knights Plaza are estimated from OSM points. They do not resolve the original entrance-data gap. See release/Testing.md, generated.csv and destinations.csv for current results. The validation discrepancies remain open.

## Version 0.3

The generated network has 13,154 vertices and 13,550 edges. The 13 guided stops cover 5,128.2 meters. The 129 directory entries include exterior stops. The model inventory counts 236 buildings inside the study selection. The 26 geographic flags remain open. See release/0.3/Testing.md for playtest coverage. Source-only extracts omit the cached review imagery.

## Version 0.4

The pedestrian polygon a677132960 is paved in the model. tour.py uses a four-meter grid clipped to this mapped public space, excludes building interiors, and connects it to the footway graph only where straight segments lie on the plaza. The resulting links are estimates for free walking on a surface. The arena destination now sits 5.51 m outside its footprint and faces the modeled door. Its final approach passes a separate 0.58 m block-clearance check. This improvement does not establish the locations of current real-world gates or resolve the original 26 review flags.

The revised graph has 14,345 vertices and 15,768 links. The 13-stop itinerary spans 5,065.3 m. See release/0.4/Testing.md for the limits of the checks.

## Version 0.5

Stop 8 uses the west portal. The east door remains accessible from the meditation garden. The narrow west approach uses an explicit segment clearance check and Studio rays. The two revised legs are 512.8 m and 335.7 m. All other rounded shortest paths matched 0.4. The garden follows OSM a1659067816, the pond follows a2725354844, and the western taper of a308490448 is interpreted as a terrace. The entrance feedback and aerial review do not settle the 26 existing geographic flags. See release/0.5/Testing.md.

## Version 0.6

The parking audit checked serialized stripe rectangles and full generated bays. In 0.5 there were 700 intersecting pairs, 13 stripes beyond pavement boundaries and 1,938 surface stripes touching the new exclusion buffers, including mapped reserved spaces. In 0.6 all three counts were zero. The comparison uses the same buffers for both versions. It measures geometry rather than actual stall inventory. The new graph retains 129 destinations, 14,320 connected vertices, 15,744 clear links and a 5,170 m itinerary. The 26 geographic flags remain unresolved.


## Version 0.7

The original 26 discrepancy flags remain visible in flags.txt. Two concern entry connectivity, six concern historical footprint comparisons, and eighteen are pin-to-polygon discrepancies. A nearest candidate in inventory.csv is a comparison record only. A field, service or garden does not acquire the identity of a nearby building. See generated.csv for the actual model inventory. The directory uses the university spelling of Flagler Hall.

The height mesh has 21,547 triangles. Relative heights range from −8.128 m to +3.845 m around a 22.189 m datum. Adjacent pads can merge and flatten broad areas. Mesh deviation from the fitted grid reached 0.057 m. This measures interpolation, not real-world surveying accuracy. The maximum fitted face gradient is about 5.48%. Walkability checks use collision surfaces and do not establish real-world accessibility.

The serialized route graph contains 14,316 connected vertices and 15,740 links. The 13 guided stops span 5,170 m. A destination pin is an outdoor starting position. The main Honors entrance is on the west approach. The stadium is still an exterior stop. University data and historical geometry are retained separately from interpretive changes.

## Orientation Edition 1.0

Six source polygons previously generated as building shells on the arena forecourt are plaza features. Five have amenity=shelter and one has leisure=bandstand. Their outlines remain in the source data. plaza.py interprets them as open shade structures and a low platform. The generated inventory now has 230 building models. The original pin discrepancy report remains separate from this correction.

On East Plaza Drive, the mapped footway ran under projecting shop signs and the parcel cabinet. The visitor path uses the center of the wider modeled sidewalk, maintaining a setback from the road. The entrances are projected onto the Tower III boundary and checked for direct clearance. This routing choice changes the two stadium legs because the previous route detoured around a disconnected stretch of pavement. The revised network contains 14,519 vertices and 16,073 links. The thirteen-stop route spans 4,711.1 m at 3.57 studs/m. Retail entries 130 and 131 are optional.

## 1.1 • District review

See release/1.1/Compare.html for the street and aerial comparisons and release/1.1/Testing.md for the Studio checks. A separate audit of the regenerated map found 14,480 connected nodes and 16,033 clear links. The mapped itinerary remains 4,711.1 m. Terrain heights, street elevations and storefronts remain approximations. See flags.txt for the 26 original reference discrepancies. The new roof, plaza and landscape treatments do not resolve those source discrepancies.

## 1.2 • Building studies

The current graph has 14,485 vertices, 16,037 links and a 4,711.1 m itinerary. Seventy-four additional exteriors use photographic references, including shared views of the Neptune residences. The updated heights remain estimates. The Hitt Library study-room cluster and Towers interior furniture are interpretive. The geographic comparisons in flags.txt remain unresolved. See release/1.2/Testing.md and release/1.2/Sources.md.

## 1.3 evidence scope

Ten of the original 122 estimated records now have visual studies. The other 112 retain estimated status. A revised model does not resolve the geographic flags. The Towers tour represents a unit type and cannot establish the dimensions or decor of an individual apartment.

## 1.29 common areas

The refreshed graph contains 14,463 connected vertices and 16,015 clear links. Its 12 tour legs total 4,711.0 m. A Play avatar traversed these 12 legs without repositioning after the initial start. These checks describe the model. A historical library polygon predates the Connector expansion. The later public maps and photographs informed placement of the two level-2 approaches, with rooms placed within the contemporary OSM footprint. The historical overlap discrepancy remains documented. The pond uses UCF's published 182 by 120 feet as a scale check. Its floor, water depth transition and surrounding grades are approximate.

## 1.30 common areas

The graph contains 14,543 connected vertices and 15,679 checked links. Its twelve legs total 4,742.2 m, or 56.43 minutes at the guide's walking pace. Studio completed 954 checkpoints without recovering from a stuck position. Visits to all 132 outdoor stops passed the position and facing checks. The 230 building models and the outdoor destinations are different inventories.

Building 480 uses the commemorative circle at the south end of Memory Mall as its destination, based on the UCF memorial description, mapped walks and site photographs. The earlier pin near Health Sciences I is retained in the historical data. The mall flagpole uses the published 80 ft height. The placement of planting beds, benches, memorial decoration and the paving patterns remains approximate.

The site study uses the 32 mapped palms and five open shelter locations on Knights Plaza. The arena seating plan and published measurements informed the two public levels. Four fit checks for the plan have residuals of about 0.3 to 2.9 m. The arena capacity matches a basketball configuration. Seats, railings and back-of-house limits are estimated. See the source tables and review notes for the scope of verification. No change to the unresolved campus-wide historical footprint discrepancies is implied.

## Linux portability investigation (1.31)

The transferred 21,547-triangle terrain and the Linux refit (21,665 triangles) use the same cached DEM. The Linux fit reports a maximum 0.057 m sample deviation and maximum grade 0.054784. Comparing the reconstructed surfaces at all 76,053 original 10 m grid samples gives a median difference of zero, 95th percentile effectively zero, and maximum difference 0.09067 m (13 samples exceed 0.057 m between the two approximations). This is consistent with adaptive triangulation choosing different diagonals/refinement vertices. Both approximations have their own fit tolerance. Keep the transferred terrain for interior-only work; neither triangle counts nor equal serialized vertices establish a terrain defect.

Regenerating navigation on Linux against the original scene and terrain produced the same XY coordinates and adjacency as regenerating it against the full Linux scene. The earlier Mac source graph has 14,545 vertices and 15,682 clear edges; the Linux graph has 14,539 and 15,681. Differences affect the first two guided legs (382.8 → 369.6 m and 100.4 → 98.1 m); ten remaining rounded legs agree. All 132 destinations and edge clearance passed with the original geometry and with the regenerated scene. This isolates the variation to geographic/clearance computation on the Linux platform rather than the triangulation fallback. The existing source graph and tested preview remain the acceptance baseline until a route change is intended and verified in Studio.

The 1.13 kitchen audit compared every non-cabinet collision object in Tower III, including rooms and exterior components changed during later versions. The 1.14 kitchen revision is the relevant fixture baseline. All 1.14 cabinet, countertop, sink, burner and related fixture records match both transferred and Linux-regenerated geometry exactly. The current offline kitchen audit checks each oven's local component counts, burner orientation and sink height, and compares the scoped fixture records against the 1.14 archive when available. It does not impose a global Tower III collision freeze.

## 1.31-G Student Union interior (offline candidate)

The original 4,591 exterior records, 243 other generated models, terrain and route graph are retained exactly. The targeted Union model now has 23,127 top-level records. The cached July 2025 room schedule specifies the dimensions and capacities used for the three ballrooms, seven meeting rooms and Charge On Chamber. The chamber's 107 seats and 14/18/12 board-room seating counts are verified. The three public floor registrations, roof and entrances remain those of the existing Union C design. Schematic plan positions, room partitions, visual finishes and furniture spacing remain interpretations of the available references rather than a surveyed reconstruction.

The offline diagnostic reconstructs serialized floor triangles and solid part projections in metres. Floor surface coverage is 99.97%, 100% and 100%. There are 101, 298 and 237 seats respectively, all supported by floor polygons. The audited 0.35 m-radius planar free regions connect the public landmarks and seven meeting-room approaches, and the new seats do not intersect other solids at cushion height. The candidate keeps the 14,545-vertex, 15,682-edge source route and all 132 destinations. Planar clearance cannot certify avatar movement, actual rendering, physics, moving doors, lift prompts, stairs or streaming. Run `tests/UnionCheck.luau` and `tests/WalkUnion.luau` in Studio, and inspect the new chamber, meeting and lounge seats in Play before promoting a numbered tested preview.
