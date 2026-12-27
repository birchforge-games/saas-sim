"""Direction C, "Night Shift": a top-down pixel office you walk around. Writes nightshift-main.svg and nightshift-call.svg."""
from lib import Svg

MONO = "Consolas,'Lucida Console','Courier New',monospace"
BG = "#0B0F1E"
WALLC, WALL_HI = "#2B345C", "#4A56A0"
CYAN, MAGENTA, GREEN, AMBER, RED = "#4FE3E1", "#FF4F9A", "#6BE675", "#FFC857", "#FF5A5A"
WHITE, DIM = "#E8ECFF", "#7C86B8"
PANEL, PANEL_B = "#11162B", "#3C4880"
T = 32
MX, MY = 40, 96
W, H = 1280, 800

GRID = [
    "##########################",
    "#PPPPPPPPP#BBBB#SSSSSSSSS#",
    "#PPPPPPPPP#BBBB#SSSSSSSSS#",
    "#PPPPPPPPP#BBBB#SSSSSSSSS#",
    "#PPPPPPPPP#BBBB#SSSSSSSSS#",
    "#PPPPPPPPP#BBBB#SSSSSSSSS#",
    "####pp######==######ss####",
    "#........................#",
    "#........................#",
    "#........................#",
    "####cc######kk######oo####",
    "#CCCCCCCCC#KKKK#OOOOOOOOO#",
    "#CCCCCCCCC#KKKK#OOOOOOOOO#",
    "#CCCCCCCCC#KKKK#OOOOOOOOO#",
    "#CCCCCCCCC#KKKK#OOOOOOOOO#",
    "#CCCCCCCCC#KKKK#OOOOOOOOO#",
    "##########################",
]
FLOORS = {"P": ("#13263F", "#172D4A"), "S": ("#2B1832", "#331D3B"), "C": ("#122B20", "#163326"), "O": ("#1F1B10", "#231F13"),
          "B": ("#1B1B2D", "#202036"), "K": ("#1A2034", "#1F263D"), ".": ("#171C33", "#1B213B")}
DOORS = {"p": CYAN, "s": MAGENTA, "c": GREEN, "o": AMBER, "k": DIM}

PERSON = ["..HHHH..", ".HHHHHH.", ".HSSSSH.", ".SESSES.", ".SSSSSS.", "..BBBB..", ".BBBBBB.", "BBBBBBBB", "S.BBBB.S", "..BBBB..", "..L..L..", "..L..L.."]
BUG = ["R..R", ".RR.", "RRRR", ".RR.", "R..R"]
FACE = ["....GGGG....", "..GGGGGGGG..", ".GGGGGGGGGG.", "VVVVVVVVVVVV", ".SSSSSSSSSS.", ".SWWSSSSWWS.", ".SWESSSSEWS.", ".SSSSSSSSSS.",
        ".SSSMMMMSSS.", "..SSSSSSSS..", ".BBBBRRBBBB.", "BBBBBRRBBBBB"]


def tx(x):
    return MX + x * T


def ty(y):
    return MY + y * T


def sprite(s, rows, x, y, pal, px=4):
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            ch = row[i]
            k = i
            while k < len(row) and row[k] == ch:
                k += 1
            if ch != ".":
                s.rect(x + i * px, y + j * px, (k - i) * px, px, pal[ch])
            i = k


def person(s, x, y, body, hair="#2A1E16", skin="#F0C39A"):
    sprite(s, PERSON, tx(x), ty(y) - 16, {"H": hair, "S": skin, "E": "#101010", "B": body, "L": "#1A1F3A"})


def desk(s, x, y, glow, w=2):
    s.rect(tx(x), ty(y) + 8, w * T, 24, "#6B5238")
    s.rect(tx(x), ty(y) + 24, w * T, 8, "#4A3826")
    s.rect(tx(x) + 20, ty(y), 24, 16, "#0A0E1A")
    s.rect(tx(x) + 24, ty(y) + 4, 16, 8, glow)


