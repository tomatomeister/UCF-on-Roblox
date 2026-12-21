"""Build the standalone orientation companion from packaged stop data and Studio captures."""
from pathlib import Path
import csv,html
folder=Path('release/1.31')
esc=html.escape
rows=list(csv.reader(open('walk.csv')))[1:]
notes=[
'Try the 4/2 apartment on Floor 2. Find Room 233 across from the north model. Laundry is near the south end.',
'Walk the storefront arcade on your way to the arena.',
'Go through the entrance facing the plaza to see the court.',
'Look across the stadium exterior. The walk continues back toward Memory Mall.',
'Follow the lawn south to the academic buildings.',
'Step inside the sample classroom.',
'Explore the atrium and lab area.',
'Use the west entrance. Cross the lobby, then turn right toward the garden door for the pond.',
'Take the lift to explore the gathering spaces above the food court.',
'Enter on floor 2. Take the north lift to the gallery and reading room on 4.',
'Follow the fountain walk around the east rim toward Millican Hall.',
'Visit the administration building on the far side of the pond.',
'Finish the tour at the gym. Use Map to return to any stop.']
assert len(rows)+1==len(notes)
page=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Campus Explorer • A first walk at UCF</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f9f7f0;color:#183733;font:17px/1.54 system-ui,sans-serif}
main,header,footer{max-width:1080px;margin:auto;padding:24px clamp(15px,4vw,56px)}
header{padding-top:56px}h1,h2,h3,p{margin:0 0 .5em}h1{font:normal clamp(38px,6vw,76px)/1.1 Georgia,serif;letter-spacing:-.035em}
h2{font:normal 36px/1.2 Georgia,serif;margin-top:1em}h3{font-size:19px;line-height:1.3}p{max-width:68ch}
small,b{font-size:13px;letter-spacing:.055em}a{color:inherit;text-underline-offset:4px}nav{display:flex;gap:1em;flex-wrap:wrap;margin-top:22px;font-weight:600}
figure{margin:0}img{width:100%;height:auto;aspect-ratio:16/9;display:block;object-fit:cover;border-radius:10px}
figcaption{font-size:15px;padding:8px 0 16px}.gallery{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.hero{background:#153632;color:#fffdf4;padding:22px;border-radius:16px}.hero b{color:#ffd371}
article{display:grid;grid-template-columns:54px 1fr 172px;border-top:1px solid #c3cec2;gap:14px;padding:19px 0;break-inside:avoid}
aside{background:#f3cb69;color:#153632;border-radius:50%;height:42px;width:42px;text-align:center;line-height:42px;font-weight:700}
footer{font-size:14px;padding-bottom:50px}article small{font-variant-numeric:tabular-nums}
@media(max-width:660px){.gallery{display:block}article{grid-template-columns:42px 1fr}article small{grid-column:2}header{padding-top:27px}}
@media print{nav{display:none}figure{break-inside:avoid}body{font-size:12px}.hero{color:inherit;background:none}}
</style>
<header id="top"><b>UCF CAMPUS EXPLORER &nbsp; / &nbsp; UNOFFICIAL &nbsp; • &nbsp; 1.31</b>
<h1>Your first walk at UCF</h1><p>Open <strong>UCF-Explorer-1.31.rbxl</strong> in Roblox Studio and press Play. Start in the Tower III courtyard. For a six-minute introduction, walk to Knights Plaza and the arena.</p>
<nav><a href="#tower">Tower III</a><a href="#plaza">Plaza and arena</a><a href="#memory">Memory Mall</a><a href="#library">Library and pond</a><a href="#walk">Walking tour</a><a href="Parking.html">Parking plans</a><a href="Coverage.html">Building coverage</a><a href="https://map.ucf.edu/">Official map ↗</a></nav></header><main>
<div class="hero"><img src="Views/Entry.jpg" alt="Tower III courtyard in Roblox, facing the entrance between two residential wings"><br><b>FIRST STEPS</b><p>Walk to the glass doors and use Open. Click or tap 2 on the wall panel left of the elevator. The current floor is gold. L returns to the lobby. On a keyboard hold E for up or Q for down. Choose 1st view inside the apartment. Switch back with 3rd view in the hall.</p></div>
<h2 id="tower">Inside Tower III</h2><p>Look for the 4 / 2 signs. The two model apartments show how four bedrooms share two baths. Furniture and room locations are illustrative.</p><div class="gallery">''']
for name,caption in [('Lobby','Lobby · Find the elevator at the back.'),('Hall','Upper hall · Follow the apartment signs.'),('Kitchen','Kitchen · Find the double sink and range.'),('Living','Living area · Face the courtyard windows.'),('Bedroom','Bedroom · Look through to the vanity.'),('Vanity','Shared bath · Find the separate vanity.')]:
 page.append(f'<figure><a href="Views/{name}.jpg"><img loading="lazy" src="Views/{name}.jpg" alt="{caption}"></a><figcaption>{caption}</figcaption></figure>')
page.append('''</div><h2>East Plaza Drive</h2><p>Search for East Plaza on the map to visit the bookstore or Burger U. The doors face the street. Both interiors are separate from the residence. You can walk the arcades on the other side of the arena at stop 2.</p>
<div class="gallery"><figure><img loading="lazy" src="Views/EastRetail.jpg" alt="Street view of the bookstore"><figcaption>Tower III · East Plaza storefronts</figcaption></figure><figure><img loading="lazy" src="Views/Dining.jpg" alt="East Plaza Drive outside Burger U"><figcaption>Burger U · Dining entrance</figcaption></figure><figure><img loading="lazy" src="Views/Books.jpg" alt="Interior of the bookstore"><figcaption>Bookstore · Displays and checkout</figcaption></figure></div>
<h2 id="plaza">From Knights Plaza to the court</h2>
<p>Stop 3 faces the arena. Follow the rows of palms toward the canopy. Open one of the glass doors and pass between the two elevators to find the court. Take the stairs or an elevator to the upper concourse. The west tunnels lead to the seating aisles.</p>
<div class="gallery">
<figure><img loading="lazy" src="Views/Plaza.jpg" alt="Open plaza flanked by palms and a lawn with shade sails"><figcaption>Knights Plaza · Arena approach</figcaption></figure>
<figure><img loading="lazy" src="Views/KnightsJet.jpg" alt="Low fountain between palms"><figcaption>Plaza · One of six fountains</figcaption></figure>
<figure><img loading="lazy" src="Views/ArenaLobby.jpg" alt="Lobby doors, pillars and stairs"><figcaption>Entrance · Walk toward the middle</figcaption></figure>
<figure><img loading="lazy" src="Views/ArenaBasketball.jpg" alt="Arena basketball court with center display"><figcaption>Court · View from the floor</figcaption></figure>
<figure><img loading="lazy" src="Views/ArenaBowl.jpg" alt="Rows of arena seating overlooking the court"><figcaption>Upper level · Find the nearest aisle</figcaption></figure>
<figure><img loading="lazy" src="Views/ArenaCounter.jpg" alt="Food counters in the concourse"><figcaption>Concourse · Concession stands</figcaption></figure>
</div>
<p>Stop next to a seat. Hold <strong>E</strong> briefly when <strong>Sit</strong> appears. Press <strong>Space</strong> to stand. Return to the upper walkway and follow the lobby signs. Use <strong>Q</strong> on a lift to get back to the entrance level. The venue uses an illustrative basketball configuration. Concessions and displays are scenery.</p>
<h2 id="memory">The north–south walk</h2>
<p>Cross Gemini Boulevard at one of the marked crossings, then follow either side of Memory Mall. Look for the compass patterns where the walks meet and the flag at the southern end. Search for <strong>Veterans</strong> to visit the memorial directly.</p>
<div class="gallery">
<figure><img loading="lazy" src="Views/MallView.jpg" alt="Open lawn between two lines of trees"><figcaption>Memory Mall · View toward the arena</figcaption></figure>
<figure><img loading="lazy" src="Views/MallCompass.jpg" alt="Compass set into the paved walk"><figcaption>Pedestrian junction · Compass pattern</figcaption></figure>
<figure><img loading="lazy" src="Views/MallMemorial.jpg" alt="Memorial circle at the south end of Memory Mall"><figcaption>Veterans Commemorative Site · Approach</figcaption></figure>
<figure><img loading="lazy" src="Views/MallFlag.jpg" alt="US flag above Memory Mall in Roblox"><figcaption>Memorial · The flag moves in Play</figcaption></figure>
</div>
<h2>Through Honors to the garden</h2><p>Choose stop 8 on the map and select Visit now. Enter from the west, walk through the lobby and turn right for the garden. Follow the pebble strip toward the koi pond.</p>
<div class="gallery"><figure><img loading="lazy" src="Views/Front.jpg" alt="West approach to Burnett Honors College"><figcaption>Main entrance · West approach</figcaption></figure><figure><img loading="lazy" src="Views/Pond.jpg" alt="Koi pond and stone border in the meditation garden"><figcaption>Meditation Garden · Pond</figcaption></figure></div><p><a href="Compare.html">Compare {gallery_size} Studio views with campus references</a></p>
<h2 id="library">Through the library to the fountain</h2>
<p>Stop 10 takes you to John C. Hitt Library. Both entrances open onto floor 2. Enter from the Student Union side and follow signs for the north lifts. Head down to floor 1 to see group study rooms and the general collection.</p>
<div class="gallery">
<figure><img loading="lazy" src="Views/StudyRoom.jpg" alt="Table, board and screen behind a glass wall"><figcaption>Group study · Floor 1</figcaption></figure>
<figure><img loading="lazy" src="Views/Stacks.jpg" alt="Aisles of library shelving"><figcaption>General collection · Floor 1</figcaption></figure>
</div>
<p>Take the north lift to 4. Walk through the gallery to enter reading room 405. Try a seat at one of the long tables. On a keyboard, use Space to stand. Return to 2 for the circulation desk and the center aisle to the south lifts. These serve Study Commons 360, silent study 450 and the quiet west wing on 5.</p>
<div class="gallery">
<figure><a href="Views/Room405.jpg"><img loading="lazy" src="Views/Room405.jpg" alt="Tables inside the large reading room"></a><figcaption>Reading room 405 · Floor 4</figcaption></figure>
<figure><a href="Views/Solarium.jpg"><img loading="lazy" src="Views/Solarium.jpg" alt="Glass walls of the Solarium"></a><figcaption>Solarium 402 · Floor 4</figcaption></figure>
</div>
<p>Leave through the south doors near the café on 2. Walk past the planted island toward the fountain. Turn left at the water to follow the eastern edge to Millican Hall.</p>
<div class="gallery">
<figure><a href="Views/Courtyard.jpg"><img loading="lazy" src="Views/Courtyard.jpg" alt="Planting island beside the library entrance"></a><figcaption>Library forecourt · South entrance</figcaption></figure>
<figure><a href="Views/Fountain.jpg"><img loading="lazy" src="Views/Fountain.jpg" alt="Reflecting Pond and Millican Hall seen from the fountain path"></a><figcaption>Reflecting Pond · Facing Millican</figcaption></figure>
</div>
<h2 id="walk">The 13-stop walk</h2><p>About 4.74 km and 56 minutes at walking speed, plus time indoors. Each distance starts at the previous stop. Select Start tour outside, follow the gold line and choose Next stop to continue. Visit skips the walk.</p>''')
for i,note in enumerate(notes):
 name=rows[i-1][1] if i else rows[0][0]
 data=f'{float(rows[i-1][2]):,.0f} m &nbsp; • &nbsp; {rows[i-1][3]} min' if i else 'Start here'
 page.append(f'<article><aside>{i+1}</aside><div><h3>{esc(name)}</h3>{esc(note)}</div><small>{data}</small></article>')
page.append('''<a href="#top">Back to start ↑</a></main><footer>This independent recreation includes estimated entrances, furnishings and routes. Follow university signs on campus. Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. See Sources.md for data attribution and limitations.</footer></html>''')
gallery_size=len(list((folder/'Views').glob('*.jpg')))
(folder/'Explore.html').write_text(''.join(page).replace('{gallery_size}',str(gallery_size)))
