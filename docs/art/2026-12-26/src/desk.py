"""Direction B, "The Founder's Desk": first person, lamp-lit, everything is an object. Writes desk-main.svg and desk-call.svg."""
import math
from lib import Svg

SERIF = "Georgia,'Times New Roman',serif"
TYPE = "'Courier New',Courier,monospace"
HANDW = "'Segoe Print','Bradley Hand','Comic Sans MS',cursive"
INK = "#2A2420"
WALL = "#3A302D"
DESK, DESK_D, DESK_DD = "#7A5236", "#5F3E28", "#44291A"
PAPER, PAPER_D = "#F3EAD3", "#DDD0B0"
FELT = "#2F5D4E"
BRASS, BRASS_D = "#D4AF37", "#9C7A1E"
RED = "#B5332B"
CORK = "#B98A5A"
PRODUCT, SALES, CS, OPS = "#3F6C9E", "#A8483C", "#3F7D5C", "#B38B2C"
W, H = 1280, 800


def defs(s):
    s.raw('<defs>'
          '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFD98A" stop-opacity="0.55"/>'
          '<stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.35"/>'
          '<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs>')


def wood(s, y0, y1):
    s.rect(0, y0, W, y1 - y0, DESK)
    for i, y in enumerate(range(int(y0) + 22, int(y1), 34)):
        s.path("M0 %d C 300 %d, 700 %d, 1280 %d" % (y, y - 8 + (i % 3) * 5, y + 9 - (i % 2) * 7, y - 3), None, DESK_D, 1.6, op=0.55)


def token(s, x, y, r=24, label=True):
    s.ellipse(x + 2, y + 9, r, r * 0.42, "#000", op=0.35)
    s.ellipse(x, y + 5, r, r * 0.42, BRASS_D, INK, 1.5)
    s.rect(x - r, y, r * 2, 5, BRASS_D)
    s.ellipse(x, y, r, r * 0.42, BRASS, INK, 1.5)
    s.ellipse(x, y, r * 0.7, r * 0.28, None, BRASS_D, 1.2)


def hand(s, x, y, sc=1.0, rot=0, sleeve=True):
    s.g("translate(%.1f %.1f) scale(%s) rotate(%s)" % (x, y, sc, rot))
    s.path("M0 0 q-4 -16 4 -18 q7 -1 8 8 l1 -12 q1 -7 7 -6 q5 1 5 7 l0 10 q2 -8 8 -6 q4 2 4 8 l-1 10 q4 -5 8 -2 q3 3 1 9 l-6 20 q-4 12 -18 12 q-14 0 -18 -12 z",
           "#E8B98F", INK, 2.2)
    if sleeve:
        s.rect(4, 44, 34, 38, "#E9E4DA", 4, INK, 2.2)
    s.end()


def tape(s, x, y, w, t, size=13, rot=-2):
    s.g("rotate(%s %.1f %.1f)" % (rot, x + w / 2, y))
    s.rect(x, y - 15, w, 22, "#E9DDB8", 1, op=0.95)
    s.text(x + w / 2, y + 1, t, size, INK, "middle", "700", HANDW)
    s.end()


def pin(s, x, y, c=RED):
    s.circle(x + 1.5, y + 2, 6, "#000", op=0.3)
    s.circle(x, y, 6, c, INK, 1.2)
    s.circle(x - 2, y - 2, 1.8, "#FFFFFF", op=0.7)