def panel(s, x, y, w, h, border=PANEL_B, fill=PANEL):
    s.rect(x, y, w, h, border)
    s.rect(x + 4, y + 4, w - 8, h - 8, fill)


def cup(s, x, y, on=True):
    c = WHITE if on else "#3A4268"
    s.rect(x, y + 4, 20, 20, c)
    s.rect(x + 20, y + 8, 8, 4, c)
    s.rect(x + 24, y + 12, 4, 8, c)
    s.rect(x + 20, y + 16, 8, 4, c)
    s.rect(x + 4, y + 8, 12, 4, "#7A4A28" if on else "#2A3050")


def t(s, x, y, txt, size=14, c=WHITE, anchor="start"):
    s.text(x, y, txt, size, c, anchor, "700", ls=1)


def office(s, dim_ops=True):
    s.rect(0, 0, W, H, BG)
    for j, row in enumerate(GRID):
        for i, ch in enumerate(row):
            x, y = tx(i), ty(j)
            if ch == "#":
                s.rect(x, y, T, T, WALLC)
                s.rect(x, y, T, 8, WALL_HI)
            elif ch == "=":
                s.rect(x, y, T, T, "#5A4A1E")
                s.rect(x, y, T, 8, AMBER)
                for k in range(0, T, 16):
                    s.rect(x + k, y + 12, 8, 16, "#3A3013")
            else:
                key = ch if ch in FLOORS else "."
                a, b = FLOORS[key]
                s.rect(x, y, T, T, a if (i + j) % 2 == 0 else b)
                if ch in DOORS:
                    s.rect(x, y + 12, T, 8, DOORS[ch])

    # signs on the walls
    t(s, tx(5.5), ty(0) + 23, "PRODUCT  LV2", 15, CYAN, "middle")
    t(s, tx(13), ty(0) + 23, "THE BOARD", 15, AMBER, "middle")
    t(s, tx(20.5), ty(0) + 23, "SALES & MKTG  LV3", 15, MAGENTA, "middle")
    t(s, tx(5.5), ty(16) + 23, "CUSTOMER SUCCESS  LV2", 15, GREEN, "middle")
    t(s, tx(13), ty(16) + 23, "KITCHEN", 15, DIM, "middle")
    t(s, tx(20.5), ty(16) + 23, "OPS  LV1", 15, AMBER, "middle")

    # Product: two desks, two people, a server rack, two bugs (tech debt 20)
    desk(s, 2, 2, CYAN)
    desk(s, 6, 2, CYAN)
    person(s, 2.5, 3.2, CYAN)
    person(s, 6.5, 3.2, CYAN, "#C9A227", "#C68E5E")
    s.rect(tx(9) - 4, ty(1), 28, 56, "#0A0E1A")
    for k in range(5):
        s.rect(tx(9), ty(1) + 6 + k * 10, 8, 4, GREEN if k % 2 else CYAN)
        s.rect(tx(9) + 12, ty(1) + 6 + k * 10, 8, 4, "#2B345C")
    sprite(s, BUG, tx(4.4), ty(5.1), {"R": RED})
    sprite(s, BUG, tx(7.8), ty(4.4), {"R": RED})
    t(s, tx(5.2), ty(5.8), "TECH DEBT 20", 11, RED)
    # Sales: three desks, three people, a gong
    for x in (16.5, 19, 21.5):
        desk(s, x, 2, MAGENTA)
    person(s, 17, 3.2, MAGENTA, "#5A2E1A", "#C68E5E")
    person(s, 19.5, 3.2, MAGENTA)
    person(s, 22, 3.2, MAGENTA, "#D8D2C2", "#F0C39A")
    s.rect(tx(23.5) - 4, ty(4.5), 4, 44, "#6B5238")
    s.rect(tx(24) + 12, ty(4.5), 4, 44, "#6B5238")
    s.rect(tx(23.5) - 4, ty(4.5), 36, 4, "#6B5238")
    s.rect(tx(23.5) + 2, ty(4.5) + 8, 24, 24, AMBER)
    s.rect(tx(23.5) + 10, ty(4.5) + 16, 8, 8, "#B8862B")
    # Customer Success: two desks, two people, a couch, the NPS plant
    desk(s, 2, 12, GREEN)
    desk(s, 5.5, 12, GREEN)
    person(s, 2.5, 13.2, GREEN, "#101010", "#8D5B3A")
    person(s, 6, 13.2, GREEN, "#7A3B1E")
    s.rect(tx(1.2), ty(15) - 4, 80, 28, "#1F5A3F")
    s.rect(tx(1.2), ty(15) - 12, 80, 8, "#2B7A56")
    s.rect(tx(9) - 2, ty(11) + 20, 20, 12, "#B5553F")
    s.rect(tx(9) + 2, ty(11) + 4, 12, 16, GREEN)
    s.rect(tx(9) - 6, ty(11) + 8, 8, 8, GREEN)
    s.rect(tx(9) + 14, ty(11) + 10, 8, 8, GREEN)
    t(s, tx(7.3), ty(12.6), "NPS 50", 11, GREEN)
    # Ops: one desk, one person, filing cabinets, the safe
    desk(s, 17, 12, AMBER)
    person(s, 17.5, 13.2, AMBER, "#101010", "#C68E5E")
    for x in (20.5, 21.5):
        s.rect(tx(x), ty(11), 28, 40, "#6E6A5A")
        s.rect(tx(x) + 4, ty(11) + 8, 20, 4, "#2A2A22")
        s.rect(tx(x) + 4, ty(11) + 24, 20, 4, "#2A2A22")
    s.rect(tx(23.3), ty(11), 44, 44, "#3E4654")
    s.rect(tx(23.3) + 4, ty(11) + 4, 36, 36, "#586172")
    s.rect(tx(23.3) + 16, ty(11) + 16, 12, 12, AMBER)
    if dim_ops:
        s.rect(tx(16), ty(11), 9 * T, 5 * T, "#000000", op=0.42)
        s.rect(tx(19.3), ty(14) - 4, 150, 24, "#000000", op=0.6)
        t(s, tx(19.5), ty(14) + 13, "! SKIPPED 1 QTR", 12, RED)
    # the board room: a long table and three watchers
    s.rect(tx(11.5), ty(2.5), 3 * T, 40, "#3A2E22")
    s.rect(tx(11.5), ty(2.5) + 32, 3 * T, 8, "#241C14")
    for k, x in enumerate((11.6, 12.5, 13.4)):
        sprite(s, PERSON[:8], tx(x), ty(1.3), {"H": "#0A0C16", "S": "#0A0C16", "E": AMBER, "B": "#0A0C16"})
    # gate lamps either side of the locked door
    for x, lab, ok in ((10, "ARR", False), (11, "GRW", True), (14, "NRR", False), (15, "CONF", True)):
        s.rect(tx(x) + 8, ty(6) + 10, 16, 16, GREEN if ok else RED)
        s.rect(tx(x) + 12, ty(6) + 14, 4, 4, WHITE)
        t(s, tx(x) + 16, ty(7) + 14, lab, 10, GREEN if ok else RED, "middle")
    # kitchen: the coffee machine
    s.rect(tx(11.2), ty(11), 3.6 * T, 28, "#5A6078")
    s.rect(tx(11.2), ty(11) + 24, 3.6 * T, 8, "#3A4058")
    s.rect(tx(11.5), ty(11) - 8, 32, 28, "#12151F")
    s.rect(tx(11.5) + 8, ty(11) + 4, 16, 8, RED)


