"""Emkay's Quest's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). The voices have two pictures each, lit while they speak:
King Mark the First (the Mark 1's oval face, ring eyes and pixel mouth), Clumsy
Hans (the Mark II: square, with its screen lying on its side), the Prince of
the Cloud Kingdom and the Cheshire Cat's grin. Plain SVG: no scripts, no
animation, no images inside - so they show on every screen.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(42)                     # the same pictures every time
SKIN = ["#ffcc99", "#f1c27d", "#d2a679", "#8d5524"]


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def thing(*parts):
    return svg(100, 100, *parts)


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def place(x, y, size, *parts):
    return f'<g transform="translate({x} {y}) scale({size / 100})">' + "".join(parts) + "</g>"


def sky(top, bottom, id_="sky"):
    return gradient(id_, top, bottom) + f'<rect width="800" height="500" fill="url(#{id_})"/>'


def ground(colour, y=400):
    return f'<rect y="{y}" width="800" height="{500 - y}" fill="{colour}"/>'


def stones(colour="#9e9e9e", dark="#757575", y0=0, y1=400):
    out = [f'<rect y="{y0}" width="800" height="{y1 - y0}" fill="{colour}"/>']
    for row, y in enumerate(range(y0, y1, 40)):
        for x in range(-40 * (row % 2), 800, 80):
            out.append(f'<rect x="{x + 2}" y="{y + 2}" width="76" height="36" fill="none" stroke="{dark}" stroke-width="2"/>')
    return "".join(out)


def planks(colour="#8d6e63", dark="#6d4c41", y0=400):
    return (f'<rect y="{y0}" width="800" height="{500 - y0}" fill="{colour}"/>'
            + "".join(f'<path d="M0 {y} H800" stroke="{dark}" stroke-width="3"/>' for y in range(y0 + 25, 500, 25)))


def door(x, y, w, h, colour="#6d4c41", arch=True):
    top = f'<path d="M{x} {y + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2} V{y + h} H{x} Z" fill="{colour}"/>' if arch else \
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{colour}"/>'
    return top + f'<circle cx="{x + w * 0.8}" cy="{y + h * 0.6}" r="4" fill="#ffd54f"/>'


def window(x, y, w, h, glass="#bbdefb", frame="#5d4037", arch=False):
    shape = (f'<path d="M{x} {y + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2} V{y + h} H{x} Z" fill="{glass}" stroke="{frame}" stroke-width="5"/>'
             if arch else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{glass}" stroke="{frame}" stroke-width="5"/>')
    return shape + f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="{frame}" stroke-width="4"/>'


def tree(x, y, s=1.0, leaves="#2e7d32", trunk="#5d4037", pine=False):
    if pine:
        return (f'<rect x="{x - 6 * s:.0f}" y="{y:.0f}" width="{12 * s:.0f}" height="{40 * s:.0f}" fill="{trunk}"/>'
                f'<path d="M{x} {y - 110 * s:.0f} L{x + 45 * s:.0f} {y + 4} L{x - 45 * s:.0f} {y + 4} Z" fill="{leaves}"/>')
    return (f'<rect x="{x - 10 * s:.0f}" y="{y - 30 * s:.0f}" width="{20 * s:.0f}" height="{80 * s:.0f}" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{y - 60 * s:.0f}" r="{50 * s:.0f}" fill="{leaves}"/>'
            f'<circle cx="{x - 35 * s:.0f}" cy="{y - 35 * s:.0f}" r="{32 * s:.0f}" fill="{leaves}"/>'
            f'<circle cx="{x + 35 * s:.0f}" cy="{y - 35 * s:.0f}" r="{32 * s:.0f}" fill="{leaves}"/>')


def forest(n, y0, y1, colours=("#1b5e20", "#2e7d32", "#33691e"), pine=True):
    return "".join(tree(random.randint(-20, 820), random.randint(y0, y1), random.uniform(0.7, 1.4), random.choice(colours), pine=pine)
                   for _ in range(n))


def house(x, y, w, h, wall, roof, door_colour="#6d4c41"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}"/>'
            f'<path d="M{x - 12} {y} L{x + w / 2} {y - h * 0.6} L{x + w + 12} {y} Z" fill="{roof}"/>'
            + door(x + w * 0.4, y + h * 0.4, w * 0.22, h * 0.6, door_colour, arch=False)
            + window(x + w * 0.08, y + h * 0.2, w * 0.22, w * 0.2, "#fff59d") + window(x + w * 0.7, y + h * 0.2, w * 0.22, w * 0.2, "#fff59d"))


def tower(x, y, w, h, wall="#bdbdbd", roof="#b71c1c"):
    teeth = "".join(f'<rect x="{x + i}" y="{y - 14}" width="{w / 7:.0f}" height="14" fill="{wall}"/>' for i in range(0, int(w), int(w / 3.5)))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}"/>' + teeth
            + f'<path d="M{x - 8} {y - 14} L{x + w / 2} {y - 14 - w} L{x + w + 8} {y - 14} Z" fill="{roof}"/>'
            + window(x + w * 0.3, y + 30, w * 0.4, w * 0.5, "#fff59d", arch=True))


def person(skin, shirt, hair="", extra="", face=True):
    """A person filling a 100 x 100 thing."""
    eyes = ('<circle cx="43" cy="40" r="2.6" fill="#000"/><circle cx="57" cy="40" r="2.6" fill="#000"/>'
            '<path d="M44 50 Q50 55 56 50" fill="none" stroke="#000" stroke-width="2"/>') if face else ""
    return (f'<path d="M22 100 V78 Q22 62 50 60 Q78 62 78 78 V100 Z" fill="{shirt}"/>'
            f'<circle cx="50" cy="40" r="20" fill="{skin}"/>' + hair + eyes + extra)


def crown(cx, cy, w, colour="#ffc107"):
    h = w * 0.5
    return (f'<path d="M{cx - w / 2} {cy} L{cx - w / 2} {cy - h} L{cx - w / 4} {cy - h / 2} L{cx} {cy - h} L{cx + w / 4} {cy - h / 2} '
            f'L{cx + w / 2} {cy - h} L{cx + w / 2} {cy} Z" fill="{colour}"/>')


def ring_eye(cx, cy, r, lit=True, colour="#29b6f6", dim="#1a2a33"):
    return "".join(f'<circle cx="{cx + r * math.cos(a / 12 * 2 * math.pi):.1f}" cy="{cy + r * math.sin(a / 12 * 2 * math.pi):.1f}" '
                   f'r="{r * 0.22:.1f}" fill="{colour if lit else dim}"/>' for a in range(12))


def pixel_mouth(x, y, w, h, pattern, lit="#29b6f6", dim="#22313a"):
    """An 8 x 32 pixel mouth like the Mark 1's; pattern(col, row) says which pixels are lit."""
    cw, rh = w / 32, h / 8
    return "".join(f'<rect x="{x + c * cw:.1f}" y="{y + r * rh:.1f}" width="{cw * 0.7:.1f}" height="{rh * 0.7:.1f}" '
                   f'fill="{lit if pattern(c, r) else dim}"/>' for c in range(32) for r in range(8))


def smile(c, r):
    return r == int(round(5 - 3 * math.sin(math.pi * c / 31))) or r == int(round(6 - 3 * math.sin(math.pi * c / 31)))


def talk(c, r):
    return abs(r - 3.5) < 1.2 + 2.3 * abs(math.sin(c / 2.2))


def flat_line(c, r):
    return r in (3, 4) and 6 < c < 25


def mark1(lit=True, crowned=False):
    """King Mark the First: the Mark 1's oval face, ring eyes and pixel mouth."""
    return (f'<ellipse cx="50" cy="54" rx="48" ry="38" fill="#eceff1"/><ellipse cx="50" cy="54" rx="42" ry="32" fill="#101820"/>'
            + ring_eye(28, 44, 9, lit) + ring_eye(72, 44, 9, lit)
            + pixel_mouth(26, 60, 48, 14, talk if lit else flat_line)
            + (crown(50, 18, 40) if crowned else ""))


def mark2(lit=True):
    """Clumsy Hans, the Mark II: square, with its screen lying on its side."""
    face = ('<circle cx="34" cy="48" r="7" fill="#e0f7fa"/><circle cx="66" cy="48" r="7" fill="#e0f7fa"/>'
            '<path d="M38 62 Q50 72 62 62" fill="none" stroke="#e0f7fa" stroke-width="4" stroke-linecap="round"/>') if lit else \
        '<path d="M28 50 H40 M60 50 H72" stroke="#37474f" stroke-width="4"/>'
    return ('<rect x="8" y="18" width="84" height="76" rx="8" fill="#455a64"/><rect x="14" y="26" width="72" height="50" rx="4" fill="#0d1b2a"/>'
            + face + '<rect x="40" y="82" width="20" height="6" rx="3" fill="#90a4ae"/>'
            + f'<g transform="rotate(-12 50 18)">{crown(50, 20, 30)}</g>')


# ---- the castle -------------------------------------------------------------

def throne():
    banners = "".join(f'<path d="M{x} 40 h50 v150 l-25 -20 l-25 20 Z" fill="#c62828"/><circle cx="{x + 25}" cy="90" r="10" fill="#ffd54f"/>' for x in (60, 200, 550, 690))
    return svg(800, 500, stones("#8d6e63", "#6d4c41"), banners, '<rect x="340" y="140" width="120" height="240" rx="10" fill="#b71c1c"/>',
               '<rect x="320" y="300" width="160" height="40" fill="#ffc107"/><rect x="250" y="380" width="300" height="20" fill="#7b1fa2"/>',
               '<path d="M330 500 L370 400 H430 L470 500 Z" fill="#c62828"/>', planks("#5d4037", "#4e342e", 400),
               '<path d="M360 500 L380 400 H420 L440 500 Z" fill="#c62828"/>')


