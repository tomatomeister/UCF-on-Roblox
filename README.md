# UCF Campus Explorer · Orientation Edition

Open [the tested whole-campus preview](previews/UCF-Campus-Latest.rbxl) in Studio and press Play. The [1.30 archive](release/1.30/UCF-Explorer-1.30.rbxl) and [controls](release/1.30/Start%20Here.md) remain available while 1.31 is in development. Numbered builds include test versions. The place works without Rojo or local network services.

## Preview photos

The [local post kit](previews/Preview-Posts-01/Start.html) includes Studio captures, captions, accessibility text and a vertical slideshow. Keep the unofficial preview label. Some locations are illustrative and the game is still in development.

In the desktop preview, press **P** in Play to hide the guide, walk markers and proximity prompts. Press **P** again to restore them. **V** toggles first person. **M** restores the guide and opens the map. Roblox's own system icons and chat are separate. Use Save As to keep your changes in a personal copy.

## Linux development workflow

The OptiPlex is the primary source-development machine. Ubuntu uses Python 3.14 and Rojo 7.7.1 for Linux x86-64. The transferred Mac virtual environment and its Rojo archive are preserved. The exact Python packages are pinned in `requirements.txt`. Setup uses only project-local tools.

```sh
./setup-linux.sh
.venv-linux/bin/python dev.py build
.venv-linux/bin/python dev.py validate
.venv-linux/bin/python dev.py package
```

`build` assembles the current generated models with Rojo. `validate` copies only the necessary source, models, cached inputs and release assets into a new `tmp/candidate-*` directory, then runs the offline checks. `package` also regenerates the four HTML guides, tests the Coverage search, builds the place, checks both ZIPs and writes SHA-256 checksums. Commands print the candidate directory and leave the existing preview and release archives intact. Every successful `dev.py build` or `dev.py package` atomically updates `UCF-Latest.rbxl` in the project root for convenient retrieval. This file is the latest local build; the tested preview remains under `previews/`. Node and zstd are already available on the server. The working directory is the project root.

For a local interior or exterior edit, look up the building area ID in `generated.csv`, edit its existing generator, and regenerate only that model using the cached terrain. For example, the Student Union is `a308490528`.

```sh
.venv-linux/bin/python dev.py package --building a308490528 --union-interior
```

Use `--union-interior` with the Student Union alone to preserve its serialized exterior geometry and previously tested entrances. The amber skylight finish is applied to the existing glazing records without changing their transforms. Repeat `--building` for multiple existing non-garage buildings when regenerating the entire selected models. Review the candidate's changed model and corresponding row in `generated.csv` before copying them back into the working source tree. A targeted build skips the terrain, roads, parking, landscaping and route regeneration. For footprint changes, parking garages, shared site geometry, terrain, exterior approaches or navigation changes, use the full candidate workflow and review geometry and route differences before adopting its outputs.

```sh
.venv-linux/bin/python dev.py package --full
```

The full command uses `cache/features.json`, `cache/map.html`, `cache/elevation.tif` and `cache/gis.json` to build the geometry and run `tour.py`. The cached source files are shared read-only by convention. Candidate `ground.npy`, `rows06.json` and all generated outputs are independent. The source ZIP includes the generated scene and navigation, so building a place does not require geographic downloads. The original Mac `cache/rojo.zip` and geographic source digests in `manifest.json` are retained. Fetch or extract new data only for an explicitly required research update, using `fetch.py`, `extract.py` and `review.py` in that order. The Mac Rojo archive recorded by `fetch.py` is for Apple Silicon; Linux uses `setup-linux.sh`.

### Offline validation and remote playtesting

The offline workflow checks model inventory, finite orthonormal part transforms and dimensions, baked navigation link clearance, parking stripe and bay clearance, library seating and floor footprints, palm geometry, common-room furnishings and guide links. `Coverage.html` displays a searchable plan of buildings; `Parking.html` visualizes marked spaces. These are CPU-generated geometry previews. Existing Studio captures in `Views` are historical; candidate packages explicitly mark playtesting as pending. For actual lighting, meshes, collisions, streaming, prompts, stairs, seating, lifts and avatar movement, run Studio Edit and Play tests on a supported Windows or Mac workstation as described below.