def frame(s, sub):
    t(s, 40, 44, "SAAS SIM", 30, WHITE)
    t(s, 40, 70, "MANAGE THE BUSINESS. SURVIVE THE SHAREHOLDERS.", 12, DIM)
    t(s, 1240, 44, sub, 16, CYAN, "end")


def founder(s, x, y, carry=None):
    px, py = tx(x), ty(y) - 16
    s.rect(px - 4, py - 4, 40, 56, None, 0, WHITE, 2, extra='stroke-dasharray="4 4"')
    sprite(s, PERSON, px, py, {"H": "#3A2A1E", "S": "#F0C39A", "E": "#101010", "B": WHITE, "L": "#1A1F3A"})
    t(s, px + 16, py - 12, "YOU", 11, WHITE, "middle")
    if carry == "coffee":
        cup(s, px + 34, py + 20)
    elif carry == "coupon":
        coupon(s, px + 36, py + 18)


def path(s, pts, c):
    d = "M" + " L".join("%.0f %.0f" % (tx(x), ty(y)) for x, y in pts)
    s.path(d, None, c, 4, extra='stroke-dasharray="4 12" stroke-linecap="butt"')


# item icons for the call
def coupon(s, x, y):
    s.rect(x, y, 28, 20, AMBER)
    s.rect(x + 4, y + 4, 20, 12, "#3A3013")
    s.text(x + 14, y + 15, "%", 12, AMBER, "middle", "700")


