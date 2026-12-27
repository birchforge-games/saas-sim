"""Writes index.html and the three direction pages into the parent folder. Run:  python pages.py"""
import os
from lib import OUT

DIRS = [
    dict(
        key="cutaway", letter="A", name="The Cutaway",
        one="A bright dollhouse office you look down into. Every number is something in the room.",
        pitch="The company is a toy: one cheerful, chunky cutaway room with a corner for each team, drawn in thick outlines and flat colour. "
              "Everything the dashboard says today is an object in the room: cash is the water cooler, the quarter is the wall calendar, the Series A gate is a door with four lights. "
              "It is the toy-box look of the job-simulator genre played straight: a very serious business, rendered as a very cheerful toy.",
        camera="Fixed, looking down into the room. Point and drag; no walking.",
        verb="Drag a coffee to a team. In the call, slide a prop under the camera.",
        html="Medium. An inline SVG scene drawn from game state, pointer-event dragging. Roughly 600 to 900 lines in index.html.",
        engine="Walking around, a free camera, real 3D lighting and physics.",
        palette=[("#BFE0D6", "Mint wall"), ("#EBD3A8", "Plywood floor"), ("#22304A", "Ink outline"), ("#3D7DD8", "Product"), ("#F0553A", "Sales"), ("#2BB58A", "Customer Success"), ("#F2B01E", "Ops")],
        type_css="font-family:'Trebuchet MS','Segoe UI',Verdana,sans-serif;background:#E4EDF1;color:#22304A",
        type_big="Run the quarter", type_small="Rounded, bold sans in sentence case. Big friendly numbers: $1,420,000.",
        type_note="Mockups use system fonts. The build would embed one rounded display face in the file.",
        office="One room at Seed (a garage with good lighting). Product is a workbench under the roadmap whiteboard, with a pile of boxes and cable that grows with tech debt. "
               "Sales is a row of desks with a bell and a funnel poster. Customer Success is the helpdesk with headsets and a plant that stands in for NPS. Ops is the coffee machine, the filing cabinet and one tidy desk. "
               "People at a station show its level. A team that got no coffee last quarter dims.",
        numbers="The room carries the feel; a clipboard and a gate card at the side keep the exact figures. Cash is the water level in the cooler, with the 3 and 6 month marks from today's cash tank. "
                "The four gate bars are four lights over the Series A door and a checklist beside it. The board hangs framed on the wall and its expression follows investor confidence.",
        firedrill="Something happens in the room: the phone at the helpdesk rings red, smoke comes from under the Product bench, a board member appears at the door. The view pushes in to that station and the choices are the things on it.",
        minigame="A close-up at the Customer Success desk. The customer is on the monitor and the tells are things you can see (a visor, a spreadsheet with your invoice on row 14). "
                 "Four props sit on the desk: the sorry card, a calendar page with a date, a coupon, a rubber chicken. You answer by sliding one under the camera. A prop used twice comes back creased.",
    ),
    dict(
        key="desk", letter="B", name="The Founder's Desk",
        one="First person, lamp-lit, late. The company is what is on your desk and pinned to your wall.",
        pitch="You never leave your chair. It is late, the lamp is on, and the whole company is within arm's reach: a jar of coins, a candle, four letter trays, a phone that rings at bad moments. "
              "This is the closest of the three to what the hands do in a job simulator (pick up, stamp, tear off, drop in), and it has the smallest world. The humour is in analog, slightly sad objects taken seriously.",
        camera="First person, seated. Nothing moves but your hands.",
        verb="Drop a brass token in a tray, tear off the calendar page. In the call, ink a stamp and press it.",
        html="Lowest. One static scene with draggable objects in SVG and CSS. Roughly 400 to 700 lines in index.html.",
        engine="A real 3D desk with physics. It never becomes the walkable office.",
        palette=[("#3A302D", "Wall"), ("#7A5236", "Walnut desk"), ("#F3EAD3", "Paper"), ("#2F5D4E", "Felt"), ("#D4AF37", "Brass"), ("#B5332B", "Stamp red")],
        type_css="font-family:Georgia,'Times New Roman',serif;background:#F3EAD3;color:#2A2420",
        type_big="TERM SHEET", type_small="Serif for printed things, typewriter for numbers, handwriting for notes to self.",
        type_note="Three voices: what the world printed, what the machine printed, what you scribbled.",
        office="There is no office. The four teams are four letter trays at the front of the desk; brass tokens in a tray are its level, and a tray you skip gathers dust. "
               "It gives the least sense of place of the three, and the idea of offices that grow with each round has nowhere to go but a bigger desk.",
        numbers="Cash is a jar of coins with the 3 and 6 month lines on the glass. Runway is a candle, because it burns. The gate is a term sheet with four checkboxes pinned to the corkboard. "
                "The P&L is the tape from an adding machine. The quarter is a tear-off calendar, and tearing the page runs the quarter. A card on the board states the odds.",
        firedrill="The phone rings and its light goes red. Other events arrive the way bad news does at a desk: a slip under the door, a fax, a knock.",
        minigame="The phone prints each complaint as a slip of paper and a needle shows the customer's patience. You answer by choosing one of four rubber stamps (SORRY, WE PROMISE, 10% OFF, HA HA), inking it and pressing it on the slip. "
                 "A stamp used twice prints fainter. Discount ink costs $5K a press.",
    ),
    dict(
        key="nightshift", letter="C", name="Night Shift",
        one="The office after hours, top down, in chunky pixels. You walk the founder from room to room.",
        pitch="A small pixel office seen from above, lit by monitors. You walk the founder between four rooms with a coffee in hand, so making a decision is going somewhere. "
              "It is the literal version of the walkable office at 2D cost. The humour is arcade seriousness: the board is three silhouettes with glowing eyes behind a locked door.",
        camera="Top down. You walk with the keyboard, or a thumb stick on a phone.",
        verb="Walk a coffee into a room. In the call, fetch each answer from the team that owns it and carry it to the phone.",
        html="Highest. A canvas game loop, a tile map, collision, sprites, touch controls. Roughly 1,000 to 1,500 lines and the most art.",
        engine="Nothing; it is a 2D game in its own right, not a step toward 3D.",
        palette=[("#0B0F1E", "Night"), ("#2B345C", "Wall"), ("#4FE3E1", "Product"), ("#FF4F9A", "Sales"), ("#6BE675", "Customer Success"), ("#FFC857", "Ops and the board")],
        type_css="font-family:Consolas,'Lucida Console','Courier New',monospace;background:#0B0F1E;color:#E8ECFF;font-weight:700;letter-spacing:1px",
        type_big="QUARTER 2 OF 6", type_small="CAPITALS IN A FIXED-WIDTH FACE. NUMBERS AS SEGMENTED BARS.",
        type_note="Mockups use a system monospace. The build would embed a small pixel face.",
        office="Four rooms off a hallway, with the board room locked at the top and the kitchen at the bottom. People at desks show a room's level. A room that got nothing last quarter loses its lights. "
               "Bugs crawl the Product floor as tech debt climbs.",
        numbers="A panel at the side with segmented bars: cash as a battery with the 3 and 6 month marks, runway, ARR against the gate. The four gate bars are four lamps beside the board room door, red or green.",
        firedrill="A phone rings or a light flashes in one of the rooms, and the hallway text says what is happening. You walk there, or you don't.",
        minigame="The customer is on the speakerphone in the hallway. Each answer lives with a team: the sorry basket in Customer Success, the roadmap in Product, the coupon book in the Ops safe, the joke book in Sales. "
                 "You fetch one and carry it to the phone, three times. Hold music plays; there is no time limit. A stronger team keeps its answer nearer its door.",
    ),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="claude:search" content="%s">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
"""
FOOT = """</main>
</body>
</html>
"""


def fig(src, cap):
    return '<figure><a href="%s"><img src="%s" alt="%s" width="1280" height="800"></a><figcaption>%s</figcaption></figure>' % (src, src, cap, cap)


def write(name, s):
    p = os.path.normpath(os.path.join(OUT, name))
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    print("wrote", p)


def direction_page(d):
    h = HEAD % ("SaaS Sim art direction %s: %s" % (d["letter"], d["name"]),
                "One of three draft art directions for the browser game SaaS Sim: %s Shows a mockup of the main play screen and of the customer call as a hands-on minigame, with palette, type and cost notes." % d["one"])
    h += '<header><p class="kicker">SaaS Sim · art direction %s of 3 · draft, 2026-12-26</p><h1>%s</h1><p class="lede">%s</p>' % (d["letter"], d["name"], d["pitch"])
    h += '<nav><a href="index.html">All three side by side</a>' + "".join('<a href="%s.html">%s: %s</a>' % (o["key"], o["letter"], o["name"]) for o in DIRS if o is not d) + "</nav></header>\n"
    h += "<section><h2>The main play screen</h2>%s</section>\n" % fig(d["key"] + "-main.svg", "%s: the main play screen during allocation. Numbers are examples." % d["name"])
    h += "<section><h2>The customer call, played with your hands</h2>%s<p>%s</p><p class=\"note\">The rules underneath are today's: four answers, three exchanges, the same scoring table and the same three outcomes. Only how you answer changes.</p></section>\n" % (
        fig(d["key"] + "-call.svg", "%s: the persuasion call (Read the room) as a hands-on minigame." % d["name"]), d["minigame"])
    h += '<section><h2>Palette and type</h2><div class="swatches">' + "".join('<div class="sw"><i style="background:%s"></i>%s<br>%s</div>' % (c, n, c) for c, n in d["palette"]) + "</div>"
    h += '<div class="type" style="%s"><span style="font-size:30px">%s</span><span>%s</span></div><p>%s</p></section>\n' % (d["type_css"], d["type_big"], d["type_small"], d["type_note"])
    h += '<section><h2>How it works</h2><div class="two">'
    for t, k in (("The office and the four teams", "office"), ("The numbers", "numbers"), ("A firedrill", "firedrill")):
        h += '<div class="card"><h3>%s</h3><p>%s</p></div>' % (t, d[k])
    h += '<div class="card"><h3>What it costs</h3><dl><dt>Camera</dt><dd>%s</dd><dt>In today\'s HTML game</dt><dd>%s</dd><dt>Needs an engine for</dt><dd>%s</dd></dl></div>' % (d["camera"], d["html"], d["engine"])
    h += "</div></section>\n"
    write(d["key"] + ".html", h + FOOT)


def index_page():
    h = HEAD % ("SaaS Sim art directions",
                "Three draft art directions for SaaS Sim, a browser game about taking a startup from Seed to Series A, shown side by side: an isometric dollhouse office, a first-person founder's desk and a top-down pixel office. "
                "Each has a mockup of the main play screen and of the customer call as a hands-on minigame, with a comparison of cost and a recommendation.")
    h += ('<header><p class="kicker">SaaS Sim · art direction session · drafts for Brandon, 2026-12-26</p><h1>Three ways the game could look</h1>'
          '<p class="lede">The game today is a dark dashboard of panels and numbers. These are three drafts of a game you are inside instead, in the tongue-in-cheek tone, with the job-simulator genre as the baseline. '
          'Each shows the main play screen and the customer call played with your hands instead of four buttons. Nothing here is in the game yet.</p>'
          '<p>The full write-up, with the questions to answer, is <code>docs/plans/2026-12-26-art-direction.md</code> in the repo.</p></header>\n')
    h += '<section><h2>Side by side</h2><div class="three">'
    for d in DIRS:
        pick = d["key"] == "cutaway"
        h += '<div class="card%s" id="%s">' % (" pick" if pick else "", d["key"])
        if pick:
            h += '<span class="badge">Recommended</span>'
        h += '<p class="kicker">Direction %s</p><h3>%s</h3><p>%s</p>' % (d["letter"], d["name"], d["one"])
        h += fig(d["key"] + "-main.svg", "Main play screen")
        h += fig(d["key"] + "-call.svg", "The customer call as a hands-on minigame")
        h += '<dl><dt>Camera</dt><dd>%s</dd><dt>Your hands</dt><dd>%s</dd><dt>In HTML today</dt><dd>%s</dd><dt>Needs an engine for</dt><dd>%s</dd></dl>' % (d["camera"], d["verb"], d["html"], d["engine"])
        h += '<p><a href="%s.html">Open the full page for %s</a></p></div>' % (d["key"], d["name"])
    h += "</div><p>Select a picture to open it at full size.</p></section>\n"

    h += ('<section><h2>Recommendation</h2><p><strong>The Cutaway for the place, with close-up minigames you play with your hands.</strong> '
          'It fixes the screen players spend most of the game on, it shows progress without a number (the room fills up, and winning Series A can mean moving out of the garage), '
          'it keeps the exact figures one glance away, and it is the look that survives whichever engine is chosen later. The Founder\'s Desk has the best hands and the least place; its stamps are worth stealing for a later minigame. '
          'Night Shift is the only one where you walk, and it costs the most and adds the most time to a 20 to 30 minute game.</p>'
          '<h3>The first slice to build</h3><ol><li>Replace the Company Vitals panel with the cutaway room, drawn from the game\'s state: people at a station for its level, the water cooler for cash, the calendar for the quarter, four door lights for the gate.</li>'
          '<li>Allocate by dragging three coffees onto teams. The plus and minus buttons stay for keyboard and phone.</li>'
          '<li>Interface only: no formula, constant or outcome changes, and the balance harness must print the same numbers.</li></ol></section>\n')

    h += '<section><h2>Compared</h2><div class="tablewrap"><table><thead><tr><th></th>' + "".join("<th>%s: %s</th>" % (d["letter"], d["name"]) for d in DIRS) + "</tr></thead><tbody>"
    rows = [("Sense of place", ["Strong: one room, four corners", "Weak: a desk", "Strongest: you walk it"]),
            ("Hands-on feel", ["Good: drag things onto things", "Best: stamp, tear, drop", "Different: your feet, not your hands"]),
            ("Visible progress", ["The room fills up; a bigger office each round", "Trays fill, the jar empties", "Rooms fill, lights come on"]),
            ("Numbers stay readable", ["Yes: a clipboard beside the room", "Mostly: spread across objects", "Yes: a side panel"]),
            ("Works on a phone", ["Yes, with care", "Yes", "Hardest: needs a thumb stick"]),
            ("Time added to a game", ["Little", "Little", "Most: walking every quarter"]),
            ("Cost in the HTML game", ["Medium", "Lowest", "Highest"]),
            ("Carries to an engine", ["Yes, as a fixed-camera 3D diorama", "Yes, as a first-person desk", "It is its own 2D end state"])]
    for a, cells in rows:
        h += "<tr><th>%s</th>%s</tr>" % (a, "".join("<td>%s</td>" % c for c in cells))
    h += "</tbody></table></div></section>\n"

    for d in DIRS:
        h += '<section><p class="kicker">Direction %s</p><h2>%s</h2><p>%s</p>%s%s<p><strong>The call:</strong> %s</p></section>\n' % (
            d["letter"], d["name"], d["pitch"], fig(d["key"] + "-main.svg", "%s: main play screen. Numbers are examples." % d["name"]),
            fig(d["key"] + "-call.svg", "%s: the customer call as a hands-on minigame." % d["name"]), d["minigame"])

    h += ('<section><h2>Questions for Brandon</h2><ol>'
          '<li>Which direction: A, B, C, or a mix? Recommended: A, with close-up minigames.</li>'
          '<li>Is looking into the office enough for now, or is walking around it essential? Recommended: look in now; decide walking with the engine.</li>'
          '<li>Should skill with your hands change a minigame\'s result, or only what you choose? Recommended: only the choice, for the call.</li>'
          '<li>Do the three points become three coffees? Recommended: yes.</li>'
          '<li>People in the office: anonymous figures, or named staff? Recommended: anonymous for now.</li>'
          '<li>Build order: the office and drag allocation first, then the call? Recommended: yes.</li>'
          '<li>Does the cold-player playtest run before or after the first slice? Recommended: after.</li>'
          '</ol><p>All art, names and characters here are original. The mockups are drawn by small Python scripts in <code>src/</code>.</p></section>\n')
    write("index.html", h + FOOT)


for d in DIRS:
    direction_page(d)
index_page()