Retrieve a candidate over the existing private SSH connection (substitute the printed directory name and the server's reachable SSH hostname). On the remote workstation:

```sh
scp ai-dev@grandpoptiplex:/home/ai-dev/projects/ucf/tmp/candidate-EXAMPLE/release/1.31/UCF-Explorer-1.31.rbxl .
scp 'ai-dev@grandpoptiplex:/home/ai-dev/projects/ucf/tmp/candidate-EXAMPLE/UCF Campus Explorer 1.31.zip' .
scp ai-dev@grandpoptiplex:/home/ai-dev/projects/ucf/tmp/candidate-EXAMPLE/SHA256SUMS-1.31 .
```

Compare the downloaded place's SHA-256 with its entry in the checksum file (`sha256sum` on Linux or `shasum -a 256` on macOS). Open a scratch copy in Studio, test locally, and record results in `PROGRESS.md` and the appropriate release testing notes. Return the numbered reviewed place via SCP if needed. Use `desktop_preview.py` only after Studio acceptance to promote a numbered preview. Source synchronization uses the existing Git remote; candidate artifacts are intentionally kept locally in `tmp/` and transferred over SSH.

For Mac source builds, the original command remains `rojo build default.project.json -o Rebuilt.rbxl`. Rojo 7.7.1 was used on Apple Silicon. If the Linux server is unavailable, the preserved Mac environment supports `.venv/bin/python dev.py package` and the same scoped validation commands. `dev.py` selects Rojo from the active environment and labels the package's build platform. The original Python 3.13 workflow remains available there.

## Layout

- build.py generates the 3.57 studs/m scene. Local X points east and negative Z points north. residence.py creates Tower III apartments and courtyard elevations. public_spaces.py builds the Union and Engineering. honors.py creates the Honors lobby, forecourt and Meditation Garden. details.py generates the furnished rooms and landmarks.py creates site details, roof fittings and facade treatments.
- world/Buildings has a Rojo model per OSM area ID. generated.csv tracks what was built. inventory.csv tracks geographic matches from the earlier audit. Neither establishes current occupancy. Regeneration overwrites generated files. Move replaced models outside world before regenerating and check for obsolete IDs if changing the extract.
- tour.py produces src/Network.luau and src/Tour.luau. src/Route.luau performs shortest path searches on the undirected path network. src/Guide.client.luau controls the HUD. Visit.server.luau limits travel requests to indexed outdoor stops. Building.server.luau handles proximity prompts and floor changes.
- Run tests/Studio.luau, tests/Grade.luau, tests/Interiors.luau, tests/Architecture.luau, tests/Amenities.luau, tests/Entries.luau, tests/Honors.luau, tests/Parking.luau and tests/Passage.luau in the Studio Edit command bar. See release/1.31/Testing.md for scope and gaps. Run audit_walk.py after tour.py for the link clearance and itinerary checks.

## Accuracy and credits

Independent student orientation project. Terrain follows a smoothed USGS 3DEP surface with level pads for buildings, lots and water. USGS ground elevation appears in destination previews. Footprints and path centerlines come from OpenStreetMap. Colors and facade patterns use visual references. Elevations, floor heights, materials, glazing, roof equipment, parking stripes, landscaping and many widths are estimates. Five shop entries are projections from OSM business points. Building plans, room locations, furnishings and travel times are approximate. The lifts transfer by floor. They have no animated car.

The Towers apartment mirrors the published 4/2 arrangement. Dimensions for several fixtures and furniture items come from UCF Housing. Its placement within Tower III, repeated units, corridor and lobby are estimates. The Hitt Library uses UCF floor maps, the two level-2 approaches and room photographs. Partition locations, finish patterns, structural dimensions and entrance elevations remain estimates. All other interiors are illustrative. The stadium is an exterior stop. This release includes an abstract visitor map and a finite terrain boundary.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), via BBBike. Geographic data and derived network supplied under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Preserve attribution and provide the corresponding derived data when sharing. Sources and digests in manifest.json, references/manifest.json and references/photos.json. Research imagery, floor plans, PDFs and raw third-party downloads are excluded from both ZIPs. Check applicable third-party permissions before public release.


## Studio test sequence