def roadmap(s, x, y):
    s.rect(x, y, 24, 28, WHITE)
    for k in range(4):
        s.rect(x + 4, y + 4 + k * 6, 16 if k % 2 else 12, 2, "#13263F")


def jokebook(s, x, y):
    s.rect(x, y, 24, 28, MAGENTA)
    s.rect(x, y, 4, 28, "#A32A60")
    s.text(x + 14, y + 19, "HA", 10, WHITE, "middle", "700")


def basket(s, x, y):
    s.rect(x, y + 12, 28, 16, "#8A5E3A")
    s.rect(x + 4, y + 4, 8, 8, RED)
    s.rect(x + 12, y, 8, 12, AMBER)
    s.rect(x + 20, y + 4, 8, 8, GREEN)


def marker(s, x, y, label, c, icon):
    s.rect(tx(x) - 8, ty(y) - 8, 48, 48, None, 0, c, 4, extra='stroke-dasharray="8 8"')
    icon(s, tx(x) + 2, ty(y) + 2)
    lw = len(label) * 8.2 + 12
    s.rect(tx(x) + 16 - lw / 2, ty(y) - 30, lw, 18, c)
    s.text(tx(x) + 16, ty(y) - 17, label, 11, "#0B0F1E", "middle", "700", ls=1)


