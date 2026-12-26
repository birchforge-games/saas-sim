"""Tiny SVG writer shared by the three mockup generators.

Run each generator from this folder:  python cutaway.py ; python desk.py ; python nightshift.py
Each writes two .svg files into the parent folder. No dependencies beyond Python 3.
"""
import html
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def esc(s):
    return html.escape(str(s), quote=True)


class Svg:
    def __init__(self, w, h, font, title, crisp=False):
        self.w, self.h, self.font, self.title, self.crisp = w, h, font, title, crisp
        self.b = []

    def raw(self, s):
        self.b.append(s)
        return self

    def _st(self, fill, stroke, sw, op, extra):
        a = ' fill="%s"' % (fill if fill else "none")
        if stroke:
            a += ' stroke="%s" stroke-width="%s" stroke-linejoin="round"' % (stroke, sw)
            if "stroke-linecap" not in extra:
                a += ' stroke-linecap="round"'
        if op is not None:
            a += ' opacity="%s"' % op
        if extra:
            a += " " + extra
        return a

    def rect(self, x, y, w, h, fill, rx=0, stroke=None, sw=1, op=None, extra=""):
        return self.raw('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s"%s/>' % (x, y, w, h, rx, self._st(fill, stroke, sw, op, extra)))

    def circle(self, x, y, r, fill, stroke=None, sw=1, op=None, extra=""):
        return self.raw('<circle cx="%.1f" cy="%.1f" r="%.1f"%s/>' % (x, y, r, self._st(fill, stroke, sw, op, extra)))

    def ellipse(self, x, y, rx, ry, fill, stroke=None, sw=1, op=None, extra=""):
        return self.raw('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"%s/>' % (x, y, rx, ry, self._st(fill, stroke, sw, op, extra)))

    def poly(self, pts, fill, stroke=None, sw=1, op=None, extra=""):
        p = " ".join("%.1f,%.1f" % (x, y) for x, y in pts)
        return self.raw('<polygon points="%s"%s/>' % (p, self._st(fill, stroke, sw, op, extra)))

    def line(self, x1, y1, x2, y2, stroke, sw=1, op=None, extra=""):
        return self.raw('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (x1, y1, x2, y2, self._st(None, stroke, sw, op, extra)))

    def path(self, d, fill=None, stroke=None, sw=1, op=None, extra=""):
        return self.raw('<path d="%s"%s/>' % (d, self._st(fill, stroke, sw, op, extra)))

    def text(self, x, y, t, size=14, fill="#000", anchor="start", weight="400", family=None, extra="", ls=None, op=None):
        a = ' font-size="%s" fill="%s" text-anchor="%s" font-weight="%s"' % (size, fill, anchor, weight)
        if family:
            a += ' font-family="%s"' % esc(family)
        if ls is not None:
            a += ' letter-spacing="%s"' % ls
        if op is not None:
            a += ' opacity="%s"' % op
        if extra:
            a += " " + extra
        return self.raw('<text x="%.1f" y="%.1f"%s>%s</text>' % (x, y, a, esc(t)))

    def lines(self, x, y, ts, size=14, lh=None, **kw):
        lh = lh or size * 1.35
        for i, t in enumerate(ts):
            self.text(x, y + i * lh, t, size, **kw)
        return self

    def g(self, transform=None, extra=""):
        a = ""
        if transform:
            a += ' transform="%s"' % transform
        if extra:
            a += " " + extra
        return self.raw("<g%s>" % a)

    def end(self):
        return self.raw("</g>")

    def save(self, name):
        head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s" role="img"%s>\n<title>%s</title>\n' % (
            self.w, self.h, self.w, self.h, esc(self.font), ' shape-rendering="crispEdges"' if self.crisp else "", esc(self.title))
        p = os.path.normpath(os.path.join(OUT, name))
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(head + "\n".join(self.b) + "\n</svg>\n")
        print("wrote", p)
