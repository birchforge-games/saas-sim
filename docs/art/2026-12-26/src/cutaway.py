"""Direction A, "The Cutaway": a bright isometric dollhouse office. Writes cutaway-main.svg and cutaway-call.svg."""
from lib import Svg

FONT = "'Trebuchet MS','Segoe UI',Verdana,sans-serif"
INK = "#22304A"
BG = "#E4EDF1"
WALL_L, WALL_R = "#BFE0D6", "#D5EDE5"
FLOOR, PLANK = "#EBD3A8", "#D9BD8B"
WOOD, WOOD_D, WOOD_DD = "#D9A066", "#B97F48", "#9A6638"
PRODUCT, SALES, CS, OPS = "#3D7DD8", "#F0553A", "#2BB58A", "#F2B01E"
WHITE = "#FFFFFF"
GOOD, BAD = "#1E9E6A", "#D8432E"
W, H = 1280, 800


def shade(c, f):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))


def card(s, x, y, w, h, fill=WHITE, rx=12, off=5):
    """A chunky toy-like card: hard offset shadow and a thick outline."""
    s.rect(x + off, y + off, w, h, INK, rx, op=0.9)
    s.rect(x, y, w, h, fill, rx, INK, 3)


def coffee(s, x, y, r=22, ghost=False):
    if ghost:
        s.circle(x, y, r, None, INK, 2.5, op=0.45, extra='stroke-dasharray="5 5"')
        return
    s.circle(x + 3, y + 4, r, INK, op=0.9)
    s.circle(x, y, r, "#FFF6E3", INK, 3)
    s.path("M%.1f %.1f q14 0 14 9 q0 9 -14 9" % (x + r * 0.5, y - 9), None, INK, 4)
    s.circle(x, y, r * 0.62, "#6B3F22", INK, 2.5)
    s.path("M%.1f %.1f q5 -5 10 0" % (x - 8, y - 2), None, "#C89B6E", 2.5)


def hand(s, x, y, sc=1.0):
    s.g("translate(%.1f %.1f) scale(%s)" % (x, y, sc))
    s.path("M0 0 q-4 -16 4 -18 q7 -1 8 8 l1 -12 q1 -7 7 -6 q5 1 5 7 l0 10 q2 -8 8 -6 q4 2 4 8 l-1 10 q4 -5 8 -2 q3 3 1 9 l-6 20 q-4 12 -18 12 q-14 0 -18 -12 z",
           "#FFFFFF", INK, 3)
    s.end()


def pips(s, x, y, n, of, color):
    for i in range(of):
        s.circle(x + i * 15, y, 5.5, color if i < n else WHITE, INK, 2)


def note(s, n, x, y, ts, w=330):
    """Designer's note: numbered circle plus text."""
    s.circle(x + 13, y + 13, 13, INK)
    s.text(x + 13, y + 18, n, 15, WHITE, "middle", "700")
    s.lines(x + 36, y + 12, ts, 14.5, 19, fill=INK)