# ------------------------------------------------------------------ main screen
def main():
    s = Svg(W, H, MONO, "Night Shift: main play screen mockup", crisp=True)
    office(s)
    frame(s, "QUARTER 2 · ALLOCATION")
    path(s, [(12.5, 11), (12.5, 9.5), (5, 9.5), (5, 6.5)], CYAN)
    s.poly([(tx(5) - 10, ty(6.6)), (tx(5) + 10, ty(6.6)), (tx(5), ty(6.6) - 14)], CYAN)
    founder(s, 8.5, 9, "coffee")

    X = 900
    panel(s, X, 96, 340, 78)
    t(s, X + 16, 122, "QUARTER", 12, DIM)
    t(s, X + 16, 156, "2 OF 6", 26)
    for k in range(6):
        s.rect(X + 180 + k * 24, 130, 18, 26, CYAN if k < 2 else "#2A3358")
    panel(s, X, 186, 340, 104)
    t(s, X + 16, 212, "CASH", 12, DIM)
    t(s, X + 324, 214, "$1,420,000", 20, WHITE, "end")
    for k in range(10):
        s.rect(X + 16 + k * 31, 228, 26, 22, GREEN if k < 9 else "#2A3358")
    s.rect(X + 16 + 31 - 3, 224, 2, 30, AMBER)
    s.rect(X + 16 + 62 - 3, 224, 2, 30, AMBER)
    t(s, X + 16, 274, "3MO  6MO  OF BURN", 10, AMBER)
    panel(s, X, 302, 340, 78)
    t(s, X + 16, 328, "RUNWAY", 12, DIM)
    t(s, X + 324, 330, "26 MONTHS", 20, GREEN, "end")
    for k in range(12):
        s.rect(X + 16 + k * 26, 344, 22, 16, GREEN if k < 10 else "#2A3358")
    panel(s, X, 392, 340, 140)
    t(s, X + 16, 418, "SERIES A DOOR", 12, DIM)
    t(s, X + 324, 418, "$310K / $1.2M", 14, WHITE, "end")
    s.rect(X + 16, 430, 308, 16, "#2A3358")
    s.rect(X + 16, 430, 80, 16, CYAN)
    for k, (lab, val, ok) in enumerate((("ARR", "310K", False), ("GROWTH", "22%", True), ("NRR", "96%", False), ("CONF", "63", True))):
        x = X + 16 + k * 78
        s.rect(x, 462, 16, 16, GREEN if ok else RED)
        t(s, x + 22, 475, "OK" if ok else "NO", 11, GREEN if ok else RED)
        t(s, x, 498, lab, 11, WHITE)
        t(s, x, 516, val, 11, DIM)
    panel(s, X, 544, 340, 96)
    t(s, X + 16, 570, "COFFEES THIS QUARTER", 12, DIM)
    cup(s, X + 16, 584)
    cup(s, X + 60, 584)
    cup(s, X + 104, 584, on=False)
    t(s, X + 150, 598, "ONE IS IN YOUR HAND.", 11, WHITE)
    t(s, X + 150, 616, "WALK IT TO A TEAM.", 11, WHITE)

    panel(s, 40, 656, 1200, 120)
    t(s, 64, 690, "> YOU ARE HOLDING A COFFEE. THREE A QUARTER. LEVELS ARE PERMANENT.", 14)
    t(s, 64, 716, "> PRODUCT GOES LV2 TO LV3 IF YOU SPEND IT THERE: TECH DEBT -3 A QUARTER.", 14, CYAN)
    t(s, 64, 742, "> OPS GOT NOTHING LAST QUARTER. ONE MORE AND IT SLIPS A LEVEL.", 14, RED)
    t(s, 1216, 762, "[WASD] WALK   [E] SPEND COFFEE   [TAB] REPORTS   [ENTER] RUN THE QUARTER", 11, DIM, "end")
    s.save("nightshift-main.svg")


