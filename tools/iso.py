"""Draws the 2.5D (isometric) pictures on the site and puts them into the pages, as inline SVG.

Run from the site's root after adding a terminal app to terminu/index.html:

    python3 tools/iso.py

It redraws terminu (on the home page and the family page) with every app in terminu/index.html,
and Vorge and terminu-harness on the home page, replacing the <svg class="iso"> already there.

The picture: x runs right-down, y left-down, z up; one cell is U px. Faces: top lightest,
left middle, right darkest. Nothing is depth-sorted: things are drawn back to front.
"""
import math
import re

U = 40


def at(x, y, z=0.0):
    return ((x - y) * 0.866 * U, (x + y) * 0.5 * U - z * U)


def pts(*ps):
    return " ".join(f"{px:.1f},{py:.1f}" for px, py in ps)


class Scene:
    def __init__(self):
        self.parts = []
        self.xs, self.ys = [], []

    def _seen(self, *ps):
        for px, py in ps:
            self.xs.append(px)
            self.ys.append(py)

    def poly(self, ps, fill):
        self._seen(*ps)
        self.parts.append(f'<polygon points="{pts(*ps)}" fill="{fill}"/>')

    def box(self, x, y, z, w, d, h, top, left, right):
        self.poly([at(x, y + d, z), at(x + w, y + d, z), at(x + w, y + d, z + h), at(x, y + d, z + h)], left)
        self.poly([at(x + w, y, z), at(x + w, y + d, z), at(x + w, y + d, z + h), at(x + w, y, z + h)], right)
        self.poly([at(x, y, z + h), at(x + w, y, z + h), at(x + w, y + d, z + h), at(x, y + d, z + h)], top)

    def grid(self, x, y, z, w, d, colour):
        lines = []
        for i in range(1, int(w)):
            a, b = at(x + i, y, z), at(x + i, y + d, z)
            lines.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
        for j in range(1, int(d)):
            a, b = at(x, y + j, z), at(x + w, y + j, z)
            lines.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
        self.parts.append(f'<path d="{"".join(lines)}" stroke="{colour}" stroke-width="1" fill="none"/>')

    def on_top(self, x, y, z, inner):
        """Draw `inner` (SVG in cell units, 1 unit = U px) flat on the floor plane at height z."""
        ox, oy = at(x, y, z)
        self.parts.append(f'<g transform="matrix({.866 * U:.3f} {.5 * U:.3f} {-.866 * U:.3f} {.5 * U:.3f} {ox:.1f} {oy:.1f})">{inner}</g>')

    def on_left(self, x, y, z, inner):
        """Draw `inner` (cell units) on a left face whose top-left corner is (x, y, z); local y goes down."""
        ox, oy = at(x, y, z)
        self.parts.append(f'<g transform="matrix({.866 * U:.3f} {.5 * U:.3f} 0 {U} {ox:.1f} {oy:.1f})">{inner}</g>')

    def path(self, cells, z, colour, width, arrow=False):
        ps = [at(cx, cy, z) for cx, cy in cells]
        self._seen(*ps)
        d = "M" + "L".join(f"{px:.1f} {py:.1f}" for px, py in ps)
        self.parts.append(f'<path d="{d}" stroke="{colour}" stroke-width="{width}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
        if arrow:
            (x1, y1), (x2, y2) = ps[-2], ps[-1]
            n = math.hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / n, (y2 - y1) / n
            s = width * 2.2
            tip = (x2 + ux * s * 0.6, y2 + uy * s * 0.6)
            a = (x2 - ux * s + uy * s * 0.7, y2 - uy * s - ux * s * 0.7)
            b = (x2 - ux * s - uy * s * 0.7, y2 - uy * s + ux * s * 0.7)
            self.parts.append(f'<polygon points="{pts(tip, a, b)}" fill="{colour}"/>')

    def svg(self, label, pad=14):
        x0, x1 = min(self.xs) - pad, max(self.xs) + pad
        y0, y1 = min(self.ys) - pad, max(self.ys) + pad
        return (f'<svg class="iso" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" role="img" aria-label="{label}">'
                f'{"".join(self.parts)}</svg>')


def terminu(apps, base=""):
    """The family: a little screen per app, each showing the app's icon, all on one base with the family's name."""
    cols = 4
    rows = math.ceil(len(apps) / cols)
    w, d, h = 0.9, 0.6, 0.9
    W, D = 0.4 + (cols - 1) * 1.15 + w + 0.45, rows * 1.7 + 0.3
    s = Scene()
    s.box(0, 0, 0, W, D, 0.45, "#2b3a4f", "#22303f", "#1a2531")
    s.grid(0, 0, 0.45, W, D, "#34455d")
    s.on_left(0, D, 0.45, '<text x="0.3" y="0.36" font-size="0.3" font-weight="800" fill="#9be9a8" font-family="var(--mono)">terminu</text>')
    for i, app in enumerate(apps):
        # Rows far enough apart that every screen shows.
        x, y = 0.4 + (i % cols) * 1.15, 0.5 + (i // cols) * 1.7
        s.box(x, y, 0.45, w, d, h, "#3f5a47", "#2f4637", "#24372b")
        s.on_left(x, y + d, 0.45 + h, '<rect x="0.03" y="0.03" width="0.84" height="0.84" rx="0.05" fill="#000"/>'
                  f'<image href="{base}icons/{app}.svg" x="0.06" y="0.06" width="0.78" height="0.78"/>')
    return s.svg("terminu: terminal apps standing together on one base")


def vorge():
    """What goes into a film (a recording, a terminal, narration, subtitles) flowing into one film."""
    s = Scene()
    s.box(0, 0, -0.3, 7, 5, 0.3, "#1c2331", "#141a25", "#0f141d")
    s.grid(0, 0, 0, 7, 5, "#2a3446")
    inputs = [(0.4, 0.2), (0.4, 1.4), (0.4, 2.6), (0.4, 3.8)]
    # Paths first, so they run under the blocks.
    for x, y in inputs:
        s.path([(x + 0.8, y + 0.4), (3.0, y + 0.4), (3.0, 2.65)], 0.02, "#8fb0ff", 4)
    s.path([(3.0, 2.65), (4.2, 2.65)], 0.02, "#8fb0ff", 4, arrow=True)
    glyphs = [
        # a recording: a little window
        '<rect x="0.08" y="0.08" width="0.44" height="0.44" rx="0.04" fill="#cfd8ea"/><rect x="0.08" y="0.08" width="0.44" height="0.1" fill="#8fb0ff"/>',
        # a terminal: a prompt
        '<rect x="0.08" y="0.08" width="0.44" height="0.44" rx="0.04" fill="#0d1117"/><path d="M0.15 0.22L0.25 0.3L0.15 0.38M0.28 0.42H0.42" stroke="#9be9a8" stroke-width="0.04" fill="none"/>',
        # narration: a waveform
        '<path d="M0.1 0.3V0.3M0.18 0.2V0.4M0.26 0.12V0.48M0.34 0.22V0.38M0.42 0.16V0.44M0.5 0.26V0.34" stroke="#8fb0ff" stroke-width="0.05" stroke-linecap="round"/>',
        # subtitles: two caption lines
        '<rect x="0.08" y="0.3" width="0.44" height="0.08" rx="0.03" fill="#eceef2"/><rect x="0.15" y="0.42" width="0.3" height="0.07" rx="0.03" fill="#eceef2"/>',
    ]
    for (x, y), g in zip(inputs, glyphs):
        s.box(x, y, 0, 0.8, 0.8, 0.5, "#3a4256", "#2d3445", "#232937")
        s.on_top(x, y, 0.5, f'<g transform="scale(1.333)">{g}</g>')
    # The film: a bigger block with a play button.
    s.box(4.3, 1.7, 0, 1.9, 1.9, 1.0, "#7ea6f5", "#5b8def", "#4570c9")
    s.on_top(4.3, 1.7, 1.0, '<circle cx="0.95" cy="0.95" r="0.5" fill="#ffffff" fill-opacity="0.92"/>'
             '<path d="M0.82 0.72L1.2 0.95L0.82 1.18Z" fill="#4570c9"/>')
    s.on_left(4.3, 3.6, 1.0, '<text x="0.18" y="0.62" font-size="0.36" font-weight="800" fill="#ffffff" font-family="var(--mono)">film.mp4</text>')
    return s.svg("Vorge: a recording, a terminal, narration and subtitles flowing into one film")


def harness():
    """terminu-harness: the design, the Go library and Claude Code flowing into a new terminal app."""
    s = Scene()
    s.box(0, 0, -0.3, 7, 5, 0.3, "#1c2331", "#141a25", "#0f141d")
    s.grid(0, 0, 0, 7, 5, "#2a3446")
    s.on_left(0, 5, 0, '<text x="0.3" y="0.25" font-size="0.27" font-weight="800" fill="#9be9a8" font-family="var(--mono)">terminu-harness</text>')
    inputs = [(0.4, 0.4), (0.4, 2.0), (0.4, 3.6)]
    # Paths first, so they run under the blocks.
    for x, y in inputs:
        s.path([(x + 0.9, y + 0.45), (3.2, y + 0.45), (3.2, 2.45)], 0.02, "#9be9a8", 4)
    s.path([(3.2, 2.45), (4.15, 2.45)], 0.02, "#9be9a8", 4, arrow=True)
    tops = [
        # the design: a page of rules
        (("#3a4256", "#2d3445", "#232937"), '<rect x="0.17" y="0.12" width="0.56" height="0.66" rx="0.04" fill="#eceef2"/>'
         '<path d="M0.27 0.28H0.63M0.27 0.4H0.63M0.27 0.52H0.55M0.27 0.64H0.5" stroke="#8e98ad" stroke-width="0.04" stroke-linecap="round"/>'),
        # the library, in Go
        (("#3a4256", "#2d3445", "#232937"), '<text x="0.45" y="0.6" font-size="0.42" font-weight="800" text-anchor="middle" fill="#00add8" font-family="var(--display)">Go</text>'),
        # Claude Code: a spark
        (("#e8987a", "#d97757", "#b85f42"), '<path d="M0.45 0.12L0.52 0.38L0.78 0.45L0.52 0.52L0.45 0.78L0.38 0.52L0.12 0.45L0.38 0.38Z" fill="#fff"/>'),
    ]
    for (x, y), (faces, glyph) in zip(inputs, tops):
        s.box(x, y, 0, 0.9, 0.9, 0.5, *faces)
        s.on_top(x, y, 0.5, glyph)
    # The new app: a terminal showing a terminu screen (panels with tabs, a picked row, the keys along the bottom).
    x, y, w, d, h = 4.3, 1.6, 2.16, 0.9, 1.9
    s.box(x, y, 0, w, d, h, "#3f5a47", "#2f4637", "#24372b")
    s.on_left(x, y + d, h, f'<g transform="scale(1.27)">{terminu_screen()}</g>')
    return s.svg("terminu-harness: the design, the Go library and Claude Code flowing into a new terminu app")


def terminu_screen():
    """A terminu app's screen, in cell units on a 1.7 x 1.5 face: two panels, the left one in focus."""
    blue, dim, gold = "#8fb0ff", "#4d5a7a", "#f2b753"
    parts = ['<rect x="0.1" y="0.1" width="1.5" height="1.2" rx="0.06" fill="#11131c"/>']
    # Panels: the focused one in bright blue, a tab on each border.
    for px, pw, colour in ((0.17, 0.52, blue), (0.75, 0.78, dim)):
        parts.append(f'<rect x="{px}" y="0.24" width="{pw}" height="0.86" rx="0.02" fill="none" stroke="{colour}" stroke-width="0.025"/>')
        parts.append(f'<rect x="{px + 0.04}" y="0.205" width="0.2" height="0.07" rx="0.015" fill="{colour}"/>')
    # The left panel's list, one row picked.
    for i in range(6):
        ry = 0.35 + i * 0.11
        if i == 2:
            parts.append(f'<rect x="0.2" y="{ry - 0.035:.3f}" width="0.46" height="0.09" rx="0.01" fill="#cfd8ea"/>')
            parts.append(f'<rect x="0.24" y="{ry:.3f}" width="0.3" height="0.025" fill="#11131c"/>')
        else:
            parts.append(f'<rect x="0.24" y="{ry:.3f}" width="{0.34 - (i % 3) * 0.06:.2f}" height="0.025" fill="#7d869a"/>')
    # The right panel: what the picked row holds.
    for i in range(7):
        ry = 0.35 + i * 0.1
        parts.append(f'<rect x="0.82" y="{ry:.3f}" width="{0.62 - (i * 37 % 5) * 0.07:.2f}" height="0.025" fill="#5d6577"/>')
    # The keys along the bottom, in gold: Space menu, ? help, q quit.
    kx = 0.17
    for key, word in ((0.1, 0.16), (0.04, 0.13), (0.04, 0.13)):
        parts.append(f'<rect x="{kx:.2f}" y="1.17" width="{key}" height="0.04" rx="0.01" fill="{gold}"/>')
        parts.append(f'<rect x="{kx + key + 0.03:.2f}" y="1.17" width="{word}" height="0.04" rx="0.01" fill="#5d6577"/>')
        kx += key + word + 0.1
    return "".join(parts)


def put(page, label, svg):
    """Replace the <svg class="iso"> whose label starts with `label` in `page`."""
    html = open(page, encoding="utf-8").read()
    i = html.index(f'<svg class="iso"', html.index(f'aria-label="{label}') - 200)
    j = html.index("</svg>", i) + len("</svg>")
    open(page, "w", encoding="utf-8").write(html[:i] + svg + html[j:])


if __name__ == "__main__":
    family = open("terminu/index.html", encoding="utf-8").read()
    apps = re.findall(r'<article class="work[^"]*" id="app-([a-z0-9-]+)"', family)
    put("index.html", "terminu:", terminu(apps))
    put("index.html", "Vorge:", vorge())
    put("index.html", "terminu-harness:", harness())
    put("terminu/index.html", "terminu:", terminu(apps, "../"))
    print(f"terminu: {len(apps)} apps; Vorge; terminu-harness")