def balcony():
    people = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{random.choice(SKIN)}"/><rect x="{x - 9}" y="{y + 9}" width="18" height="22" rx="6" '
                     f'fill="{random.choice(["#e53935", "#1e88e5", "#43a047", "#fdd835", "#8e24aa"])}"/>' for x, y in ((random.randint(20, 780), random.randint(380, 450)) for _ in range(40)))
    confetti = "".join(f'<rect x="{random.randint(0, 800)}" y="{random.randint(0, 300)}" width="6" height="10" fill="{random.choice(["#ffd54f", "#ef5350", "#42a5f5", "#66bb6a"])}" '
                       f'transform="rotate({random.randint(0, 90)} 400 150)"/>' for _ in range(80))
    return svg(800, 500, sky("#4fc3f7", "#e1f5fe"), house(40, 250, 140, 110, "#ffe0b2", "#a1887f"), house(620, 250, 140, 110, "#c8e6c9", "#795548"),
               ground("#a5d6a7", 360), people, '<rect x="220" y="300" width="360" height="30" fill="#bdbdbd"/>',
               "".join(f'<rect x="{x}" y="250" width="10" height="50" fill="#bdbdbd"/>' for x in range(230, 580, 30)),
               place(290, 150, 100, mark1(True, True)), place(410, 170, 90, mark2(True)), confetti)


def hall():
    floor = "".join(f'<rect x="{x}" y="{y}" width="50" height="25" fill="{"#fafafa" if (x // 50 + y // 25) % 2 else "#212121"}"/>'
                    for x in range(0, 800, 50) for y in range(400, 500, 25))
    return svg(800, 500, stones("#a1887f", "#8d6e63"), floor, door(40, 220, 110, 180, "#ffc107"), door(200, 240, 90, 160), door(330, 240, 90, 160, "#4e342e"),
               door(470, 240, 90, 160, "#f48fb1"), '<path d="M640 400 L640 360 L680 360 L680 320 L720 320 L720 280 L760 280 L760 240 L800 240 V400 Z" fill="#6d4c41"/>',
               '<rect x="0" y="40" width="800" height="16" fill="#5d4037"/>')


def kitchen():
    pots = "".join(f'<ellipse cx="{x}" cy="300" rx="34" ry="12" fill="#424242"/><rect x="{x - 34}" y="270" width="68" height="30" fill="#616161"/>'
                   f'<path d="M{x - 10} 262 q-6 -20 4 -36 M{x + 10} 262 q6 -20 -4 -36" stroke="#eeeeee" stroke-width="5" fill="none" stroke-opacity="0.6"/>' for x in (560, 680))
    return svg(800, 500, stones("#d7ccc8", "#bcaaa4"), '<path d="M520 320 H760 V400 H520 Z" fill="#5d4037"/><rect x="540" y="330" width="200" height="50" fill="#ff7043"/>',
               pots, '<rect x="360" y="330" width="220" height="16" fill="#8d6e63"/><rect x="380" y="346" width="12" height="54" fill="#6d4c41"/><rect x="550" y="346" width="12" height="54" fill="#6d4c41"/>',
               "".join(f'<path d="M{x} 60 v40" stroke="#5d4037" stroke-width="3"/><circle cx="{x}" cy="110" r="12" fill="#a1887f"/>' for x in range(60, 340, 60)),
               planks("#a1887f", "#8d6e63"))


def library():
    shelves = "".join(f'<rect x="{x}" y="30" width="220" height="370" fill="#5d4037"/>'
                      + "".join(f'<rect x="{x + 6}" y="{y}" width="208" height="6" fill="#3e2723"/>'
                                + "".join(f'<rect x="{x + 10 + i * 17}" y="{y - 56 + random.randint(0, 12)}" width="14" height="{56 - random.randint(0, 12)}" '
                                          f'fill="{random.choice(["#c62828", "#1565c0", "#2e7d32", "#f9a825", "#6a1b9a", "#ef6c00"])}"/>' for i in range(12))
                                for y in range(100, 400, 70)) for x in (20, 560))
    return svg(800, 500, stones("#bcaaa4", "#a1887f"), shelves, window(330, 60, 140, 160, "#e3f2fd", arch=True),
               '<rect x="370" y="330" width="60" height="70" fill="#6d4c41"/>', planks("#795548", "#5d4037"))


def guestroom():
    return svg(800, 500, sky("#f8bbd0", "#fce4ec", "wall"), window(560, 80, 160, 180, "#e1f5fe", "#ad1457", arch=True),
               '<rect x="60" y="300" width="120" height="100" fill="#ad1457"/><rect x="90" y="40" width="20" height="360" fill="#880e4f"/>',
               planks("#d7ccc8", "#bcaaa4"), '<path d="M600 400 L620 300 H640 L660 400" fill="none" stroke="#6d4c41" stroke-width="8"/>')


def spinroom():
    straw = "".join(f'<path d="M{random.randint(0, 800)} {random.randint(400, 490)} l{random.randint(-30, 30)} {random.randint(-6, 6)}" stroke="#e6c35c" stroke-width="4"/>' for _ in range(120))
    gold = "".join(f'<path d="M{random.randint(100, 700)} {random.randint(410, 490)} l{random.randint(-20, 20)} {random.randint(-4, 4)}" stroke="#ffd54f" stroke-width="3"/>' for _ in range(20))
    return svg(800, 500, stones("#9e9e9e", "#757575"), window(330, 70, 110, 150, "#fff59d", arch=True), ground("#a1887f"), straw, gold)