Open a clean build in Edit mode for the geometry checks. In Play mode, use the client command bar with tests/WalkAmenities.luau. Read LocalPlayer.RoomReport.Value for the ten checkpoints. Run tests/Traverse.luau separately in a fresh play session. LocalPlayer.WalkReport.Value contains distance, point count, leg number and obstructions. A completed full run reports leg 14. Tests reposition the avatar at the start and are excluded from the game. For a release build copy the destination and inventory CSVs and the place to release/1.31 before running package.py.


## Parking review

The source includes parking.py, audit_parking.py and parking_review.py. The builder saves row endpoints in cache/rows06.json and counts in parking.csv. After a geographic rebuild, run audit_parking.py to test both the compiled paint rectangles and full bays against the cached geographic features. Pass the path to an older world folder to compare it. Run parking_review.py to regenerate the searchable plan index. Studio uses tests/Parking.luau to sample the surface at both ends and the center of every marking.


## Geometry and navigation

grades.py samples the elevation raster, fits pads and writes cache/ground.npy. Run build.py before tour.py. The client and server read baked heights from Network and Tour. BuildingAt tests inset building outlines before showing an outdoor walking line. tower_halls.py builds the Tower III side and rear corridors. facades.py adds window and masonry details to nine exterior models. Use tests/WalkWings.luau in a fresh play session and check LocalPlayer.SideReport.Value for the side-to-side walk.

The player archive contains the Studio place, offline guide, Studio views and parking plans. The source archive contains the Rojo inputs and reports. Copy the player archive's Views folder into release/1.31 to regenerate Explore.html with campus_guide.py. Run package.py from the project root to write both archives and the checksum list. Compute checksums before opening and saving the packaged place in Studio.

## Orientation Edition

plaza.py separates open forecourt features from buildings and supplies the two East Plaza storefronts and their furnishings. When migrating from older source trees, use a fresh extraction. Files for older shells can otherwise survive in world/Buildings. arena.py builds the entrance gallery, concourse, baseline seating and lighting. See tests/Plaza.luau for the shelter and storefront checks. The client scripts WalkRetail, WalkArena and WalkHonors each pause at closed doors. Use the Open prompt when the corresponding report requests it. Run each test separately so other movement commands cannot interrupt it.

The player ZIP contains the playable place and guide. UCF Source 1.31.zip includes all generated Rojo inputs. The original 26 evidence flags remain recorded in flags.txt. See VALIDATION.md for the relationship between the geographic audit and the modeled campus. Estimated commercial interiors have no transactions. Public distribution should retain the attribution and corresponding geographic data.

## 1.1 landscape and exterior pass

podium.py splits Tower III's low retail roof from the residential levels. district.py generates the stadium bowl, arena exterior, Lake Claire elevations, RWC glazing and court markings. landscape.py handles planting, pool outlines and plaza details. Rebuild with build.py before running tour.py. Recreate the offline pages with campus_guide.py, parking_review.py and comparison.py after copying Views from the player archive. Run package.py and shasum -a 256 -c SHA256SUMS-1.31 to check the distribution.

In Studio Play, tests/Streaming.luau records a 30-second sample in LocalPlayer.FrameReport. Run tests/VisitAll.luau as one uninterrupted client command in a fresh Play session. Allow several minutes for all stops. Read the returned result or LocalPlayer.AllTravelReport after the command finishes. Avoid other Studio commands during this test because an inspector can restore the temporary camera mode used for an arrival. The test checks both target direction and return of the player camera.

Run audit_scene.py to compare all generated models to the inventory and check the part dimensions and rotations. review_release.py checks the offline links, image inventory, data exports and release notes. Copy the CSV exports and flags.txt into the version folder before packaging. tests/CollisionSignature.luau produces a load-order-independent regression fingerprint of solid geometry in Studio Edit.

## 1.2 building studies

elevations.py contains the exterior profiles keyed by map identifier. The photo links are in references/studies.json, references/additional.json, references/extra.json and comparison.py. residence.py includes the revised Towers fixtures. library_rooms.py lays out first-floor study rooms using the library axes, with geometry containment checks during generation. tests/Furnishings.luau checks Tower III counts and dimensions in Edit. tests/WalkLibrary.luau is a Play client test for the first-floor study area. Run it alone and read LocalPlayer.LibraryReport.Value. Use the illustrated Compare.html guide in the player archive for the exterior and interior references.