# ------------------------------------------------------------------ main screen
def main():
    s = Svg(W, H, SERIF, "The Founder's Desk: main play screen mockup")
    defs(s)
    s.rect(0, 0, W, H, WALL)
    for x in range(0, W, 64):
        s.line(x, 0, x, 440, "#000", 1, op=0.12)
    wood(s, 440, 800)
    s.rect(0, 440, W, 10, DESK_DD, op=0.8)
    s.rect(0, 776, W, 24, DESK_DD)

    # ---- corkboard
    s.rect(44, 34, 572, 312, DESK_DD, 4)
    s.rect(56, 46, 548, 288, CORK)
    # term sheet
    s.g("rotate(-1.5 185 190)")
    s.rect(80, 62, 216, 256, PAPER, 1, INK, 1)
    s.text(188, 92, "TERM SHEET", 19, INK, "middle", "700", ls=2)
    s.text(188, 110, "Series A · conditions", 12.5, INK, "middle", extra='font-style="italic"')
    s.line(96, 120, 280, 120, INK, 1)
    rows = [("ARR $1.2M or more", "$310K", False), ("Growth 15% or more", "22%", True), ("NRR 100% or more", "96%", False), ("Confidence 50 or more", "63", True)]
    for i, (a, b, ok) in enumerate(rows):
        y = 150 + i * 38
        s.rect(96, y - 13, 15, 15, None, 0, INK, 1.5)
        if ok:
            s.path("M%d %d l5 7 l11 -16" % (97, y - 6), None, "#2F7D4E", 3)
        s.text(120, y, a, 13.5, INK)
        s.text(120, y + 16, "today: " + b, 12, "#2F7D4E" if ok else RED, family=HANDW, weight="700")
    s.text(188, 306, "All four at once, end of quarter 6.", 11, INK, "middle", extra='font-style="italic"')
    s.end()
    pin(s, 188, 66)
    # tear-off calendar
    s.rect(326, 62, 132, 176, PAPER_D, 1, INK, 1)
    s.rect(322, 58, 132, 176, PAPER, 1, INK, 1)
    s.rect(322, 58, 132, 30, RED, 1, INK, 1)
    s.text(388, 79, "QUARTER", 13, PAPER, "middle", "700", ls=3)
    s.text(388, 176, "2", 96, INK, "middle", "700")
    s.text(388, 214, "of 6", 17, INK, "middle")
    s.poly([(454, 234), (428, 234), (454, 208)], PAPER_D, INK, 1)
    tape(s, 318, 268, 150, "tear off to run it", 12.5, -3)
    # index card: the odds
    s.g("rotate(3 536 110)")
    s.rect(476, 62, 120, 96, "#FFFFFF", 1, INK, 1)
    for y in (96, 112, 128, 144):
        s.line(476, y, 596, y, "#9FC3E0", 1)
    s.line(476, 80, 596, 80, "#E88", 1)
    s.lines(536, 76, ["92% of startups", "like this one", "fail in 3 years."], 11.5, 16, fill=INK, anchor="middle", family=TYPE, weight="700")
    s.text(536, 148, "hang in there", 13, RED, "middle", "700", HANDW)
    s.end()
    pin(s, 538, 66, "#3F6C9E")
    # sticky: neglect warning
    s.g("rotate(-4 536 250)")
    s.rect(482, 196, 108, 104, "#FFE06B", 1)
    s.lines(536, 224, ["Ops got", "nothing last", "quarter. One", "more = -1 level"], 12.5, 18, fill=INK, anchor="middle", family=HANDW, weight="700")
    s.end()

    # ---- ARR chart pinned to the wall
    s.g("rotate(1.5 780 150)")
    s.rect(650, 48, 260, 196, PAPER, 1, INK, 1)
    s.text(666, 74, "ARR", 17, INK, weight="700", ls=2)
    s.text(894, 74, "$310K", 17, INK, "end", "700", TYPE)
    s.line(672, 220, 894, 220, INK, 1.5)
    s.line(672, 92, 672, 220, INK, 1.5)
    s.line(672, 104, 894, 104, RED, 1.5, extra='stroke-dasharray="6 4"')
    s.text(890, 99, "the bar: $1.2M", 11, RED, "end", "700", HANDW)
    s.path("M672 204 L 709 198 L 746 189", None, INK, 3)
    s.circle(746, 189, 4.5, INK)
    s.path("M746 189 L 783 172 L 820 150 L 857 124 L 894 100", None, INK, 2, op=0.5, extra='stroke-dasharray="3 5"')
    for i in range(7):
        s.text(672 + i * 37, 236, "Q%d" % i, 10, INK, "middle", family=TYPE)
    s.end()
    pin(s, 780, 54, "#3F7D5C")

    # ---- the board, framed
    s.rect(952, 44, 150, 170, "#8A6A1E", 3, INK, 1.5)
    s.rect(964, 56, 126, 118, "#DCCFB0", 0, INK, 1)
    for i, c in enumerate(["#4A4658", "#5A3F43", "#3F5348"]):
        s.rect(974 + i * 38, 118, 30, 56, c, 10, INK, 1)
        s.circle(989 + i * 38, 100, 14, "#E0B48E", INK, 1)
        s.line(983 + i * 38, 106, 995 + i * 38, 106, INK, 1.5)
    s.rect(972, 182, 110, 24, BRASS, 2, INK, 1)
    s.text(1027, 192, "THE BOARD", 9, INK, "middle", "700", ls=1.5)
    s.text(1027, 203, "confidence: 63 of 100", 8.5, INK, "middle")

    # lamp glow, under the objects
    s.circle(745, 470, 430, "url(#glow)")

    # ---- back row objects on the desk
    # coin jar = cash
    s.ellipse(124, 506, 62, 12, "#000", op=0.35)
    s.raw('<clipPath id="jar"><rect x="72" y="376" width="104" height="130" rx="16"/></clipPath>')
    s.rect(72, 376, 104, 130, "#DCEBE6", 16, op=0.35)
    s.g(extra='clip-path="url(#jar)"')
    s.rect(72, 404, 104, 110, BRASS)
    for r in range(8):
        for c in range(5):
            s.ellipse(84 + c * 21 + (r % 2) * 9, 410 + r * 13, 12, 5, BRASS, BRASS_D, 1.3)
    s.end()
    s.rect(72, 376, 104, 130, None, 16, "#E9F3F0", 2.5)
    s.rect(82, 362, 84, 16, BRASS_D, 3, INK, 1.2)
    for y, t in ((468, "6 mo"), (487, "3 mo")):
        s.line(72, y, 100, y, "#FFFFFF", 1.5, extra='stroke-dasharray="4 3"')
        s.text(104, y + 4, t, 10, "#FFFFFF", weight="700", family=TYPE)
    tape(s, 60, 540, 128, "cash $1,420,000", 12.5, -2)
    # candle = runway ("burn")
    s.ellipse(232, 508, 32, 8, "#000", op=0.35)
    s.ellipse(232, 504, 30, 8, BRASS, INK, 1.2)
    s.rect(217, 398, 30, 106, "#F1E7CE", 3, INK, 1.2)
    for i in range(1, 9):
        s.line(217, 398 + i * 12, 227, 398 + i * 12, INK, 1)
    s.path("M232 398 q-12 -16 0 -34 q12 18 0 34 z", "#FFB23F", "#E0661F", 1.5)
    s.circle(232, 372, 40, "url(#glow)")
    tape(s, 196, 566, 110, "runway 26 mo", 12.5, 2)
    s.text(232, 590, "(it burns $58K a month)", 10.5, PAPER, "middle", family=HANDW, op=0.85)
    # laptop
    s.rect(308, 356, 336, 158, "#1E1B1A", 8, INK, 1.5)
    s.rect(318, 365, 316, 138, "#152028")
    s.text(332, 388, "MRR", 10, "#8FB4C4", family=TYPE, weight="700")
    s.text(332, 410, "$25,833", 19, "#EAF4F8", family=TYPE, weight="700")
    s.text(332, 434, "CUSTOMERS", 10, "#8FB4C4", family=TYPE, weight="700")
    s.text(332, 456, "47  (+9)", 19, "#EAF4F8", family=TYPE, weight="700")
    s.text(332, 480, "CHURN 11%   NPS 50", 11, "#8FB4C4", family=TYPE, weight="700")
    s.rect(470, 376, 152, 114, "#1D2D38", 3)
    for i, hgt in enumerate([14, 22, 34, 46, 62, 84]):
        s.rect(480 + i * 23, 482 - hgt, 16, hgt, "#6BC6A0" if i < 2 else "#35505E")
    s.text(546, 392, "bookings, plan", 9.5, "#8FB4C4", "middle", family=TYPE)
    s.poly([(308, 514), (644, 514), (676, 544), (276, 544)], "#2B2725", INK, 1.5)
    s.rect(420, 522, 112, 12, "#3A3533", 2)
    # lamp
    s.ellipse(746, 540, 44, 9, "#000", op=0.4)
    s.ellipse(746, 536, 40, 9, BRASS_D, INK, 1.2)
    s.rect(741, 330, 10, 206, BRASS, 0, INK, 1.2)
    s.path("M682 330 q64 -52 128 0 z", "#2E6B55", INK, 1.5)
    s.rect(682, 326, 128, 10, "#F6E7B0", 4, INK, 1)
    # adding machine with the P&L tape
    s.rect(852, 280, 122, 190, PAPER, 1, INK, 1)
    s.path("M852 280 q61 -34 122 0", PAPER_D, INK, 1)
    s.text(913, 304, "Q2 P&L, PLAN", 10.5, INK, "middle", "700", TYPE)
    pl = [("REVENUE", "54,548", INK), ("COGS", "(46,364)", INK), ("GROSS", "8,184", INK), ("OPEX", "(123,272)", INK), ("EBIT", "(115,088)", RED)]
    for i, (a, b, c) in enumerate(pl):
        y = 326 + i * 22
        s.text(862, y, a, 11.5, c, family=TYPE, weight="700")
        s.text(966, y, b, 11.5, c, "end", family=TYPE, weight="700")
    s.line(862, 398, 966, 398, INK, 1, extra='stroke-dasharray="2 3"')
    s.ellipse(913, 552, 92, 10, "#000", op=0.35)
    s.rect(828, 462, 170, 88, "#CFC4A6", 10, INK, 1.5)
    s.rect(840, 470, 146, 16, "#3A3533", 3)
    for r in range(3):
        for c in range(6):
            s.rect(842 + c * 24, 494 + r * 17, 18, 12, "#8E8571" if c < 5 else RED, 3, INK, 0.8)
    # phone
    s.ellipse(1136, 552, 104, 10, "#000", op=0.35)
    s.rect(1040, 468, 192, 82, "#27332F", 14, INK, 1.5)
    s.rect(1028, 440, 216, 34, "#1B2420", 17, INK, 1.5)
    for i in range(3):
        for j in range(3):
            s.circle(1076 + i * 22, 492 + j * 17, 5.5, "#3E4E48", INK, 0.8)
    s.circle(1196, 498, 9, "#5C2A26", INK, 1.2)
    tape(s, 1066, 586, 148, "firedrills ring here", 12, 2)

    # ---- front row: four letter trays
    trays = [("PRODUCT", PRODUCT, 2, "level 2 · tech debt 20"), ("SALES & MARKETING", SALES, 3, "level 3"),
             ("CUSTOMER SUCCESS", CS, 2, "level 2 · NPS 50"), ("OPS", OPS, 1, "level 1 · skipped 1 qtr")]
    for i, (name, c, lv, sub) in enumerate(trays):
        x = 52 + i * 190
        s.ellipse(x + 88, 752, 100, 10, "#000", op=0.35)
        s.poly([(x + 16, 618), (x + 160, 618), (x + 176, 700), (x, 700)], c, INK, 1.5)
        s.poly([(x + 16, 618), (x + 160, 618), (x + 163, 634), (x + 13, 634)], "#000", op=0.25)
        for k in range(lv):
            token(s, x + 54 + (k % 2) * 62 - (10 if k == 2 else 0), 672 - (k // 2) * 14 - (0 if k < 2 else 2), 23)
        s.rect(x, 700, 176, 50, DESK_DD, 3, INK, 1.5)
        s.rect(x + 14, 709, 148, 20, BRASS, 2, INK, 1)
        s.text(x + 88, 723, name, 10.5, INK, "middle", "700", ls=1.2)
        s.text(x + 88, 743, sub, 10.5, RED if "skipped" in sub else PAPER, "middle", family=HANDW, weight="700")

    # ---- blotter with the three tokens of attention
    s.rect(826, 626, 420, 136, "#1F4034", 6, INK, 1.5)
    s.rect(838, 638, 396, 112, FELT, 3)
    s.rect(852, 648, 196, 44, PAPER, 1, INK, 1)
    s.text(950, 666, "FOUNDER'S ATTENTION", 11.5, INK, "middle", "700", ls=1.5)
    s.text(950, 683, "three a quarter. spend all three.", 10.5, INK, "middle", extra='font-style="italic"')
    token(s, 890, 722)
    token(s, 952, 722)
    s.ellipse(1014, 724, 24, 10, None, PAPER, 1.5, op=0.6, extra='stroke-dasharray="4 4"')
    # mug
    s.ellipse(1166, 734, 44, 9, "#000", op=0.35)
    s.rect(1128, 652, 76, 80, "#EDE6D6", 8, INK, 1.5)
    s.path("M1204 668 q28 4 22 26 q-4 14 -22 16", None, INK, 6)
    s.path("M1204 668 q28 4 22 26 q-4 14 -22 16", None, "#EDE6D6", 3)
    s.ellipse(1166, 654, 38, 8, "#4A2E1C", INK, 1.5)
    s.lines(1166, 684, ["ASK ME", "ABOUT MY", "BURN RATE"], 9.5, 12.5, fill=INK, anchor="middle", weight="700", ls=0.8)

    # ---- the token in hand, on its way to the Product tray
    s.path("M1010 716 C 860 540, 420 540, 190 600", None, PAPER, 2, op=0.75, extra='stroke-dasharray="3 9"')
    token(s, 150, 600, 25)
    hand(s, 158, 606, 1.2, 14)
    s.rect(430, 584, 264, 22, PAPER, 1, INK, 1)
    s.text(562, 599, "Product 2 → 3: tech debt -3 a quarter", 10.5, INK, "middle", "700", TYPE)
    s.save("desk-main.svg")


# ------------------------------------------------------------------ the call
def stamp(s, x, y, label, c, tilt=0):
    s.g("rotate(%s %.1f %.1f)" % (tilt, x, y))
    s.rect(x - 9, y - 96, 18, 44, "#8A5E3A", 4, INK, 1.5)
    s.circle(x, y - 104, 21, "#A8744A", INK, 1.5)
    s.circle(x - 6, y - 110, 6, "#FFFFFF", op=0.25)
    s.rect(x - 50, y - 56, 100, 46, "#6B452B", 6, INK, 1.5)
    s.rect(x - 50, y - 12, 100, 12, c, 2, INK, 1.5)
    s.rect(x - 42, y - 48, 84, 26, PAPER, 2, INK, 1)
    s.text(x, y - 30, label, 12.5 if len(label) < 9 else 10.5, c, "middle", "700", ls=1)
    s.end()


def call():
    s = Svg(W, H, SERIF, "The Founder's Desk: the persuasion call as a hands-on minigame")
    defs(s)
    wood(s, 0, 800)
    s.rect(0, 0, W, 240, "url(#dusk)")
    s.circle(420, 300, 620, "url(#glow)")
    s.text(216, 40, "FIREDRILL · CUSTOMER · ON THE PHONE", 13, PAPER, weight="700", ls=2.5, op=0.9)

    # ---- the phone
    s.rect(72, 96, 470, 440, "#000", 34, op=0.35)
    s.rect(60, 84, 470, 440, "#27332F", 34, INK, 2)
    s.rect(74, 98, 442, 412, None, 26, "#3E4E48", 2)
    # meter window
    s.rect(100, 122, 390, 210, "#F1E6C8", 10, INK, 2)
    cx, cy, R = 295, 318, 150

    def pt(v, r):
        a = math.radians(-64 + v * (128 / 9.0))
        return (cx + r * math.sin(a), cy - r * math.cos(a))

    def arc(v0, v1, c, sw=16):
        a, b = pt(v0, R), pt(v1, R)
        s.path("M%.1f %.1f A %d %d 0 0 1 %.1f %.1f" % (a[0], a[1], R, R, b[0], b[1]), None, c, sw, extra='stroke-linecap="butt"')
    arc(0, 1, RED)
    arc(1, 6, "#D9A441")
    arc(6, 9, "#3F7D5C")
    for v in range(10):
        a, b = pt(v, R - 14), pt(v, R + 14)
        s.line(a[0], a[1], b[0], b[1], INK, 2)
        t = pt(v, R - 30)
        s.text(t[0], t[1] + 4, v, 11, INK, "middle", "700", TYPE)
    s.text(cx, 160, "PATIENCE", 15, INK, "middle", "700", ls=4)
    lo, hi = pt(0, R + 30), pt(8.2, R + 34)
    s.text(150, 296, "gone", 11.5, RED, "middle", "700", HANDW)
    s.text(432, 296, "no concession", 11.5, "#2F6B4B", "middle", "700", HANDW)
    n = pt(5, R - 6)
    s.line(cx, cy, n[0], n[1], RED, 3.5)
    s.circle(cx, cy, 10, INK)
    s.rect(100, 122, 390, 210, None, 10, INK, 2)
    # exchange bulbs
    s.text(112, 372, "EXCHANGE", 11, "#B9C9C2", weight="700", ls=2.5)
    for i, c in enumerate(["#7A6A3A", "#FFD76A", "#3E4E48"]):
        if i == 1:
            s.circle(236 + i * 44, 368, 22, "url(#glow)")
        s.circle(236 + i * 44, 368, 11, c, INK, 1.5)
        s.text(236 + i * 44, 398, i + 1, 11, "#B9C9C2", "middle", "700", TYPE)
    # grille and cradle
    for i in range(7):
        s.rect(390 + i * 13, 352, 6, 44, "#151C19", 3)
    s.rect(100, 424, 390, 70, "#1B2420", 18, INK, 1.5)
    s.text(295, 464, "handset off the hook", 12, "#7D8F88", "middle", family=HANDW)
    # CS lead's sticky note
    s.g("rotate(-5 120 80)")
    s.rect(40, 30, 150, 108, "#FFE06B", 1)
    s.lines(52, 58, ["It's price.", "It is only", "ever price."], 15.5, 21, fill=INK, weight="700", family=HANDW)
    s.text(182, 130, "- your CS lead", 10, INK, "end")
    s.end()
    # handset and cord
    s.path("M150 532 q-10 26 8 30 q18 4 12 26 q-6 20 14 24 q18 4 14 22", None, "#151C19", 5)
    s.g("rotate(-7 250 660)")
    s.rect(84, 640, 380, 60, "#000", 30, op=0.35)
    s.rect(76, 628, 380, 60, "#27332F", 30, INK, 2)
    s.rect(70, 616, 96, 84, "#1B2420", 22, INK, 2)
    s.rect(366, 616, 96, 84, "#1B2420", 22, INK, 2)
    s.end()

    # ---- the slip coming out of the phone
    s.rect(520, 196, 22, 150, "#151C19", 4, INK, 1.5)
    s.rect(536, 204, 404, 138, "#000", 2, op=0.3, extra='transform="translate(4 6)"')
    s.rect(532, 204, 408, 134, PAPER, 1, INK, 1)
    for y in range(212, 336, 12):
        s.circle(546, y, 2.2, PAPER_D)
    s.text(562, 228, "CUSTOMER · 2 OF 3", 10.5, RED, weight="700", family=TYPE, ls=1.5)
    s.lines(562, 254, ["“My CFO asked what your product", "does. I said ‘costs money.’ She", "didn't laugh either.”"], 15.5, 23, fill=INK, family=TYPE, weight="700")
    s.rect(790, 284, 136, 44, None, 3, RED, 1.5, op=0.7, extra='stroke-dasharray="6 5"')
    s.text(858, 311, "stamp reply here", 11, RED, "middle", "700", HANDW, op=0.8)

    # ---- the first slip, already stamped, on the spike
    s.g("rotate(4 1040 110)")
    s.rect(866, 46, 360, 138, PAPER, 1, INK, 1)
    s.text(882, 68, "CUSTOMER · 1 OF 3", 10, INK, weight="700", family=TYPE, ls=1.5, op=0.7)
    s.lines(882, 88, ["“I've got your invoice open in one tab and", "your competitor's in another. Guess which", "tab is smaller.”"], 11.5, 16, fill=INK, family=TYPE)
    s.g("rotate(-9 1140 130)")
    s.rect(1086, 108, 118, 36, None, 4, RED, 3, op=0.8)
    s.text(1145, 134, "10% OFF", 21, RED, "middle", "700", ls=1.5, op=0.8)
    s.end()
    s.lines(882, 148, ["> Now we're speaking my language.", "> It's a small language. Mostly numbers."], 11, 15, fill="#2F6B4B", family=TYPE, weight="700")
    s.circle(1046, 40, 5, "#888", INK, 1)
    s.end()
    s.g("rotate(-3 1150 200)")
    s.rect(1100, 196, 132, 26, "#FFFFFF", 1, INK, 1)
    s.text(1166, 214, "DISCOUNT  -$5,000", 11, RED, "middle", "700", TYPE)
    s.end()

    # ---- stamp rack
    s.rect(536, 716, 500, 46, "#000", 6, op=0.35)
    s.rect(528, 700, 500, 54, DESK_DD, 6, INK, 1.5)
    xs = [596, 716, 836, 956]
    labels = [("SORRY", "#3F6C9E"), ("WE PROMISE", "#2F6B4B"), ("10% OFF", RED), ("HA HA", "#8A4FA0")]
    subs = ["Apologize", "Promise", "Discount · $5K a press", "Joke · risky"]
    for i, x in enumerate(xs):
        if i == 1:
            s.rect(x - 50, 644, 100, 58, None, 6, PAPER, 1.5, op=0.6, extra='stroke-dasharray="5 5"')
        else:
            stamp(s, x, 702, labels[i][0], labels[i][1])
        s.text(x, 742, subs[i], 11.5, PAPER, "middle", family=HANDW, weight="700")
    # ink pad
    s.rect(1094, 640, 150, 112, "#000", 8, op=0.35, extra='transform="translate(5 7)"')
    s.rect(1094, 640, 150, 112, "#4A4F52", 8, INK, 1.5)
    s.rect(1106, 652, 126, 88, "#243A5A", 4, INK, 1)
    s.text(1169, 702, "ink", 15, "#9DB4D6", "middle", family=HANDW)

    # ---- the stamp in hand, above the slip
    s.ellipse(860, 322, 56, 12, "#000", op=0.3)
    hand(s, 808, 176, 1.25, -14, sleeve=False)
    stamp(s, 846, 300, "WE PROMISE", "#2F6B4B", -10)
    s.path("M716 650 C 740 520, 800 420, 836 330", None, PAPER, 2, op=0.7, extra='stroke-dasharray="3 9"')

    # ---- designer notes, on an index card
    X, Y = 990, 240
    s.rect(X, Y, 256, 372, "#FFFFFF", 2, INK, 1.2)
    s.line(X, Y + 34, X + 256, Y + 34, "#E88", 1.2)
    s.text(X + 16, Y + 25, "What changes", 17, INK, weight="700")
    notes = [("1", ["Each complaint prints", "as a slip of paper."]),
             ("2", ["You answer by inking a", "stamp and pressing it", "on the slip."]),
             ("3", ["The needle is their", "patience. In the green:", "no concession."]),
             ("4", ["A stamp used twice", "prints fainter: the", "repeat penalty."])]
    y = Y + 50
    for nn, ts in notes:
        s.circle(X + 26, y + 11, 11, INK)
        s.text(X + 26, y + 16, nn, 13, "#FFFFFF", "middle", "700")
        s.lines(X + 48, y + 14, ts, 13.5, 18, fill=INK)
        y += len(ts) * 18 + 20
    s.lines(X + 16, Y + 344, ["Same rules: four answers,", "three exchanges, same scoring."], 12, 15, fill=INK, weight="700")
    s.save("desk-call.svg")


main()
call()