# ------------------------------------------------------------------ main screen
def main():
    s = Svg(W, H, FONT, "The Cutaway: main play screen mockup")
    s.rect(0, 0, W, H, BG)
    A = 36
    OX, OY = 468, 262
    WH = 4.0

    def iso(x, y, z=0):
        return (OX + (x - y) * A, OY + (x + y) * A / 2 - z * A)

    def box(x, y, z, w, d, h, c, stroke=INK, sw=2):
        top = [iso(x, y, z + h), iso(x + w, y, z + h), iso(x + w, y + d, z + h), iso(x, y + d, z + h)]
        left = [iso(x, y + d, z + h), iso(x + w, y + d, z + h), iso(x + w, y + d, z), iso(x, y + d, z)]
        right = [iso(x + w, y, z + h), iso(x + w, y + d, z + h), iso(x + w, y + d, z), iso(x + w, y, z)]
        s.poly(left, shade(c, 0.82), stroke, sw)
        s.poly(right, shade(c, 0.66), stroke, sw)
        s.poly(top, c, stroke, sw)

    def person(x, y, c, skin="#F2C9A0", headset=False, z=0):
        px, py = iso(x, y, z)
        s.ellipse(px, py, 13, 6, INK, op=0.25)
        s.rect(px - 10, py - 36, 20, 34, c, 10, INK, 2.5)
        s.circle(px, py - 45, 10.5, skin, INK, 2.5)
        s.circle(px - 3.5, py - 46, 1.5, INK)
        s.circle(px + 3.5, py - 46, 1.5, INK)
        if headset:
            s.path("M%.1f %.1f a11 11 0 0 1 22 0" % (px - 11, py - 46), None, INK, 3)
            s.rect(px - 14, py - 48, 5, 8, INK, 2)

    def tag(x, y, name, lv, color, sub, sub_c=INK, w=178, to=None):
        if to:
            s.line(x + w / 2, y + 25, to[0], to[1], INK, 2.5)
            s.circle(to[0], to[1], 4, INK)
        card(s, x, y, w, 50, WHITE, 10, 4)
        s.rect(x, y, 12, 50, color, 0, extra='clip-path="inset(0 round 10px 0 0 10px)"')
        s.rect(x, y, w, 50, None, 10, INK, 3)
        s.text(x + 22, y + 20, name, 13.5, INK, weight="700")
        pips(s, x + 28, y + 35, lv, 5, color)
        s.text(x + w - 10, y + 39, sub, 12, sub_c, "end", "700")

    # walls
    s.poly([iso(0, 0, 0), iso(0, 10, 0), iso(0, 10, WH), iso(0, 0, WH)], WALL_L, INK, 3)
    s.poly([iso(0, 0, 0), iso(10, 0, 0), iso(10, 0, WH), iso(0, 0, WH)], WALL_R, INK, 3)
    # floor with planks
    s.poly([iso(0, 0), iso(10, 0), iso(10, 10), iso(0, 10)], FLOOR, INK, 3)
    for i in range(1, 10):
        a, b = iso(i, 0), iso(i, 10)
        s.line(a[0], a[1], b[0], b[1], PLANK, 1.5)
    # slab under the floor (the cutaway edge)
    s.poly([iso(0, 10), iso(10, 10), iso(10, 10, -0.35), iso(0, 10, -0.35)], shade(FLOOR, 0.8), INK, 3)
    s.poly([iso(10, 0), iso(10, 10), iso(10, 10, -0.35), iso(10, 0, -0.35)], shade(FLOOR, 0.66), INK, 3)
    # rug
    s.poly([iso(3.6, 3.4), iso(6.6, 3.4), iso(6.6, 6.2), iso(3.6, 6.2)], "#F6E7C8", INK, 2)
    s.poly([iso(3.9, 3.7), iso(6.3, 3.7), iso(6.3, 5.9), iso(3.9, 5.9)], None, SALES, 2, extra='stroke-dasharray="6 5"')

    # ---- left wall dressing (wall-local pixels: p right along the wall, q down)
    s.g("matrix(1 -0.5 0 1 %.1f %.1f)" % (OX - 10 * A, OY + 5 * A - WH * A))
    # whiteboard (Product)
    s.rect(196, 26, 120, 70, WHITE, 4, INK, 2.5)
    s.text(204, 42, "ROADMAP", 10, INK, weight="700")
    for i, c in enumerate(["#FFE06B", "#FFE06B", "#9AD0FF", "#FFB3A6", "#9AD0FF", "#B8E6A8"]):
        s.rect(204 + (i % 3) * 36, 50 + (i // 3) * 21, 28, 16, c, 1, INK, 1)
    # calendar
    s.rect(128, 30, 46, 54, WHITE, 3, INK, 2.5)
    s.rect(128, 30, 46, 15, SALES, 3, INK, 2.5)
    s.text(151, 71, "Q2", 22, INK, "middle", "700")
    s.text(151, 98, "of 6", 11, INK, "middle", "700")
    # Series A door
    s.rect(24, 44, 74, 100, "#7A5A3C", 4, INK, 3)
    s.rect(32, 52, 58, 40, "#8E6B48", 2, INK, 1.5)
    s.rect(32, 98, 58, 40, "#8E6B48", 2, INK, 1.5)
    s.circle(88, 96, 3.5, "#FFD76A", INK, 1.5)
    s.rect(10, 8, 102, 30, INK, 6)
    s.text(61, 21, "SERIES A", 11, WHITE, "middle", "700", ls=1.5)
    for i, c in enumerate([BAD, GOOD, BAD, GOOD]):
        s.circle(28 + i * 22, 30, 4.5, c, WHITE, 1.2)
    s.end()
    # ---- right wall dressing
    s.g("matrix(1 0.5 0 1 %.1f %.1f)" % (OX, OY - WH * A))
    # funnel poster (Sales)
    s.rect(96, 22, 74, 74, WHITE, 3, INK, 2.5)
    s.poly([(106, 34), (160, 34), (144, 54), (122, 54)], SALES, INK, 1.5)
    s.poly([(122, 57), (144, 57), (138, 72), (128, 72)], "#F88D78", INK, 1.5)
    s.rect(128, 75, 10, 12, "#FCC2B6", 0, INK, 1.5)
    # the board, framed
    s.rect(214, 16, 84, 88, "#C9A227", 3, INK, 2.5)
    s.rect(222, 24, 68, 62, "#EFE7D6", 0, INK, 1.5)
    for i, c in enumerate(["#55607A", "#7A5560", "#557A66"]):
        s.rect(228 + i * 20, 56, 16, 30, c, 6, INK, 1.5)
        s.circle(236 + i * 20, 48, 7, "#EBC3A0", INK, 1.5)
        s.line(233 + i * 20, 51, 239 + i * 20, 51, INK, 1.5)
    s.text(256, 99, "THE BOARD", 9.5, INK, "middle", "700", ls=1)
    # window
    s.rect(312, 30, 40, 60, "#BDE3F5", 3, INK, 2.5)
    s.line(332, 30, 332, 90, INK, 2)
    s.end()

    # ---- furniture, drawn back to front
    items = []

    def add(depth, fn):
        items.append((depth, fn))

    # water cooler = cash (back corner)
    def cooler():
        box(0.45, 0.45, 0, 0.9, 0.9, 1.1, "#E9EEF2")
        px, py = iso(0.9, 0.9, 1.1)
        s.rect(px - 17, py - 62, 34, 60, "#DDF2FB", 12, INK, 2.5)
        s.rect(px - 17, py - 44, 34, 42, "#5BB8E8", 0, extra='clip-path="inset(0 round 0 0 12px 12px)"')
        s.rect(px - 17, py - 62, 34, 60, None, 12, INK, 2.5)
        for q in (-30, -16):
            s.line(px - 17, py + q, px - 8, py + q, INK, 1.5, extra='stroke-dasharray="3 2"')
    add(1.8, cooler)

    # Product bench on the left wall
    def product():
        box(0.4, 1.6, 0, 1.3, 3.4, 1.0, WOOD)
        box(0.5, 2.0, 1.0, 0.15, 0.9, 0.7, "#2B3A55")
        box(0.5, 3.5, 1.0, 0.15, 0.9, 0.7, "#2B3A55")
        # tech debt: a pile of boxes and cable
        box(0.5, 5.4, 0, 0.8, 0.8, 0.6, "#C9A77A")
        box(0.65, 5.5, 0.6, 0.5, 0.5, 0.45, "#B8936A")
        a = iso(1.5, 6.3)
        s.path("M%.1f %.1f q12 -22 26 -6 q10 12 22 -4" % (a[0] - 20, a[1] - 4), None, INK, 2.5)
        person(2.2, 2.6, PRODUCT)
        person(2.2, 4.1, PRODUCT, "#C68E5E")
    add(5.4, product)

    # Sales desk on the right wall
    def sales():
        box(1.9, 0.4, 0, 3.6, 1.2, 1.0, WOOD)
        for x in (2.3, 3.5, 4.6):
            box(x, 0.6, 1.0, 0.45, 0.35, 0.18, SALES)
        person(2.5, 2.1, SALES, "#8D5B3A")
        person(3.7, 2.1, SALES)
        person(4.8, 2.1, SALES, "#EBC3A0")
        # the bell
        px, py = iso(5.6, 0.7, 1.0)
        box(5.4, 0.5, 0, 0.5, 0.5, 1.0, shade(WOOD, 0.9))
        s.path("M%.1f %.1f a12 12 0 0 1 24 0 z" % (px - 14, py - 6), "#FFD76A", INK, 2.5)
        s.circle(px - 2, py - 20, 3, "#FFD76A", INK, 2)
    add(4.6, sales)

    # Ops: coffee counter on the right wall, filing cabinet, one desk
    def ops():
        box(6.4, 0.4, 0, 1.8, 0.9, 1.0, "#E9EEF2")
        box(6.7, 0.5, 1.0, 0.6, 0.55, 0.8, "#3B4662")
        box(8.5, 0.4, 0, 0.9, 0.9, 2.1, OPS)
        px, py = iso(9.4, 0.85, 1.05)
        for dz in (0, 0.7, 1.4):
            a, b = iso(9.4, 0.5, 0.35 + dz), iso(9.4, 1.2, 0.35 + dz)
            s.line(a[0], a[1], b[0], b[1], INK, 2)
        box(7.2, 2.6, 0, 1.9, 1.1, 1.0, WOOD)
        box(7.5, 2.8, 1.0, 0.7, 0.5, 0.12, WHITE)
        person(8.2, 4.1, OPS, "#C68E5E")
    add(8.0, ops)

    # Customer Success desk, front left, and the NPS plant
    def cs():
        box(1.9, 6.5, 0, 2.6, 1.1, 1.0, WOOD)
        box(2.3, 6.7, 1.0, 0.9, 0.15, 0.6, "#2B3A55")
        box(3.4, 6.7, 1.0, 0.9, 0.15, 0.6, "#2B3A55")
        person(2.8, 8.0, CS, headset=True)
        person(3.9, 8.0, CS, "#8D5B3A", headset=True)
        box(5.0, 7.3, 0, 0.6, 0.6, 0.55, "#C8634A")
        px, py = iso(5.3, 7.6, 0.55)
        for dx, dy, rx, ry in ((-10, -18, 9, 16), (9, -20, 9, 18), (0, -30, 8, 18)):
            s.ellipse(px + dx, py + dy, rx, ry, "#3FA963", INK, 2)
    add(13.0, cs)

    # the founder, mid-floor
    def founder():
        person(7.4, 7.4, "#6B4FA8")
        px, py = iso(7.4, 7.4)
        s.text(px, py + 20, "you", 12, INK, "middle", "700")
    add(14.8, founder)

    for _, fn in sorted(items, key=lambda t: t[0]):
        fn()

    # ---- station tags
    px, py = iso(1.0, 3.3, 1.7)
    tag(px - 250, py - 160, "PRODUCT", 2, PRODUCT, "tech debt 20", w=200, to=(px - 60, py - 40))
    px, py = iso(3.7, 1.0, 1.2)
    tag(px + 40, py - 170, "SALES & MARKETING", 3, SALES, "", w=186, to=(px + 30, py - 40))
    px, py = iso(3.2, 7.0, 1.6)
    tag(60, 540, "CUSTOMER SUCCESS", 2, CS, "NPS 50", w=200, to=(px - 10, py + 44))
    px, py = iso(8.0, 3.1, 1.2)
    tag(676, 520, "OPS", 1, OPS, "skipped 1 qtr", BAD, w=200, to=(px - 20, py + 50))
    # cash tag on the cooler
    px, py = iso(0.9, 0.9, 1.1)
    card(s, px - 58, py - 112, 116, 40, "#EAF7FF", 8, 3)
    s.text(px, py - 96, "CASH", 10, INK, "middle", "700", ls=1.5)
    s.text(px, py - 80, "$1,420,000", 14, INK, "middle", "700")
    s.line(px, py - 72, px, py - 62, INK, 2.5)

    # ---- HUD
    s.text(40, 46, "SaaS Sim", 30, INK, weight="700")
    s.text(40, 68, "Manage the business. Survive the shareholders.", 13, INK, op=0.75)
    hud = [("QUARTER", "2 of 6", INK), ("RUNWAY", "26 months", GOOD), ("ARR", "$310K", INK), ("SERIES A NEEDS", "$1.2M ARR", INK)]
    x = 400
    for lab, val, c in hud:
        card(s, x, 22, 150, 54, WHITE, 12, 4)
        s.text(x + 14, 42, lab, 10.5, INK, weight="700", ls=1.2, extra='opacity="0.7"')
        s.text(x + 14, 65, val, 19, c, weight="700")
        x += 166
    # ---- right panel: the plan clipboard
    X = 908
    card(s, X, 108, 336, 300, "#FFFDF6", 14)
    s.rect(X + 118, 96, 100, 26, "#8D99AE", 6, INK, 3)
    s.text(X + 20, 150, "Quarter 2 plan", 20, INK, weight="700")
    s.text(X + 20, 170, "What this quarter should look like.", 12.5, INK, op=0.75)
    rows = [("New bookings", "+$11,200 MRR", GOOD), ("Lost to churn", "-$2,100 MRR", BAD), ("Spend", "$58,400 a month", INK), ("Runway after", "24 months", INK)]
    for i, (a, b, c) in enumerate(rows):
        y = 204 + i * 34
        s.line(X + 20, y + 10, X + 316, y + 10, "#D8D2C2", 1.5)
        s.text(X + 20, y, a, 14.5, INK)
        s.text(X + 316, y, b, 14.5, c, "end", "700")
    s.lines(X + 20, 350, ["The forecast already includes the usual", "shortfall. Plans rarely survive the quarter."], 12.5, 17, fill=INK, op=0.8)
    # gate card
    card(s, X, 426, 336, 214, WHITE, 14)
    s.text(X + 20, 456, "The Series A door", 18, INK, weight="700")
    s.text(X + 20, 475, "Opens at the end of Q6 if all four are green.", 12.5, INK, op=0.75)
    gate = [("ARR", "$310K of $1.2M", False), ("Growth", "22% of 15%", True), ("NRR", "96% of 100%", False), ("Investor confidence", "63 of 50", True)]
    for i, (a, b, ok) in enumerate(gate):
        y = 506 + i * 32
        s.circle(X + 30, y - 5, 9, GOOD if ok else BAD, INK, 2.5)
        s.text(X + 30, y - 1, "✓" if ok else "✗", 11, WHITE, "middle", "700")
        s.text(X + 50, y, a, 14.5, INK, weight="700")
        s.text(X + 316, y, b, 13.5, INK, "end")
    # run button
    s.rect(X + 6, 668, 336, 62, INK, 16)
    s.rect(X, 660, 336, 62, SALES, 16, INK, 3)
    s.text(X + 168, 699, "Run the quarter  ▶", 22, WHITE, "middle", "700")
    s.text(X + 168, 752, "Mockup. Numbers are examples.", 11.5, INK, "middle", op=0.6)

    # ---- bottom tray: three coffees
    card(s, 60, 672, 800, 100, "#FFFDF6", 16)
    s.text(84, 708, "3 coffees this quarter", 19, INK, weight="700")
    s.lines(84, 730, ["Drag one to a team to level it up. Levels are permanent.", "A team that gets no coffee for two quarters slips a level."], 12.5, 17, fill=INK, op=0.8)
    coffee(s, 520, 722)
    coffee(s, 584, 722)
    coffee(s, 648, 722, ghost=True)
    s.rect(730, 702, 104, 40, WHITE, 10, INK, 2.5)
    s.text(782, 728, "Take back", 14, INK, "middle", "700")
    # the dragged coffee on its way to Product
    tx, ty = iso(2.4, 3.3, 0.4)
    s.path("M648 700 C 600 560, 420 520, %.1f %.1f" % (tx + 30, ty + 20), None, INK, 2.5, extra='stroke-dasharray="3 8"')
    coffee(s, tx + 26, ty + 6)
    hand(s, tx + 30, ty + 30, 0.95)
    card(s, tx - 30, ty + 84, 196, 46, PRODUCT, 10, 3)
    s.text(tx - 18, ty + 103, "Product 2 → 3", 14, WHITE, weight="700")
    s.text(tx - 18, ty + 120, "tech debt -3, more word of mouth", 10.8, WHITE)
    s.save("cutaway-main.svg")


# ------------------------------------------------------------------ the call
def call():
    s = Svg(W, H, FONT, "The Cutaway: the persuasion call as a hands-on minigame")
    s.rect(0, 0, W, H, "#CFE8DF")
    s.rect(0, 0, W, 40, shade("#CFE8DF", 0.93))
    # desk
    s.rect(0, 560, W, 240, WOOD)
    s.rect(0, 560, W, 14, WOOD_D)
    s.line(0, 560, W, 560, INK, 3)
    for y in (640, 712):
        s.line(0, y, W, y, WOOD_D, 1.5, op=0.6)
    s.text(40, 28, "FIREDRILL · CUSTOMER · AT THE CUSTOMER SUCCESS DESK", 12.5, INK, weight="700", ls=1.5)

    # monitor
    MX, MY, MW, MH = 60, 64, 600, 404
    s.rect(MX + 250, MY + MH, 100, 60, "#55607A", 0, INK, 3)
    s.rect(MX + 190, MY + MH + 52, 220, 20, "#55607A", 8, INK, 3)
    s.rect(MX + 7, MY + 7, MW, MH, INK, 18)
    s.rect(MX, MY, MW, MH, "#2B3A55", 18, INK, 3)
    SX, SY, SW, SH = MX + 18, MY + 18, MW - 36, MH - 74
    s.rect(SX, SY, SW, SH, "#F4F7EC", 6, INK, 2.5)
    # the customer's background: a spreadsheet, row 14 in red
    s.raw('<clipPath id="scr"><rect x="%d" y="%d" width="%d" height="%d" rx="6"/></clipPath><g clip-path="url(#scr)">' % (SX, SY, SW, SH))
    for i in range(1, 14):
        s.line(SX, SY + i * 26, SX + SW, SY + i * 26, "#C9D3BD", 1.5)
    for i in range(1, 8):
        s.line(SX + i * 76, SY, SX + i * 76, SY + SH, "#C9D3BD", 1.5)
    s.rect(SX, SY + 26 * 3, SW, 26, "#F9C9BF")
    s.text(SX + 10, SY + 26 * 3 + 18, "14", 13, BAD, weight="700")
    s.text(SX + 86, SY + 26 * 3 + 18, "your invoice", 13, BAD, weight="700")
    s.text(SX + 470, SY + 26 * 3 + 18, "too much", 13, BAD, weight="700")
    # the Bean Counter
    cx = SX + SW / 2
    s.rect(cx - 120, SY + 232, 240, 160, "#55607A", 60, INK, 3)
    s.poly([(cx - 16, SY + 236), (cx + 16, SY + 236), (cx + 10, SY + 330), (cx, SY + 344), (cx - 10, SY + 330)], BAD, INK, 2.5)
    s.rect(cx - 26, SY + 196, 52, 50, "#EBC3A0", 10, INK, 3)
    s.circle(cx, SY + 150, 74, "#EBC3A0", INK, 3)
    s.path("M%.1f %.1f a76 76 0 0 1 152 0 z" % (cx - 76, SY + 132), "#2E7D5B", INK, 3)   # visor band
    s.path("M%.1f %.1f q88 -34 176 0 q-88 22 -176 0 z" % (cx - 88, SY + 134), "#48B583", INK, 3)
    for dx in (-30, 30):
        s.circle(cx + dx, SY + 164, 21, "#FFFFFF", INK, 3.5)
        s.circle(cx + dx + 3, SY + 166, 5, INK)
    s.line(cx - 9, SY + 164, cx + 9, SY + 164, INK, 3.5)
    s.path("M%.1f %.1f q18 -10 36 0" % (cx - 18, SY + 204), None, INK, 3.5)
    s.raw("</g>")
    s.rect(SX, SY, SW, SH, None, 6, INK, 2.5)
    s.rect(SX + 12, SY + SH - 40, 260, 28, INK, 6, op=0.88)
    s.text(SX + 24, SY + SH - 21, "Your biggest customer · renews in 9 days", 12, WHITE, weight="700")
    # patience hardware in the bezel
    BX, BY = MX + 24, MY + MH - 44
    s.text(BX, BY + 2, "THEIR PATIENCE", 10.5, "#CFE8DF", weight="700", ls=1.5)
    for i in range(9):
        lit = i < 3
        s.rect(BX + i * 40, BY + 10, 34, 16, "#FFC94A" if lit else "#3F4E6C", 4, INK, 2)
    s.line(BX + 6 * 40 - 3, BY + 4, BX + 6 * 40 - 3, BY + 32, "#6BE675", 4)
    s.text(BX + 6 * 40 + 6, BY + 2, "PAST HERE: NO CONCESSION", 10.5, "#6BE675", weight="700", ls=1)
    for i in range(3):
        s.circle(MX + MW - 80 + i * 22, BY + 18, 7, "#FFFFFF" if i == 0 else "#3F4E6C", INK, 2)
    s.text(MX + MW - 58, BY + 2, "1 OF 3", 10.5, "#CFE8DF", "middle", "700", ls=1.5)
    # CS lead's sticky note
    s.g("rotate(5 640 110)")
    s.rect(604, 72, 150, 104, "#FFE06B", 2, INK, 2.5)
    s.lines(616, 98, ["It's price.", "It is only", "ever price."], 16, 21, fill=INK, weight="700", family="'Segoe Print','Bradley Hand','Comic Sans MS',cursive")
    s.text(742, 168, "- your CS lead", 10.5, INK, "end")
    s.end()

    # speech bubble
    card(s, 690, 206, 310, 150, WHITE, 18)
    s.poly([(692, 262), (662, 276), (692, 290)], WHITE, INK, 3)
    s.rect(690, 258, 6, 36, WHITE)
    s.lines(712, 242, ["“I've got your invoice open in", "one tab and your competitor's", "in another. Guess which tab", "is smaller.”"], 17, 25, fill=INK, weight="700")

    # drop zone under the camera
    s.rect(120, 574, 340, 70, None, 14, INK, 3, op=0.55, extra='stroke-dasharray="10 8"')
    s.text(290, 616, "Slide your answer under the camera", 15, INK, "middle", "700", extra='opacity="0.65"')

    # the four props on the desk
    def plate(x, name, sub, c):
        card(s, x, 742, 180, 44, WHITE, 10, 3)
        s.rect(x, 742, 10, 44, c, 0, extra='clip-path="inset(0 round 10px 0 0 10px)"')
        s.rect(x, 742, 180, 44, None, 10, INK, 3)
        s.text(x + 20, 761, name, 14, INK, weight="700")
        s.text(x + 20, 778, sub, 11.5, INK, extra='opacity="0.8"')

    # 1 sorry card
    s.g("rotate(-6 150 690)")
    s.rect(96, 656, 112, 76, "#FFFFFF", 4, INK, 3)
    s.line(152, 656, 152, 732, INK, 1.5, op=0.4)
    s.text(124, 690, "so", 20, PRODUCT, "middle", "700")
    s.text(180, 690, "rry", 20, PRODUCT, "middle", "700")
    s.circle(152, 712, 7, "#FFB3A6", INK, 2)
    s.end()
    plate(60, "APOLOGIZE", "The sorry card. No excuses.", PRODUCT)
    # 2 calendar page
    s.g("rotate(4 370 690)")
    s.rect(322, 650, 92, 84, WHITE, 4, INK, 3)
    s.rect(322, 650, 92, 22, GOOD, 4, INK, 3)
    s.text(368, 666, "FIXED BY", 10.5, WHITE, "middle", "700", ls=1)
    s.text(368, 712, "14", 34, INK, "middle", "700")
    s.end()
    plate(280, "PROMISE", "A date. In writing.", GOOD)
    # 3 coupon: lifted, being dragged
    s.rect(548, 668, 120, 62, None, 6, INK, 2.5, op=0.4, extra='stroke-dasharray="5 5"')
    plate(500, "DISCOUNT", "Costs $5K every time.", OPS)
    # 4 rubber chicken
    s.g("rotate(-18 820 690)")
    s.ellipse(812, 694, 54, 24, "#FFD23F", INK, 3)
    s.circle(872, 676, 18, "#FFD23F", INK, 3)
    s.poly([(888, 672), (908, 678), (888, 684)], "#F28C28", INK, 2.5)
    s.path("M862 660 q4 -12 10 -2 q6 -10 10 2 z", BAD, INK, 2.5)
    s.circle(876, 672, 2.5, INK)
    s.path("M762 690 l-22 -8 M762 698 l-24 4", None, "#F28C28", 4)
    s.end()
    plate(720, "JOKE", "The rubber chicken. Risky.", SALES)

    # dragged coupon + hand
    s.path("M608 668 L 600 650 M 520 606 L 474 606", None, INK, 2.5, extra='stroke-dasharray="3 8"')
    s.poly([(474, 598), (462, 606), (474, 614)], INK)
    s.g("translate(142 16) rotate(-10 440 590)")
    s.rect(386, 566, 124, 64, INK, 6, op=0.3)
    s.rect(378, 556, 124, 64, "#FFF3C9", 6, INK, 3, extra='stroke-dasharray="9 5"')
    s.text(440, 586, "10% OFF", 21, BAD, "middle", "700")
    s.text(440, 606, "this renewal", 11.5, INK, "middle")
    s.end()
    hand(s, 628, 622, 1.05)

    # designer notes
    X = 1032
    s.rect(X - 16, 60, 252, 480, "#FFFFFF", 14, INK, 3, op=0.92)
    s.text(X, 92, "What changes", 18, INK, weight="700")
    note(s, "1", X, 110, ["Tells are things you", "see: the visor, the", "spreadsheet, row 14."])
    note(s, "2", X, 192, ["You answer by sliding", "a prop under the", "camera, not by", "pressing a button."])
    note(s, "3", X, 294, ["Patience is a light bar", "on the monitor."])
    note(s, "4", X, 356, ["A prop used twice", "comes back creased:", "the repeat penalty,", "made visible."])
    s.lines(X, 462, ["Same rules as today:", "four answers, three", "exchanges, same scoring."], 13.5, 18, fill=INK, weight="700")
    s.save("cutaway-call.svg")


main()
call()