canopy.py adjusts noncolliding crowns against the mapped building outlines when writing Landscape and Promenade. portals.py places decorative doors on exterior models only when an entrance is mapped and sufficient wall width exists. tests/ExteriorStudy.luau checks the door behavior and counts library screens, study chairs and round plates. tests/RouteSignature.luau compares the sequence of tour positions between builds even if the graph node numbers change.
Run coverage.py with the source geometry cache available to regenerate the searchable Coverage.html map.

Use node tests/coverage.js to exercise offline coverage search and zoom after generating Coverage.html. The fixture does not render CSS.

## 1.3 apartment and exterior pass

The model apartments follow the shared Towers 4/2 tour. Run tests/Suites.luau in Studio Edit to check each furniture group. Use tests/WalkTower.luau on a Play client for the room walk. See release/1.31/Sources.md for viewpoint links and limitations.

The 122 original identifiers are in references/baseline13.txt. With UCF Source 1.2.zip alongside the project, run changes13.py to regenerate refinements.csv. The comparison detects changed model files. Evidence labels separately track which studies used photographs.

## 1.11 athletics studies and evidence

The four-level west tower and field details live in district.py. The track grandstand is in site_studies.py. Run tests/Study111.luau in Studio Edit. Run evidence.py after changes13.py to check the evidence list against refinements.csv. Update the matching source group whenever a record changes status.

## 1.12 foliage
Run .venv/bin/python audit_foliage.py for palm segment continuity before terrain fitting. canopy.fit applies sphere meshes to retained decorative foliage so that tree crowns follow the exported dimensions. Check the south side of Garage D and the Tower III courtyard in Studio.

## 1.13 courtyard
Run tests/Court113.luau in Studio Edit to verify the sloped awning seams and counts for the shade assemblies and roof trim.

## 1.14 kitchens
Run tests/Kitchen114.luau in Studio Edit for cabinet counts and burner and basin placement across all twelve apartments.

## 1.15 Greek Park and Towers
Run tests/Greek115.luau in Edit mode for the front elevations and living rooms. Coverage.html includes Google Earth links and candidate road viewpoints for all 122 baseline records. Run evidence.py before coverage.py.

## 1.16 baseball and hotel
The ballpark field and grandstands are in ballpark.py. The low arrival wing belongs to the hotel study in site_studies.py. Run tests/Park116.luau in Studio Edit with tests/Suites.luau and tests/Studio.luau.

## 1.17 transit and fire station
The four transit shelter footprints share a reference study. See transit.py for the covered platforms, seating and fire station. Run tests/Transit117.luau in Edit and tests/BusSeat117.luau in a fresh Play client.

## 1.18 Towers bathrooms and exterior studies
Use tests/Rooms118.luau in Edit for shower dimensions across both wings. The check measures height from the top of each tile floor to the shower rose. See elevations118.py for 139, 8112 and the thermal tank.

## 1.19 Band pavilion and five exterior studies

Run tests/Field119.luau in Edit and tests/BandWalk119.luau on the Play client. See release/1.31/Testing.md for scope.

## 1.20 Closet measurements, desks and parking

Use tests/Fit120.luau and tests/Desk120.luau in Studio Edit to check all 48 closets and desk positions. After generating the scene, run .venv/bin/python tests/parking_angles.py to measure changes between adjacent stall dividers. The report gives the file, bay count, maximum angle in degrees and number above three degrees. See studies120.py for the two entrance studies.

## 1.21 Ara Drive and McCulloch Road

Run tests/Buildings121.luau in Edit and tests/Approach121.luau in Play on the client. Exterior generation is in studies121.py.

## 1.22 Tower III arrival and elevator

arrival122.py supplies the covered walk, door fittings and floor controls. In Studio Edit run tests/Panel122.luau. In Play start at Tower III and run tests/Arrival122.luau on the client. Press E when ready, then read LocalPlayer.ArrivalReport.Value after the door closes. Run tests/Select122.luau and click the 7 button. Click L to return. The older E and Q prompts still travel one floor.

## 1.23 Bedroom A