def courtyard():
    chickens = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="12" fill="#fff"/><circle cx="{x + 12}" cy="{y - 10}" r="7" fill="#fff"/>'
                       f'<path d="M{x + 18} {y - 10} l7 2 l-7 2 Z" fill="#ff9800"/><path d="M{x + 10} {y - 18} l3 -5 l3 5" fill="#e53935"/>' for x, y in ((280, 450), (700, 440), (560, 470)))
    return svg(800, 500, sky("#90caf9", "#e3f2fd"), stones("#bdbdbd", "#9e9e9e", 120, 400), tower(20, 60, 90, 340), tower(690, 60, 90, 340),
               door(300, 230, 120, 170, "#5d4037"), ground("#a1887f"),
               "".join(f'<rect x="{x}" y="{y}" width="40" height="18" rx="3" fill="#8d6e63"/>' for y in range(410, 500, 26) for x in range((y // 26 % 2) * 22, 800, 46)),
               chickens)


def garden():
    roses = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#e53935"/>' for x, y in ((random.randint(20, 260), random.randint(300, 380)) for _ in range(30)))
    return svg(800, 500, sky("#81d4fa", "#e1f5fe"), stones("#bcaaa4", "#a1887f", 120, 330),
               '<rect x="600" y="150" width="120" height="160" rx="10" fill="#8d6e63"/><rect x="612" y="162" width="96" height="136" rx="6" fill="#b3e5fc"/>',
               ground("#7cb342", 330), '<path d="M10 330 Q130 280 260 330 V390 H10 Z" fill="#388e3c"/>', roses,
               '<rect x="520" y="370" width="20" height="40" fill="#9e9e9e"/><ellipse cx="530" cy="368" rx="30" ry="8" fill="#bdbdbd"/>')


# ---- the village and Mother Holle -------------------------------------------

def village():
    return svg(800, 500, sky("#ffcc80", "#fff3e0"), tower(360, 80, 80, 200, "#bdbdbd"),
               house(10, 230, 170, 150, "#ffe0b2", "#a1887f"), house(220, 250, 130, 130, "#ffccbc", "#6d4c41"),
               house(470, 250, 130, 130, "#c8e6c9", "#795548"), house(640, 230, 150, 150, "#d1c4e9", "#5d4037"),
               ground("#bcaaa4", 380), '<ellipse cx="400" cy="440" rx="80" ry="22" fill="#90a4ae"/><ellipse cx="400" cy="432" rx="66" ry="14" fill="#4fc3f7"/>',
               '<path d="M400 430 V400 M400 400 q-20 -10 -30 10 M400 400 q20 -10 30 10" stroke="#4fc3f7" stroke-width="4" fill="none"/>')


def smithy():
    tools = "".join(f'<rect x="{x}" y="70" width="8" height="70" fill="#757575"/><rect x="{x - 10}" y="60" width="28" height="16" fill="#424242"/>' for x in range(300, 560, 60))
    sparks = "".join(f'<circle cx="{620 + random.randint(-50, 50)}" cy="{260 + random.randint(-60, 20)}" r="3" fill="#ffca28"/>' for _ in range(20))
    return svg(800, 500, stones("#5d4037", "#4e342e"), tools, '<path d="M560 400 V280 H720 V400 Z" fill="#3e2723"/><rect x="580" y="300" width="120" height="60" fill="#ff6d00"/>',
               sparks, '<path d="M300 360 h80 l-10 20 h-60 Z" fill="#424242"/><rect x="320" y="380" width="40" height="20" fill="#424242"/>', ground("#3e2723"))


def well():
    return svg(800, 500, stones("#616161", "#424242"), '<path d="M340 0 V500" stroke="#a1887f" stroke-width="8"/>',
               '<path d="M560 160 Q600 150 620 200 V360 Q600 380 560 370 Z" fill="#fff59d"/>',
               "".join(f'<path d="M{560 + random.randint(0, 50)} {random.randint(170, 360)} l{random.randint(10, 40)} 0" stroke="#fffde7" stroke-width="3"/>' for _ in range(10)),
               ground("#4e342e", 420))


def meadow():
    flowers = "".join(f'<circle cx="{random.randint(0, 800)}" cy="{random.randint(330, 495)}" r="5" fill="{random.choice(["#e91e63", "#ffeb3b", "#ffffff", "#ab47bc", "#ff7043"])}"/>' for _ in range(120))
    return svg(800, 500, sky("#4fc3f7", "#e1f5fe"), '<circle cx="680" cy="70" r="40" fill="#fff176"/>',
               '<path d="M0 320 Q200 270 400 310 T800 300 V500 H0 Z" fill="#8bc34a"/>', flowers,
               house(320, 230, 120, 90, "#fffde7", "#e57373"))


def holle():
    return svg(800, 500, sky("#fff8e1", "#ffecb3", "wall"), window(420, 60, 260, 200, "#e1f5fe", "#8d6e63"),
               '<path d="M425 65 Q470 140 430 255 M675 65 Q630 140 670 255" stroke="#fff" stroke-width="20" fill="none"/>',
               '<rect x="80" y="320" width="160" height="80" rx="20" fill="#a1887f"/>', planks("#bcaaa4", "#a1887f"),
               "".join(f'<circle cx="{random.randint(430, 670)}" cy="{random.randint(70, 250)}" r="4" fill="#fff"/>' for _ in range(30)))


# ---- the dark forest --------------------------------------------------------

def forest_edge():
    return svg(800, 500, sky("#ffb74d", "#fff3e0"), forest(14, 200, 330, ("#1b5e20", "#2e7d32")), ground("#6d4c41", 380),
               '<path d="M330 500 Q380 430 400 380 L440 380 Q450 430 500 500 Z" fill="#a1887f"/>', forest(8, 380, 430, ("#1b5e20", "#33691e")))


def deep_forest():
    fog = "".join(f'<ellipse cx="{random.randint(0, 800)}" cy="{random.randint(150, 380)}" rx="{random.randint(80, 160)}" ry="16" fill="#cfd8dc" fill-opacity="0.15"/>' for _ in range(8))
    owls = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffeb3b"/><circle cx="{x + 10}" cy="{y}" r="4" fill="#ffeb3b"/>' for x, y in ((120, 160), (620, 120)))
    paths = "".join(f'<path d="M400 500 Q{400 + dx * 0.5} 440 {400 + dx} 380" stroke="#5d4037" stroke-width="30" fill="none"/>' for dx in (-300, -150, 0, 150, 300))
    return svg(800, 500, sky("#1b2a1b", "#2e4a2e"), forest(30, 150, 330, ("#0d3311", "#1b5e20", "#123d16")), ground("#2b1d14", 380), paths, fog, owls)


def grandma():
    return svg(800, 500, sky("#d7ccc8", "#bcaaa4", "wall"), window(560, 80, 140, 120, "#c8e6c9"),
               '<rect x="40" y="120" width="150" height="280" fill="#8d6e63"/><path d="M115 120 V400" stroke="#5d4037" stroke-width="4"/><circle cx="105" cy="270" r="5" fill="#ffd54f"/><circle cx="125" cy="270" r="5" fill="#ffd54f"/>',
               '<rect x="300" y="300" width="380" height="100" fill="#6d4c41"/><rect x="300" y="230" width="30" height="170" fill="#5d4037"/>',
               planks("#a1887f", "#8d6e63"))


def gingerbread():
    sweets = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{random.choice(["#e91e63", "#ffeb3b", "#4caf50", "#2196f3", "#fff"])}"/>' for x, y in ((random.randint(120, 680), random.randint(140, 330)) for _ in range(40)))
    return svg(800, 500, sky("#3e2723", "#5d4037"), '<rect x="100" y="140" width="600" height="260" fill="#c68642"/>',
               '<path d="M80 150 L400 20 L720 150 Z" fill="#f8bbd0"/>', "".join(f'<path d="M{x} 150 q10 20 20 0" fill="#fff" stroke="#fff"/>' for x in range(90, 720, 20)),
               sweets, window(330, 180, 90, 80, "#fff9c4", "#fff"), ground("#4e342e"))


def mine():
    gems = "".join(f'<path d="M{x} {y} l8 -12 l8 12 l-8 10 Z" fill="{random.choice(["#e53935", "#43a047", "#1e88e5", "#ab47bc", "#fdd835"])}"/>' for x, y in ((random.randint(20, 780), random.randint(40, 380)) for _ in range(40)))
    picks = "".join(f'<path d="M{x} 260 l20 140" stroke="#6d4c41" stroke-width="6"/><path d="M{x - 14} 262 q14 -12 30 0" stroke="#9e9e9e" stroke-width="6" fill="none"/>' for x in range(560, 780, 30))
    return svg(800, 500, sky("#3e2723", "#212121", "rock"), gems, picks, ground("#4e342e"),
               '<path d="M0 400 L80 380 L200 395 L330 375 L500 392 L700 378 L800 400 Z" fill="#5d4037"/>')


def thornhedge():
    return svg(800, 500, sky("#90a4ae", "#cfd8dc"), tower(330, 60, 70, 180, "#9e9e9e", "#6d4c41"), tower(470, 90, 60, 150, "#9e9e9e", "#6d4c41"),
               ground("#33691e", 400), '<rect x="0" y="380" width="800" height="30" fill="#3e2723"/>')


def clearing():
    return svg(800, 500, sky("#0d1b2a", "#1b263b"), "".join(f'<circle cx="{random.randint(0, 800)}" cy="{random.randint(0, 150)}" r="1.6" fill="#fff"/>' for _ in range(60)),
               forest(20, 200, 300, ("#0b2e10", "#123d16")), ground("#2e3b1f", 380), '<ellipse cx="400" cy="440" rx="200" ry="40" fill="#ff9800" fill-opacity="0.25"/>',
               '<path d="M360 450 L440 430 M360 430 L440 450" stroke="#5d4037" stroke-width="10"/>',
               '<path d="M370 440 Q380 380 400 360 Q420 390 430 440 Z" fill="#ff7043"/><path d="M385 440 Q395 400 400 385 Q410 405 415 440 Z" fill="#ffd54f"/>')


def rapunzel():
    return svg(800, 500, sky("#b3e5fc", "#e1f5fe"), forest(10, 300, 360, ("#2e7d32", "#388e3c"), pine=False), ground("#689f38", 400),
               '<rect x="370" y="80" width="120" height="330" fill="#9e9e9e"/><path d="M355 80 L430 -20 L505 80 Z" fill="#6d4c41"/>',
               "".join(f'<path d="M370 {y} H490" stroke="#757575" stroke-width="2"/>' for y in range(120, 410, 30)),
               '<rect x="405" y="60" width="50" height="60" rx="20" fill="#3e2723"/>')


def rapunzel_top():
    drawings = "".join(f'<rect x="{x}" y="{y}" width="60" height="44" fill="#fff" transform="rotate({random.randint(-8, 8)} {x} {y})"/>'
                       f'<circle cx="{x + 30}" cy="{y + 22}" r="10" fill="{random.choice(["#e91e63", "#ffeb3b", "#4caf50"])}"/>' for x, y in ((60, 80), (160, 120), (90, 190), (600, 90), (690, 160)))
    return svg(800, 500, stones("#bdbdbd", "#9e9e9e"), window(340, 60, 120, 160, "#b3e5fc", arch=True), drawings,
               '<rect x="460" y="380" width="160" height="20" fill="#8d6e63"/>', planks("#a1887f", "#8d6e63"))


def rabbit():
    return svg(800, 500, sky("#1b2a1b", "#3e5f3e"), forest(12, 180, 300, ("#1b5e20", "#2e7d32")), ground("#3e2723", 400),
               '<rect x="160" y="80" width="140" height="330" fill="#5d4037"/><circle cx="230" cy="80" r="150" fill="#2e7d32"/>',
               '<ellipse cx="230" cy="420" rx="70" ry="30" fill="#1b0f0b"/><rect x="300" y="250" width="70" height="40" fill="#fff"/>',
               '<text x="335" y="275" font-family="serif" font-size="14" text-anchor="middle">Late!</text>')


# ---- down the rabbit hole ---------------------------------------------------

def hall_of_doors():
    doors = "".join(door(x, 180, 70, 220, random.choice(["#c62828", "#1565c0", "#2e7d32", "#6a1b9a"])) for x in range(20, 520, 100))
    return svg(800, 500, sky("#ce93d8", "#f3e5f5", "wall"), doors, '<path d="M560 140 Q600 260 580 400 H760 Q740 260 780 140 Z" fill="#ad1457"/>',
               door(640, 360, 30, 40, "#ffd54f"), '<rect x="360" y="370" width="100" height="10" fill="#b3e5fc"/><rect x="405" y="380" width="10" height="20" fill="#b3e5fc"/>',
               "".join(f'<rect x="{x}" y="400" width="50" height="100" fill="{"#fff" if x // 50 % 2 else "#212121"}"/>' for x in range(0, 800, 50)))


def alice_garden():
    return svg(800, 500, sky("#80deea", "#e0f7fa"), '<rect x="0" y="180" width="800" height="230" fill="#66bb6a"/>',
               "".join(f'<rect x="{x}" y="120" width="60" height="70" rx="30" fill="#2e7d32"/>' for x in range(0, 800, 90)),
               '<ellipse cx="620" cy="420" rx="120" ry="30" fill="#4fc3f7"/><path d="M620 410 V340 M620 340 q-30 -10 -40 30 M620 340 q30 -10 40 30" stroke="#4fc3f7" stroke-width="6" fill="none"/>',
               ground("#9ccc65", 410))


def tea_party():
    cups = "".join(f'<rect x="{x}" y="318" width="22" height="18" rx="4" fill="{random.choice(["#f48fb1", "#90caf9", "#fff59d", "#a5d6a7"])}"/>' for x in range(100, 700, 40))
    return svg(800, 500, sky("#fff59d", "#fffde7"), tree(400, 200, 1.6, "#43a047"), '<rect x="60" y="336" width="680" height="20" fill="#fff"/>',
               '<rect x="60" y="356" width="680" height="10" fill="#e0e0e0"/>', cups,
               "".join(f'<rect x="{x}" y="366" width="10" height="44" fill="#8d6e63"/>' for x in (80, 720)), ground("#aed581", 410))


def croquet():
    hedgehogs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="9" fill="#795548"/>' for x, y in ((140, 440), (330, 470), (620, 450)))
    hoops = "".join(f'<path d="M{x} 470 v-30 q14 -18 28 0 v30" stroke="#fff" stroke-width="4" fill="none"/>' for x in (200, 520, 700))
    return svg(800, 500, sky("#f8bbd0", "#fce4ec"), "".join(f'<path d="M{x} 120 l20 -30 l20 30 l-20 30 Z" fill="#e53935"/>' for x in range(20, 800, 80)),
               '<rect x="0" y="160" width="800" height="250" fill="#66bb6a"/>',
               '<rect x="40" y="170" width="150" height="230" rx="70" fill="#5d4037"/><rect x="54" y="184" width="122" height="202" rx="58" fill="#b3e5fc"/>',
               ground("#7cb342", 410), hedgehogs, hoops)


# ---- the tinderbox land -----------------------------------------------------

def bridge():
    return svg(800, 500, sky("#90caf9", "#e3f2fd"), forest(10, 220, 280, ("#388e3c", "#2e7d32"), pine=False),
               '<rect y="300" width="800" height="200" fill="#1e88e5"/>',
               "".join(f'<path d="M{random.randint(0, 760)} {random.randint(310, 490)} h{random.randint(20, 60)}" stroke="#bbdefb" stroke-width="3"/>' for _ in range(20)),
               '<path d="M0 260 Q400 180 800 260 V290 Q400 210 0 290 Z" fill="#8d6e63"/>',
               "".join(f'<rect x="{x}" y="{240 - 70 * math.sin(math.pi * x / 800):.0f}" width="8" height="40" fill="#6d4c41"/>' for x in range(20, 800, 60)),
               '<path d="M280 500 Q400 300 520 500 Z" fill="#0d47a1" fill-opacity="0.6"/>')


def hollow_tree():
    return svg(800, 500, sky("#a5d6a7", "#e8f5e9"), forest(8, 260, 320, ("#43a047", "#2e7d32"), pine=False), ground("#8d6e63", 400),
               '<path d="M220 400 Q240 200 200 40 H460 Q420 200 440 400 Z" fill="#5d4037"/>', '<ellipse cx="330" cy="250" rx="50" ry="70" fill="#1b0f0b"/>',
               '<path d="M200 40 Q120 0 60 40 M460 40 Q540 0 620 30" stroke="#5d4037" stroke-width="30" fill="none"/>',
               '<path d="M0 470 H800" stroke="#a1887f" stroke-width="30"/>')


def chamber(coins):
    lamps = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#ffd54f"/><circle cx="{x}" cy="{y}" r="14" fill="#ffd54f" fill-opacity="0.25"/>' for x in range(40, 800, 70) for y in (40, 90))
    pile = "".join(f'<circle cx="{random.randint(560, 740)}" cy="{random.randint(330, 380)}" r="9" fill="{coins}"/>' for _ in range(40))
    return svg(800, 500, sky("#4e342e", "#3e2723", "rock"), lamps, door(720, 230, 70, 170, "#2b1d14"),
               '<rect x="540" y="340" width="220" height="60" fill="#6d4c41"/>', pile, ground("#3e2723"))


def chamber1():
    return chamber("#e07a3f")


def chamber2():
    return chamber("#cfd8dc")


def chamber3():
    return chamber("#ffd54f")


def copper_castle():
    return svg(800, 500, sky("#ffe0b2", "#fff3e0"), tower(200, 100, 100, 300, "#d47f3d", "#8d4a1c"), tower(500, 100, 100, 300, "#d47f3d", "#8d4a1c"),
               '<rect x="280" y="180" width="240" height="220" fill="#e08b4a"/>', door(350, 260, 100, 140, "#8d4a1c"),
               ground("#a1887f"))


# ---- the Cloud Kingdom ------------------------------------------------------

def clouds(n=12, y0=330, y1=470):
    return "".join(f'<ellipse cx="{random.randint(-40, 840)}" cy="{random.randint(y0, y1)}" rx="{random.randint(80, 160)}" ry="{random.randint(30, 60)}" fill="#fff"/>' for _ in range(n))


def cloudtop():
    return svg(800, 500, sky("#1e88e5", "#bbdefb"), clouds(8, 60, 140), '<rect x="560" y="120" width="200" height="220" fill="#eceff1"/>',
               tower(540, 80, 60, 260, "#eceff1", "#ffc107"), tower(720, 80, 60, 260, "#eceff1", "#ffc107"), clouds(14),
               '<path d="M100 500 Q200 420 400 400 T760 340" stroke="#fafafa" stroke-width="40" fill="none"/>',
               '<path d="M60 500 Q70 400 90 330" stroke="#2e7d32" stroke-width="30" fill="none"/><ellipse cx="60" cy="380" rx="40" ry="18" fill="#43a047"/>')


def giant_gate():
    return svg(800, 500, sky("#64b5f6", "#e3f2fd"), stones("#eceff1", "#cfd8dc", 0, 420), '<path d="M160 420 V180 Q400 -40 640 180 V420 Z" fill="#8d6e63"/>',
               '<path d="M400 60 V420" stroke="#6d4c41" stroke-width="8"/><circle cx="440" cy="250" r="22" fill="#ffc107"/>', clouds(8, 430, 500))


def giant_kitchen():
    return svg(800, 500, stones("#d7ccc8", "#bcaaa4"), '<rect x="0" y="300" width="800" height="40" fill="#6d4c41"/>',
               '<rect x="40" y="340" width="40" height="160" fill="#5d4037"/><rect x="720" y="340" width="40" height="160" fill="#5d4037"/>',
               '<ellipse cx="200" cy="300" rx="120" ry="20" fill="#bdbdbd"/><path d="M80 300 L60 200 H340 L320 300" fill="#9e9e9e"/>',
               '<rect x="380" y="150" width="30" height="150" fill="#bdbdbd"/><ellipse cx="395" cy="140" rx="40" ry="20" fill="#bdbdbd"/>')


def giant_hall():
    return svg(800, 500, stones("#bcaaa4", "#a1887f"), '<rect x="0" y="330" width="800" height="30" fill="#5d4037"/>',
               '<rect x="700" y="360" width="30" height="140" fill="#4e342e"/>', '<path d="M560 330 V250 H700 V330" fill="none" stroke="#ffc107" stroke-width="6"/>',
               "".join(f'<path d="M{x} 250 V330" stroke="#ffc107" stroke-width="4"/>' for x in range(580, 700, 20)), planks("#5d4037", "#4e342e", 460))


# ---- the sea and the desert -------------------------------------------------

def sea(y=280):
    waves = "".join(f'<path d="M{random.randint(0, 760)} {random.randint(y + 10, 470)} q15 -8 30 0 q15 8 30 0" stroke="#e1f5fe" stroke-width="3" fill="none"/>' for _ in range(24))
    return f'<rect y="{y}" width="800" height="{500 - y}" fill="#0288d1"/>' + waves


def harbor():
    boats = "".join(f'<path d="M{x} 330 h120 l-20 30 h-80 Z" fill="{c}"/><path d="M{x + 60} 330 V230" stroke="#5d4037" stroke-width="5"/>'
                    f'<path d="M{x + 62} 240 L{x + 110} 320 H{x + 62} Z" fill="#fff"/>' for x, c in ((420, "#e53935"), (600, "#1e88e5")))
    gulls = "".join(f'<path d="M{x} {y} q8 -8 16 0 q8 -8 16 0" stroke="#fff" stroke-width="3" fill="none"/>' for x, y in ((300, 80), (520, 60), (650, 110)))
    return svg(800, 500, sky("#81d4fa", "#e1f5fe"), sea(300), boats, gulls, '<rect x="0" y="360" width="380" height="140" fill="#8d6e63"/>',
               "".join(f'<rect x="{x}" y="360" width="12" height="140" fill="#6d4c41"/>' for x in range(20, 380, 60)),
               '<ellipse cx="240" cy="440" rx="60" ry="14" fill="#2e7d32"/>')


def beach():
    return svg(800, 500, sky("#4fc3f7", "#e1f5fe"), '<circle cx="120" cy="90" r="45" fill="#fff176"/>', sea(250),
               '<path d="M330 360 Q420 250 540 330 L560 380 H320 Z" fill="#78909c"/>', '<path d="M0 400 Q400 360 800 400 V500 H0 Z" fill="#fff3c4"/>')


def sea_cave():
    weed = "".join(f'<path d="M{x} 500 q{random.randint(-30, 30)} -60 0 -{random.randint(100, 220)}" stroke="#2e7d32" stroke-width="10" fill="none"/>' for x in range(20, 800, 70))
    fish = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#b2ff59" fill-opacity="0.7"/><path d="M{x + 14} {y} l10 -6 v12 Z" fill="#b2ff59" fill-opacity="0.7"/>'
                   for x, y in ((random.randint(40, 760), random.randint(40, 320)) for _ in range(10)))
    return svg(800, 500, sky("#01579b", "#002f4b", "water"), weed, fish, '<path d="M0 0 H800 V80 Q600 140 400 70 Q200 0 0 90 Z" fill="#263238"/>',
               ground("#37474f", 440))


def city():
    flags = "".join(f'<path d="M{x} 100 V60 l30 10 l-30 10" fill="{random.choice(["#e53935", "#fdd835", "#1e88e5"])}" stroke="#5d4037" stroke-width="3"/>' for x in range(60, 800, 140))
    crowd = "".join(f'<circle cx="{x}" cy="380" r="12" fill="{random.choice(SKIN)}"/><rect x="{x - 12}" y="392" width="24" height="30" rx="8" fill="{random.choice(["#e53935", "#1e88e5", "#43a047", "#fdd835"])}"/>' for x in range(20, 800, 34))
    return svg(800, 500, sky("#fff59d", "#fffde7"), "".join(house(x, 150, 120, 180, random.choice(["#ffe0b2", "#ffccbc", "#d1c4e9"]), "#8d6e63") for x in range(10, 800, 150)),
               flags, ground("#bcaaa4", 400), crowd)


def desert():
    return svg(800, 500, sky("#ffb74d", "#fff8e1"), '<circle cx="640" cy="90" r="50" fill="#fff59d"/>',
               '<path d="M0 340 Q200 260 400 330 T800 300 V500 H0 Z" fill="#ffcc80"/>', '<path d="M0 420 Q300 360 600 420 T800 400 V500 H0 Z" fill="#ffb74d"/>',
               '<ellipse cx="200" cy="320" rx="50" ry="26" fill="#a1887f"/><circle cx="160" cy="300" r="20" fill="#a1887f"/><circle cx="235" cy="300" r="20" fill="#a1887f"/>',
               '<path d="M245 300 q30 -10 30 -50 q10 -10 20 0" stroke="#a1887f" stroke-width="14" fill="none"/>')


def aladdin_cave():
    gold = "".join(f'<circle cx="{random.randint(20, 780)}" cy="{random.randint(400, 490)}" r="{random.randint(6, 12)}" fill="{random.choice(["#ffd54f", "#ffca28", "#ffb300"])}"/>' for _ in range(90))
    return svg(800, 500, sky("#4e342e", "#3e2723", "rock"), '<path d="M0 0 H800 V60 Q400 140 0 60 Z" fill="#2b1d14"/>',
               '<rect x="40" y="250" width="160" height="150" fill="#7b1fa2"/><path d="M40 270 H200 M40 300 H200 M40 330 H200" stroke="#ffd54f" stroke-width="4"/>',
               '<path d="M330 450 L360 400 H460 L490 450 Z" fill="#6d4c41"/>', ground("#5d4037", 440), gold)


# ---- things: the castle and the village -------------------------------------

def hair(colour, long=False):
    if long:
        return f'<path d="M28 42 Q28 14 50 16 Q72 14 72 42 L76 90 H24 Z" fill="{colour}"/>'
    return f'<path d="M30 38 Q30 16 50 18 Q70 16 70 38 Q62 28 50 28 Q38 28 30 38 Z" fill="{colour}"/>'


def king_item():
    return thing('<rect x="10" y="40" width="80" height="60" rx="8" fill="#b71c1c"/><rect x="18" y="4" width="64" height="60" rx="10" fill="#c62828"/>',
                 place(14, 20, 72, mark1(True, True)), '<rect x="20" y="86" width="60" height="14" fill="#ffc107"/>')


def storybook():
    return thing('<rect x="46" y="70" width="8" height="30" fill="#6d4c41"/><path d="M50 70 L8 60 V20 L50 30 Z" fill="#fff8e1" stroke="#8d6e63" stroke-width="3"/>',
                 '<path d="M50 70 L92 60 V20 L50 30 Z" fill="#fffde7" stroke="#8d6e63" stroke-width="3"/>',
                 "".join(f'<path d="M14 {y} L44 {y + 8}" stroke="#bcaaa4" stroke-width="2"/>' for y in (30, 38, 46)))


def cook():
    return thing(person("#ffcc99", "#fff", hair("#8d6e63"), '<rect x="34" y="70" width="32" height="30" fill="#ffccbc"/><circle cx="38" cy="47" r="4" fill="#ef9a9a"/><circle cx="62" cy="47" r="4" fill="#ef9a9a"/>'))


def bone():
    return thing('<rect x="20" y="44" width="60" height="12" rx="6" fill="#fafafa"/><circle cx="18" cy="42" r="9" fill="#fafafa"/><circle cx="18" cy="58" r="9" fill="#fafafa"/>',
                 '<circle cx="82" cy="42" r="9" fill="#fafafa"/><circle cx="82" cy="58" r="9" fill="#fafafa"/>')


def cake():
    return thing('<path d="M14 70 L50 30 L86 70 Z" fill="#e6b873"/><rect x="14" y="70" width="72" height="20" fill="#d7a35b"/><path d="M14 72 H86" stroke="#ffd54f" stroke-width="5"/>',
                 '<rect x="56" y="40" width="22" height="14" fill="#fff"/>')


def mattresses():
    stack = "".join(f'<rect x="{12 + random.randint(-3, 3)}" y="{y}" width="76" height="4" rx="2" fill="{random.choice(["#f48fb1", "#90caf9", "#fff59d", "#a5d6a7", "#ce93d8", "#ffcc80"])}"/>' for y in range(10, 92, 4))
    return thing('<rect x="8" y="92" width="6" height="8" fill="#6d4c41"/><rect x="86" y="92" width="6" height="8" fill="#6d4c41"/>', stack)


def pea():
    return thing('<circle cx="50" cy="50" r="34" fill="#7cb342"/><circle cx="38" cy="38" r="9" fill="#aed581"/>')


def daughter():
    return thing(person("#f1c27d", "#8d6e63", hair("#ffb300", long=True)), '<path d="M40 46 v6 M60 46 v6" stroke="#4fc3f7" stroke-width="3"/>')


def wheel():
    spokes = "".join(f'<path d="M50 40 L{50 + 34 * math.cos(a):.0f} {40 + 34 * math.sin(a):.0f}" stroke="#8d6e63" stroke-width="3"/>' for a in [i * math.pi / 4 for i in range(8)])
    return thing('<circle cx="50" cy="40" r="34" fill="none" stroke="#6d4c41" stroke-width="6"/>', spokes,
                 '<path d="M30 70 L20 100 M70 70 L80 100 M50 74 V100" stroke="#6d4c41" stroke-width="6"/><path d="M50 40 L90 20" stroke="#ffd54f" stroke-width="2"/>')


def thread():
    return thing('<rect x="30" y="20" width="40" height="60" rx="6" fill="#8d6e63"/><rect x="34" y="28" width="32" height="44" fill="#ffd54f"/>',
                 "".join(f'<path d="M34 {y} H66" stroke="#ffb300" stroke-width="2"/>' for y in range(32, 72, 6)), '<path d="M66 50 Q90 60 80 90" stroke="#ffd54f" stroke-width="3" fill="none"/>')


def hans():
    return thing(place(10, 0, 80, mark2(True)), '<path d="M50 80 Q30 96 60 98 Q90 99 70 80" stroke="#212121" stroke-width="4" fill="none"/>',
                 '<rect x="20" y="78" width="12" height="20" fill="#455a64"/><rect x="68" y="78" width="12" height="20" fill="#455a64"/>')


def goat():
    return thing('<ellipse cx="50" cy="56" rx="32" ry="18" fill="#eeeeee"/><path d="M28 70 V96 M40 70 V96 M60 70 V96 M72 70 V96" stroke="#9e9e9e" stroke-width="6"/>',
                 '<ellipse cx="20" cy="40" rx="12" ry="14" fill="#eeeeee"/><path d="M14 30 Q4 16 18 14 M24 28 Q32 14 40 22" stroke="#8d6e63" stroke-width="5" fill="none"/>',
                 '<circle cx="16" cy="40" r="2.5" fill="#000"/><path d="M16 54 l-4 10 l8 0 Z" fill="#bdbdbd"/>')


def crow():
    return thing('<ellipse cx="52" cy="56" rx="28" ry="20" fill="#212121"/><circle cx="28" cy="38" r="14" fill="#212121"/><path d="M16 38 L2 42 L16 44 Z" fill="#424242"/>',
                 '<circle cx="26" cy="34" r="3" fill="#fff"/><path d="M70 50 L96 64 L72 66 Z" fill="#212121"/><path d="M46 74 V94 M58 74 V94" stroke="#424242" stroke-width="4"/>')


def clog():
    return thing('<path d="M10 70 Q10 40 40 40 H70 Q92 44 92 66 Q92 80 70 80 H20 Q10 80 10 70 Z" fill="#d7a35b"/><ellipse cx="44" cy="52" rx="20" ry="8" fill="#8d6e63"/>')


def well_item():
    return thing('<rect x="16" y="50" width="68" height="46" fill="#9e9e9e"/><path d="M16 60 H84 M16 74 H84 M16 88 H84" stroke="#757575" stroke-width="2"/>',
                 '<ellipse cx="50" cy="50" rx="34" ry="10" fill="#212121"/><path d="M18 50 V10 M82 50 V10" stroke="#6d4c41" stroke-width="6"/>',
                 '<path d="M10 14 L50 0 L90 14 Z" fill="#8d6e63"/><path d="M50 14 V44" stroke="#a1887f" stroke-width="3"/>')


def beanpatch():
    return thing('<ellipse cx="50" cy="70" rx="48" ry="20" fill="#5d4037"/>', "".join(f'<path d="M{x} 66 q4 -6 8 0" stroke="#3e2723" stroke-width="3" fill="none"/>' for x in range(14, 86, 14)))


def beanstalk():
    leaves = "".join(f'<ellipse cx="{50 + (16 if i % 2 else -16)}" cy="{y}" rx="16" ry="8" fill="#43a047" transform="rotate({30 if i % 2 else -30} {50 + (16 if i % 2 else -16)} {y})"/>' for i, y in enumerate(range(8, 96, 12)))
    return thing('<path d="M50 100 Q30 80 50 60 Q70 40 50 20 Q36 8 50 0" stroke="#2e7d32" stroke-width="10" fill="none"/>', leaves)


def smith():
    return thing(person("#d2a679", "#5d4037", hair("#212121"), '<path d="M30 52 Q50 70 70 52 V60 Q50 76 30 60 Z" fill="#212121"/><rect x="36" y="68" width="28" height="32" fill="#3e2723"/>'))


def rope():
    return thing(''.join(f'<ellipse cx="50" cy="{30 + i * 6}" rx="{30 - i}" ry="10" fill="none" stroke="#a1887f" stroke-width="5"/>' for i in range(7)),
                 '<path d="M50 4 V24" stroke="#757575" stroke-width="4"/>')


def lantern():
    return thing('<circle cx="50" cy="56" r="44" fill="#ffe082" fill-opacity="0.3"/><path d="M40 10 Q50 0 60 10" stroke="#5d4037" stroke-width="5" fill="none"/>',
                 '<rect x="30" y="14" width="40" height="10" fill="#424242"/><rect x="32" y="24" width="36" height="52" fill="#fff59d" stroke="#424242" stroke-width="5"/>',
                 '<path d="M50 40 q-8 14 0 24 q8 -10 0 -24" fill="#ff9800"/><rect x="28" y="76" width="44" height="10" fill="#424242"/>')


def seller():
    return thing(person("#f1c27d", "#6d4c41", hair("#eeeeee"), '<path d="M34 50 Q50 90 66 50 Z" fill="#eeeeee"/><ellipse cx="50" cy="94" rx="24" ry="8" fill="#a1887f"/>'))


def beans():
    return thing("".join(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="7" fill="#795548"/><circle cx="{x - 3}" cy="{y - 2}" r="2" fill="#d7ccc8"/>' for x, y in ((30, 50), (50, 40), (70, 52), (40, 66), (62, 68))))


def matchgirl():
    return thing(person("#ffcc99", "#90a4ae", hair("#8d6e63", long=True)), '<rect x="40" y="72" width="20" height="12" fill="#ef5350"/><path d="M58 70 v-10" stroke="#5d4037" stroke-width="2"/><circle cx="58" cy="58" r="3" fill="#ff9800"/>')


def oven():
    return thing('<path d="M6 96 V50 Q50 0 94 50 V96 Z" fill="#a1887f"/><path d="M30 96 V64 Q50 44 70 64 V96 Z" fill="#3e2723"/><path d="M36 92 V68 Q50 54 64 68 V92 Z" fill="#ff7043"/>')


def bread():
    return thing('<ellipse cx="50" cy="60" rx="42" ry="26" fill="#d7a35b"/><ellipse cx="50" cy="54" rx="38" ry="20" fill="#e6b873"/>',
                 "".join(f'<path d="M{x} 42 q6 12 0 24" stroke="#a1724a" stroke-width="4" fill="none"/>' for x in (34, 50, 66)))


def appletree():
    apples = "".join(f'<circle cx="{random.randint(14, 86)}" cy="{random.randint(10, 56)}" r="5" fill="#e53935"/>' for _ in range(16))
    return thing('<rect x="42" y="50" width="16" height="50" fill="#5d4037"/><circle cx="50" cy="34" r="34" fill="#43a047"/><circle cx="24" cy="46" r="20" fill="#43a047"/><circle cx="76" cy="46" r="20" fill="#43a047"/>', apples)


def holle_item():
    return thing(person("#ffcc99", "#5c6bc0", hair("#eeeeee"), '<path d="M40 52 h20" stroke="#fff" stroke-width="5"/><rect x="34" y="68" width="32" height="32" fill="#fff"/>'))


def featherbed():
    return thing('<path d="M6 60 Q10 30 50 34 Q90 30 94 60 Q90 90 50 86 Q10 90 6 60 Z" fill="#fafafa" stroke="#e0e0e0" stroke-width="3"/>',
                 "".join(f'<path d="M{x} {y} q4 -8 8 0" stroke="#bdbdbd" fill="none" stroke-width="2"/>' for x, y in ((24, 54), (50, 50), (70, 62), (36, 70))))


def gold():
    return thing("".join(f'<circle cx="{x}" cy="{y}" r="14" fill="#ffc107" stroke="#ff8f00" stroke-width="3"/>' for x, y in ((34, 60), (56, 50), (66, 70), (44, 76))))


def signpost():
    arms = "".join(f'<path d="M50 {y} H{50 + d * 40} l{d * 8} 6 l{-d * 8} 6 H50 Z" fill="#a1887f"/>' for y, d in ((14, 1), (30, -1), (46, 1), (62, -1)))
    return thing('<rect x="46" y="8" width="8" height="92" fill="#6d4c41"/>', arms)


# ---- things: the forest and Wonderland --------------------------------------

def wolf():
    return thing('<rect x="4" y="60" width="92" height="36" rx="10" fill="#e3f2fd"/>', '<path d="M30 30 L22 6 L42 22 Z M70 30 L78 6 L58 22 Z" fill="#757575"/>',
                 '<ellipse cx="50" cy="44" rx="30" ry="24" fill="#9e9e9e"/><path d="M26 30 Q50 8 74 30 Q50 22 26 30 Z" fill="#fff"/>',
                 '<circle cx="40" cy="40" r="5" fill="#ffeb3b"/><circle cx="60" cy="40" r="5" fill="#ffeb3b"/><ellipse cx="50" cy="58" rx="12" ry="7" fill="#424242"/>',
                 '<path d="M42 62 l3 5 l3 -5 M52 62 l3 5 l3 -5" fill="#fff"/>')


def witch():
    return thing(person("#aed581", "#4a148c", hair("#9e9e9e"), '<path d="M20 26 H80 L50 -10 Z" fill="#212121"/><circle cx="43" cy="40" r="3" fill="#e53935"/><circle cx="57" cy="40" r="3" fill="#e53935"/><path d="M50 42 l6 10 h-6" fill="#8bc34a"/>', face=False))


def cage():
    bars = "".join(f'<path d="M{x} 20 V96" stroke="#757575" stroke-width="4"/>' for x in range(12, 92, 12))
    kids = place(14, 40, 40, person("#ffcc99", "#43a047", hair("#ffb300"))) + place(48, 40, 40, person("#ffcc99", "#e53935", hair("#ffb300", True)))
    return thing(kids, bars, '<path d="M8 20 H92 M8 96 H92" stroke="#757575" stroke-width="6"/>')


def dwarfs():
    one = lambda c: (person("#ffcc99", c, "", '<path d="M30 30 L50 -6 L70 30 Z" fill="' + c + '"/><path d="M36 50 Q50 76 64 50 Z" fill="#eeeeee"/>'))
    return thing("".join(place(i * 13, 40 - (i % 2) * 6, 38, one(c)) for i, c in enumerate(["#e53935", "#1e88e5", "#43a047", "#fdd835", "#8e24aa", "#ff7043", "#00897b"])))


def coffin():
    return thing('<path d="M10 70 L20 40 H80 L90 70 L80 90 H20 Z" fill="#b3e5fc" fill-opacity="0.6" stroke="#e1f5fe" stroke-width="3"/>',
                 '<circle cx="32" cy="62" r="9" fill="#ffebee"/><path d="M24 58 Q32 48 40 58" fill="#212121"/><rect x="40" y="56" width="40" height="14" rx="6" fill="#1e88e5"/>')


def hedge():
    roses = "".join(f'<circle cx="{random.randint(4, 96)}" cy="{random.randint(4, 96)}" r="3" fill="#f48fb1"/>' for _ in range(24))
    thorns = "".join(f'<path d="M{random.randint(0, 100)} {random.randint(0, 100)} q10 -20 20 0" stroke="#33691e" stroke-width="5" fill="none"/>' for _ in range(60))
    return thing('<rect x="0" y="10" width="100" height="90" fill="#2e7d32"/>', thorns, roses)


def rumpel():
    return thing('<path d="M34 100 L40 70 H60 L66 100" fill="#6d4c41"/>', person("#f1c27d", "#c62828", "", '<path d="M26 28 Q50 -10 74 28 Z" fill="#4e342e"/><path d="M34 50 Q50 100 66 50 Z" fill="#8d6e63"/>'),
                 '<path d="M72 70 l20 -20" stroke="#c62828" stroke-width="8"/>')


def rapunzel_item():
    return thing('<rect x="10" y="10" width="80" height="90" rx="30" fill="#3e2723"/>', place(15, 10, 70, person("#ffcc99", "#ab47bc", hair("#ffd54f", True))),
                 '<path d="M50 90 Q60 96 50 100" stroke="#ffd54f" stroke-width="12"/>')


def ball():
    return thing('<circle cx="50" cy="50" r="38" fill="#ffc107"/><circle cx="36" cy="36" r="10" fill="#fff59d"/><circle cx="64" cy="64" r="4" fill="#7cb342"/>')


def whiterabbit():
    return thing('<ellipse cx="50" cy="66" rx="24" ry="28" fill="#fafafa"/><rect x="34" y="52" width="32" height="30" fill="#e53935"/>',
                 '<circle cx="50" cy="32" r="16" fill="#fafafa"/><ellipse cx="42" cy="8" rx="5" ry="16" fill="#fafafa"/><ellipse cx="58" cy="8" rx="5" ry="16" fill="#fafafa"/>',
                 '<circle cx="44" cy="30" r="2.5" fill="#e91e63"/><circle cx="56" cy="30" r="2.5" fill="#e91e63"/><circle cx="72" cy="64" r="9" fill="#ffd54f"/>')


def bottle():
    return thing('<rect x="42" y="8" width="16" height="14" fill="#8d6e63"/><path d="M40 22 H60 V34 Q80 44 80 70 V92 H20 V70 Q20 44 40 34 Z" fill="#81d4fa" fill-opacity="0.8"/>',
                 '<rect x="26" y="56" width="48" height="22" fill="#fff"/><text x="50" y="72" font-family="serif" font-size="11" text-anchor="middle">DRINK ME</text>')


def cards():
    def card(x, suit_colour, label):
        return (f'<rect x="{x}" y="20" width="28" height="44" rx="3" fill="#fff" stroke="#bdbdbd"/><text x="{x + 14}" y="48" font-family="serif" font-size="16" fill="{suit_colour}" text-anchor="middle">{label}</text>'
                f'<path d="M{x + 6} 64 V96 M{x + 22} 64 V96" stroke="#212121" stroke-width="3"/><path d="M{x} 30 l-10 14 M{x + 28} 30 l10 14" stroke="#212121" stroke-width="3"/>')
    return thing(card(6, "#e53935", "♥2"), card(36, "#212121", "♠5"), card(66, "#e53935", "♦7"), '<path d="M90 40 L98 20" stroke="#e53935" stroke-width="5"/>')


def roses():
    flowers = "".join(f'<circle cx="{random.randint(10, 90)}" cy="{random.randint(10, 80)}" r="7" fill="{random.choice(["#fff", "#fff", "#e53935"])}"/>' for _ in range(26))
    return thing('<rect x="4" y="10" width="92" height="84" rx="30" fill="#2e7d32"/>', flowers)


def hatter():
    return thing(person("#ffcc99", "#3949ab", hair("#ff7043"), '<rect x="26" y="-2" width="48" height="30" fill="#4e342e"/><rect x="18" y="24" width="64" height="6" fill="#4e342e"/><rect x="26" y="16" width="48" height="6" fill="#e53935"/><rect x="60" y="8" width="10" height="8" fill="#fff"/>'))


def redcap():
    return thing(person("#ffcc99", "#e53935", '<path d="M26 40 Q24 12 50 12 Q76 12 74 40 L80 70 H20 Z" fill="#c62828"/>', '<path d="M60 86 h24 v14 h-24 Z" fill="#a1887f"/>'))


def paint():
    return thing('<path d="M24 34 H76 L70 92 H30 Z" fill="#9e9e9e"/><ellipse cx="50" cy="34" rx="26" ry="8" fill="#e53935"/><path d="M30 38 q4 20 0 30" stroke="#e53935" stroke-width="6"/>',
                 '<path d="M24 34 Q50 0 76 34" stroke="#616161" stroke-width="3" fill="none"/>')


def queen():
    return thing(person("#ffcc99", "#c62828", hair("#212121"), crown(50, 22, 36) + '<path d="M38 52 Q50 46 62 52" stroke="#000" stroke-width="2.5" fill="none"/><path d="M36 34 l12 4 M64 34 l-12 4" stroke="#000" stroke-width="3"/>'),
                 '<text x="50" y="92" font-family="serif" font-size="20" fill="#fff" text-anchor="middle">♥</text>')


def mirror():
    return thing('<ellipse cx="50" cy="42" rx="34" ry="38" fill="#ffc107"/><ellipse cx="50" cy="42" rx="27" ry="31" fill="#b3e5fc"/>',
                 '<path d="M34 30 Q40 20 52 18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="44" y="78" width="12" height="22" fill="#ffc107"/>')


# ---- things: the tinderbox land, the clouds and the sea ---------------------

def troll():
    return thing('<ellipse cx="50" cy="66" rx="44" ry="30" fill="#6d8b3a"/><circle cx="50" cy="40" r="30" fill="#7c9a45"/>',
                 '<circle cx="38" cy="34" r="9" fill="#fff"/><circle cx="62" cy="34" r="9" fill="#fff"/><circle cx="38" cy="36" r="4" fill="#000"/><circle cx="62" cy="36" r="4" fill="#000"/>',
                 '<path d="M50 40 Q66 56 52 64" fill="#5d7a2c"/><path d="M34 60 Q50 72 66 60" stroke="#3e2723" stroke-width="4" fill="none"/>',
                 '<path d="M24 16 Q30 2 38 14 M76 16 Q70 2 62 14" stroke="#5d4037" stroke-width="5" fill="none"/>')


def tinderwitch():
    return thing(person("#d7ccc8", "#283593", hair("#bdbdbd"), '<path d="M40 52 Q50 80 60 52 Z" fill="#ef9a9a"/>'),
                 '<rect x="30" y="70" width="40" height="30" fill="#64b5f6"/><path d="M30 80 H70 M30 90 H70 M40 70 V100 M50 70 V100 M60 70 V100" stroke="#e3f2fd" stroke-width="2"/>')


def apron():
    checks = "".join(f'<rect x="{x}" y="{y}" width="8" height="8" fill="#e3f2fd"/>' for x in range(24, 76, 16) for y in range(30, 90, 16))
    return thing('<path d="M24 22 H76 L84 92 H16 Z" fill="#1e88e5"/>', checks, '<path d="M24 22 Q10 10 4 20 M76 22 Q90 10 96 20" stroke="#1e88e5" stroke-width="4" fill="none"/>')


def dog(eye_r, eye_colour="#fff"):
    return thing('<ellipse cx="50" cy="72" rx="34" ry="22" fill="#8d6e63"/><path d="M24 90 V100 M76 90 V100" stroke="#6d4c41" stroke-width="8"/>',
                 '<ellipse cx="50" cy="40" rx="30" ry="26" fill="#a1887f"/><ellipse cx="20" cy="42" rx="10" ry="20" fill="#6d4c41"/><ellipse cx="80" cy="42" rx="10" ry="20" fill="#6d4c41"/>',
                 f'<circle cx="36" cy="36" r="{eye_r}" fill="{eye_colour}" stroke="#3e2723" stroke-width="2"/><circle cx="64" cy="36" r="{eye_r}" fill="{eye_colour}" stroke="#3e2723" stroke-width="2"/>',
                 f'<circle cx="36" cy="38" r="{eye_r / 2.5:.1f}" fill="#000"/><circle cx="64" cy="38" r="{eye_r / 2.5:.1f}" fill="#000"/><ellipse cx="50" cy="56" rx="7" ry="5" fill="#212121"/>')


def dog1():
    return dog(8)


def dog2():
    return dog(11)


def dog3():
    return dog(14, "#fff9c4")


def tinderbox():
    return thing('<rect x="14" y="40" width="72" height="46" rx="6" fill="#8d6e63"/><rect x="14" y="30" width="72" height="16" rx="4" fill="#a1887f"/>',
                 '<rect x="44" y="50" width="12" height="16" fill="#ffd54f"/><path d="M70 30 l10 -16 l6 10 l6 -14" stroke="#ff9800" stroke-width="3" fill="none"/>')


def princess():
    return thing(person("#ffcc99", "#f06292", hair("#ffd54f", True), crown(50, 20, 26)))


def cloudsign():
    return thing('<rect x="46" y="50" width="8" height="50" fill="#bdbdbd"/><rect x="4" y="10" width="92" height="50" rx="6" fill="#ffc107"/>',
                 '<path d="M20 40 Q26 22 40 30 Q48 16 62 26 Q76 24 76 40 Z" fill="#fff"/>')


def wife():
    return thing(person("#f1c27d", "#7b1fa2", hair("#5d4037"), '<rect x="30" y="66" width="40" height="34" fill="#fff"/>'),
                 '<path d="M86 20 V100" stroke="#8d6e63" stroke-width="5"/><path d="M78 92 H94 L90 100 H82 Z" fill="#a1887f"/>')


def hen():
    return thing('<path d="M10 80 Q50 98 90 80 L84 92 H16 Z" fill="#a1887f"/><ellipse cx="50" cy="56" rx="30" ry="22" fill="#d7a35b"/>',
                 '<circle cx="74" cy="38" r="12" fill="#d7a35b"/><path d="M84 38 l8 3 l-8 3 Z" fill="#ff9800"/><path d="M70 26 l3 -6 l3 6 l3 -6 l3 6" fill="#e53935"/>',
                 '<circle cx="76" cy="36" r="2" fill="#000"/><ellipse cx="30" cy="84" rx="9" ry="11" fill="#ffd54f"/>')


def giant():
    return thing('<path d="M0 100 V60 Q0 40 50 40 Q100 40 100 60 V100 Z" fill="#6d4c41"/><circle cx="50" cy="30" r="26" fill="#d2a679"/>',
                 '<path d="M24 22 Q50 -2 76 22 Q50 12 24 22 Z" fill="#3e2723"/><circle cx="40" cy="28" r="3.5" fill="#000"/><circle cx="60" cy="28" r="3.5" fill="#000"/>',
                 '<ellipse cx="50" cy="38" rx="6" ry="5" fill="#a1724a"/><path d="M36 46 Q50 54 64 46" stroke="#3e2723" stroke-width="3" fill="none"/>',
                 '<path d="M30 52 Q50 74 70 52" fill="#3e2723"/>')


def goose():
    return thing('<path d="M2 92 V30 H98 V92" fill="none" stroke="#ffc107" stroke-width="4"/>', "".join(f'<path d="M{x} 30 V92" stroke="#ffc107" stroke-width="2"/>' for x in range(14, 98, 12)),
                 '<ellipse cx="50" cy="70" rx="28" ry="18" fill="#ffd54f"/><path d="M68 62 Q80 40 72 30" stroke="#ffd54f" stroke-width="10" fill="none"/>',
                 '<circle cx="72" cy="30" r="8" fill="#ffd54f"/><path d="M78 30 l10 3 l-10 3 Z" fill="#ff9800"/><circle cx="73" cy="28" r="1.8" fill="#000"/>')


def duckling():
    return thing('<path d="M0 84 Q50 74 100 84 V100 H0 Z" fill="#4fc3f7"/><ellipse cx="50" cy="70" rx="28" ry="16" fill="#9e9e9e"/>',
                 '<circle cx="74" cy="46" r="12" fill="#9e9e9e"/><path d="M84 46 l10 3 l-10 4 Z" fill="#616161"/><circle cx="76" cy="44" r="2" fill="#000"/>')


def thumbelina():
    return thing('<ellipse cx="50" cy="76" rx="40" ry="14" fill="#43a047"/><path d="M50 76 L90 70" stroke="#2e7d32" stroke-width="2"/>',
                 place(36, 30, 30, person("#ffcc99", "#f48fb1", hair("#ffd54f", True))))


def mermaid():
    return thing('<path d="M40 64 Q30 90 46 100 Q60 96 54 84 Q70 96 76 86 Q62 70 60 64 Z" fill="#26a69a"/>',
                 place(10, 0, 80, person("#ffcc99", "#26a69a", hair("#e53935", True), '<path d="M44 50 h12" stroke="#000" stroke-width="2"/>', face=False)),
                 '<circle cx="45" cy="32" r="2.4" fill="#000"/><circle cx="55" cy="32" r="2.4" fill="#000"/>')


def pearl():
    return thing('<circle cx="50" cy="54" r="30" fill="#fafafa"/><circle cx="40" cy="44" r="8" fill="#fff"/><circle cx="50" cy="54" r="30" fill="none" stroke="#e0e0e0" stroke-width="3"/>')


def harp():
    strings = "".join(f'<path d="M{x} {30 + (x - 30) * 0.5:.0f} V86" stroke="#fff9c4" stroke-width="2"/>' for x in range(34, 80, 8))
    return thing('<path d="M24 92 V10 Q60 10 84 60 L84 92 Z" fill="none" stroke="#ffc107" stroke-width="8"/>', strings, '<rect x="18" y="88" width="72" height="8" fill="#ffc107"/>')


def seawitch():
    tentacles = "".join(f'<path d="M{x} 70 q{random.randint(-20, 20)} 20 {random.randint(-20, 20)} 30" stroke="#6a1b9a" stroke-width="8" fill="none"/>' for x in range(20, 90, 12))
    return thing(tentacles, person("#b39ddb", "#4a148c", hair("#eeeeee", True), '<path d="M40 54 Q50 60 60 54" stroke="#000" stroke-width="2" fill="none"/>'),
                 '<path d="M44 64 L50 74 L56 64 Z" fill="#ffccbc"/>')


def shell():
    ribs = "".join(f'<path d="M50 90 L{50 + 40 * math.cos(a):.0f} {60 - 40 * math.sin(a):.0f}" stroke="#f8bbd0" stroke-width="3"/>' for a in [math.pi * i / 8 for i in range(1, 8)])
    return thing('<path d="M10 60 A40 40 0 0 1 90 60 L50 90 Z" fill="#fce4ec"/>', ribs, '<path d="M60 20 q6 -6 12 0" stroke="#4fc3f7" stroke-width="3" fill="none"/>')


def emperor():
    return thing(person("#ffcc99", "#ffcc99", hair("#8d6e63"), crown(50, 22, 34) + '<rect x="34" y="84" width="32" height="16" fill="#90caf9"/>'))


def tailors():
    return thing(place(0, 20, 56, person("#f1c27d", "#6d4c41", hair("#212121"))), place(44, 20, 56, person("#d2a679", "#5d4037", hair("#3e2723"))),
                 '<rect x="10" y="68" width="80" height="6" fill="#8d6e63"/><path d="M14 74 V100 M86 74 V100" stroke="#6d4c41" stroke-width="5"/>')


def cloth():
    return thing('<rect x="16" y="40" width="68" height="20" rx="10" fill="#d7ccc8"/><circle cx="16" cy="50" r="10" fill="#a1887f"/><circle cx="84" cy="50" r="10" fill="#a1887f"/>',
                 '<path d="M30 60 Q40 80 34 96" stroke="#eeeeee" stroke-width="2" stroke-dasharray="3 4" fill="none"/>')


def lamp():
    return thing('<path d="M14 70 Q30 50 60 56 Q80 50 92 34 L86 60 Q74 80 50 80 Q24 80 14 70 Z" fill="#ffc107"/><ellipse cx="46" cy="52" rx="14" ry="6" fill="#ffb300"/>',
                 '<rect x="30" y="80" width="34" height="8" fill="#ffa000"/>')


# ---- the voices -------------------------------------------------------------

def king(lit):
    return thing(mark1(lit, True))


def hans_voice(lit):
    return thing(mark2(lit))


def prince(lit):
    glow = '<circle cx="50" cy="50" r="48" fill="#ffd54f" fill-opacity="0.35"/>' if lit else ""
    return thing(glow, '<path d="M14 70 Q10 46 34 46 Q38 26 58 32 Q80 30 82 52 Q96 56 88 74 Z" fill="#eceff1"/>',
                 place(26, 18, 48, person("#ffe0b2", "#ffc107", hair("#ffd54f"), crown(50, 22, 30), face=lit)))


def cat(lit):
    opacity = "1" if lit else "0.25"
    return thing(f'<g opacity="{opacity}"><path d="M14 50 Q50 84 86 50 Q50 64 14 50 Z" fill="#fff"/><path d="M14 50 Q50 84 86 50" stroke="#ab47bc" stroke-width="4" fill="none"/>',
                 "".join(f'<path d="M{x} {54 + 10 * math.sin(math.pi * (x - 14) / 72):.0f} V{62 + 10 * math.sin(math.pi * (x - 14) / 72):.0f}" stroke="#ce93d8" stroke-width="2"/>' for x in range(22, 86, 8)),
                 '<ellipse cx="34" cy="30" rx="10" ry="7" fill="#ffeb3b"/><ellipse cx="66" cy="30" rx="10" ry="7" fill="#ffeb3b"/>'
                 '<ellipse cx="34" cy="30" rx="2" ry="6" fill="#000"/><ellipse cx="66" cy="30" rx="2" ry="6" fill="#000"/></g>')


ROOMS = ["throne", "balcony", "hall", "kitchen", "library", "guestroom", "spinroom", "courtyard", "garden", "village", "smithy", "well",
         "meadow", "holle", "forest_edge", "deep_forest", "grandma", "gingerbread", "mine", "thornhedge", "clearing", "rapunzel",
         "rapunzel_top", "rabbit", "hall_of_doors", "alice_garden", "tea_party", "croquet", "bridge", "hollow_tree", "chamber1",
         "chamber2", "chamber3", "copper_castle", "cloudtop", "giant_gate", "giant_kitchen", "giant_hall", "harbor", "beach",
         "sea_cave", "city", "desert", "aladdin_cave"]
ITEMS = {"king": king_item, "storybook": storybook, "cook": cook, "bone": bone, "cake": cake, "mattresses": mattresses, "pea": pea,
         "daughter": daughter, "wheel": wheel, "thread": thread, "hans": hans, "goat": goat, "crow": crow, "clog": clog, "well_thing": well_item,
         "beanpatch": beanpatch, "beanstalk": beanstalk, "smith": smith, "rope": rope, "lantern": lantern, "seller": seller, "beans": beans,
         "matchgirl": matchgirl, "oven": oven, "bread": bread, "appletree": appletree, "holle_thing": holle_item, "featherbed": featherbed,
         "gold": gold, "signpost": signpost, "wolf": wolf, "witch": witch, "cage": cage, "dwarfs": dwarfs, "coffin": coffin, "hedge": hedge,
         "rumpel": rumpel, "rapunzel_thing": rapunzel_item, "ball": ball, "whiterabbit": whiterabbit, "bottle": bottle, "cards": cards,
         "roses": roses, "hatter": hatter, "redcap": redcap, "paint": paint, "queen": queen, "mirror": mirror, "troll": troll,
         "tinderwitch": tinderwitch, "apron": apron, "dog1": dog1, "dog2": dog2, "dog3": dog3, "tinderbox": tinderbox,
         "princess": princess, "cloudsign": cloudsign, "wife": wife, "hen": hen, "giant": giant, "goose": goose, "duckling": duckling,
         "thumbelina": thumbelina, "mermaid": mermaid, "pearl": pearl, "harp": harp, "seawitch": seawitch, "shell": shell,
         "emperor": emperor, "tailors": tailors, "cloth": cloth, "lamp": lamp}
VOICES = {"king_on": lambda: king(True), "king_off": lambda: king(False), "hans_on": lambda: hans_voice(True), "hans_off": lambda: hans_voice(False),
          "prince_on": lambda: prince(True), "prince_off": lambda: prince(False), "cat_on": lambda: cat(True), "cat_off": lambda: cat(False)}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {name: globals()[name] for name in ROOMS}
    drawings.update(ITEMS)
    drawings.update(VOICES)
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
    print(len(drawings), "pictures")