# ------------------------------------------------------------------ the call
def call():
    s = Svg(W, H, MONO, "Night Shift: the persuasion call as a hands-on minigame", crisp=True)
    office(s, dim_ops=False)
    frame(s, "FIREDRILL · CUSTOMER ON LINE 1")
    # the speakerphone on a hall table, ringing
    s.rect(tx(12), ty(7.6), 2 * T, 28, "#6B5238")
    s.rect(tx(12), ty(7.6) + 24, 2 * T, 8, "#4A3826")
    s.rect(tx(12.6), ty(7.6) - 4, 24, 20, "#0A0E1A")
    s.rect(tx(12.6) + 4, ty(7.6), 8, 4, RED)
    for r in (30, 46):
        s.rect(tx(13) - r, ty(7.8) - r, 2 * r, 2 * r, None, 0, RED, 4, op=0.6 if r == 30 else 0.3, extra='stroke-dasharray="12 12"')
    t(s, tx(13), ty(9.6), "LINE 1", 11, RED, "middle")
    # the four answers, where they live
    marker(s, 1.5, 4.5, "PROMISE", CYAN, roadmap)
    marker(s, 18.1, 5.0, "JOKE", MAGENTA, jokebook)
    marker(s, 8, 14.4, "APOLOGIZE", GREEN, basket)
    s.rect(tx(22) - 8, ty(13.2) - 8, 48, 48, None, 0, AMBER, 4, op=0.6, extra='stroke-dasharray="8 8"')
    t(s, tx(22) + 16, ty(13.2) - 14, "DISCOUNT: TAKEN", 11, AMBER, "middle")
    path(s, [(22.5, 13.5), (20.5, 13.5), (20.5, 9), (14.6, 9)], AMBER)
    s.poly([(tx(14.6), ty(9) - 10), (tx(14.6), ty(9) + 10), (tx(14.6) - 14, ty(9))], AMBER)
    founder(s, 17.6, 8.6, "coupon")

    X = 900
    panel(s, X, 96, 340, 150, RED)
    t(s, X + 16, 122, "CALL IN PROGRESS", 12, RED)
    t(s, X + 324, 122, "EXCHANGE 1 OF 3", 12, WHITE, "end")
    t(s, X + 16, 152, "THEIR PATIENCE", 12, DIM)
    for k in range(9):
        s.rect(X + 16 + k * 34, 162, 28, 22, AMBER if k < 3 else "#2A3358")
    s.rect(X + 16 + 6 * 34 - 4, 156, 4, 34, GREEN)
    t(s, X + 16 + 6 * 34 + 6, 206, "NO CONCESSION", 10, GREEN)
    t(s, X + 16, 230, "HOLD MUSIC 0:12  (NO TIME LIMIT)", 11, DIM)
    panel(s, X, 258, 340, 190)
    t(s, X + 16, 284, "FETCH AN ANSWER", 12, DIM)
    rows = [("APOLOGIZE", "SORRY BASKET · CUSTOMER SUCCESS", GREEN), ("PROMISE", "THE ROADMAP · PRODUCT", CYAN),
            ("DISCOUNT", "COUPON BOOK · OPS · -$5K", AMBER), ("JOKE", "THE JOKE BOOK · SALES", MAGENTA)]
    for k, (a, b, c) in enumerate(rows):
        y = 312 + k * 34
        s.rect(X + 16, y - 12, 12, 12, c)
        t(s, X + 36, y, a, 13, c)
        t(s, X + 36, y + 15, b, 10, WHITE)
    panel(s, X, 460, 340, 180, WHITE)
    t(s, X + 16, 486, "WHAT CHANGES (DESIGN NOTES)", 12, WHITE)
    notes = ["1 YOU FETCH EACH ANSWER FROM", "  THE TEAM THAT OWNS IT.", "2 YOU CARRY IT TO THE PHONE.", "3 A STRONGER TEAM KEEPS ITS", "  ANSWER NEARER ITS DOOR.",
             "SAME RULES: FOUR ANSWERS,", "THREE EXCHANGES, SAME SCORING."]
    for k, n in enumerate(notes):
        t(s, X + 16, 510 + k * 18, n, 11.5, AMBER if k >= 5 else WHITE)

    panel(s, 40, 656, 1200, 120)
    s.rect(60, 668, 96, 96, "#F4F7EC")
    sprite(s, FACE, 60, 668, {"G": "#2E7D5B", "V": "#48B583", "S": "#EBC3A0", "W": WHITE, "E": "#101010", "M": "#7A3B2E", "B": "#55607A", "R": RED}, 8)
    t(s, 176, 686, "YOUR BIGGEST CUSTOMER · RENEWS IN 9 DAYS", 12, AMBER)
    t(s, 176, 716, "“I'VE GOT YOUR INVOICE OPEN IN ONE TAB AND YOUR COMPETITOR'S", 15)
    t(s, 176, 740, "IN ANOTHER. GUESS WHICH TAB IS SMALLER.”", 15)
    t(s, 1216, 762, "CS LEAD (LV3+): “IT'S PRICE. IT IS ONLY EVER PRICE.”     [E] PICK UP / HAND OVER", 11, DIM, "end")
    s.save("nightshift-call.svg")


main()
call()