The bedroom123.py module adds the wall art, trim, switch and headboard textiles. Run tests/Bedroom123.luau in Studio Edit and tests/WalkTower.luau in Play on the client.

## 1.24 Honors Lab lounge

honors_lab124.py builds the Room 233 ceiling, original star field, lettering and furniture details. Use tests/Lab124.luau in Edit and tests/WalkAmenities.luau and tests/Sit124.luau separately in Play.

## 1.25 Tower III shared rooms

shared125.py adds machine details and Room 233 workstation fittings. In Studio Edit run tests/Shared125.luau and tests/Amenities.luau. In Play run tests/WalkAmenities.luau and tests/Laundry125.luau separately. The client reports are RoomReport and Laundry125 under LocalPlayer.

## 1.26 Arboretum greenhouse

greenhouse126.py builds the glasshouse on footprint a2852180376. Run tests/Green126.luau in Edit and tests/WalkGreen126.luau in Play on the client.

## 1.27 Community Farm and Garden

community127.py generates the garden within the mapped boundary and reserves its growing area from woodland sampling. Run tests/Garden127.luau in Edit and tests/WalkGarden127.luau in Play on the client.

## 1.28 Garden propagation bench

Run tests/WalkBench128.luau in Play on the client to walk from the gate to both nursery trays and back. The generator omits dimensions below 0.015 m. Verify the 38 grid bars and compost inserts when changing the bench.

## 1.29 Reflecting Pond, Millican Hall and John C. Hitt Library

The library is split between hitt.py for its shell, hitt_program.py and hitt_spaces.py for the public floors, and library_rooms.py for furniture. HittGuide.luau resolves the floor and room from the player's position. The library and pond have terrain cutouts. Build the geometry before regenerating tour.py. See references/commons.json for references, viewpoints and limitations.

reflecting.py, millican.py and forecourt.py share a metric site frame. ReflectingPool.luau initializes the water during Play. florida.py exports the tree descriptions. Botany.luau, LeafAtlas.luau and Finishes.luau generate optional runtime detail on the client with a native fallback. No textures are uploaded. Local generated content should be retested under real experience permissions and on each target platform.

On a fresh local place, run tests/HittCheck.luau and tests/Grade.luau in Edit. In Play on the client, run tests/Traverse.luau and watch LocalPlayer.WalkReport.Value for leg 14. Run tests/PondWalk.luau, tests/WalkLibrary.luau and tests/WalkHitt.luau one at a time. Use tests/LibraryReport.luau to read the latter two results. Check for both Seated and Standing. Test common viewpoints with tests/CommonViews.luau and tests/CampusProfile.luau. The preview scripts are for disposable Edit copies only. Build the distributed file from the original Rojo project.

## 1.30 Knights Plaza, Memory Mall and Addition Financial Arena

The release archive contains the complete place for this revision. In the original workspace, `previews/UCF-Campus-Latest.rbxl` points to the most recent tested campus copy. Use the versioned place to reproduce a review. Keep personal changes in a separate Save As copy. Never rebuild from a scratch copy modified by the Studio preview scripts.

- `memory_mall.py`, `knights_plaza.py`, `plaza_landscape.py` and the arena modules use metres. The footprints, registration checks, capacities, visual observations and estimated features appear in `references/memory-mall.json`, `references/knights-plaza.json` and `references/arena.json`.
- Build geometry and routes as above. Local material modules under `src/SurfaceMaps` are included. To change those samples, see `surface_maps.py`, `maple_finish.py` and `references/ground-materials.json`. The material scripts need the zstd command line utility. The shared place does not need these build tools.
- Edit checks include `ArenaCheck`, `ArenaViews`, `Plaza` and `MallCheck`. In Play use `VisitAll`, `Traverse`, `WalkMall`, `WalkPlaza` and `WalkArena` one at a time on the client. For the arena, follow the key requests in ArenaReport. Verify the seat and the return to standing. `ArenaProfile` measures the current client and `PlazaJets` checks the server.
- A single prompt follows the nearest eligible arena seat. The server verifies proximity and the selected seat before sitting. On desktop, hold E briefly to sit and press Space to get up. See the testing notes in the release folder for obstructions behind the hoops, rendering samples and remaining limitations.
