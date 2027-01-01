"""Draws the picture at the top of the profile, after checking that every live demo answers.

    python dashboard/draw.py out        # out/wide.svg and out/tall.svg

Lettering is drawn as outlines, because a picture on GitHub can't load a font.
"""
import datetime as dt, html, math, pathlib, random, sys, time, urllib.request
import uharfbuzz as hb

HERE = pathlib.Path(__file__).parent
PAGES = "https://agreeablestructure95.github.io/"
DEMOS = {
    "Unmask": PAGES + "deepfake-detector/", "The Long Con": PAGES + "long-con/", "Tripwire": PAGES + "tripwire/", "Root Cause": PAGES + "root-cause/", "Normative": "https://request-for-answers-six.vercel.app/api/ready", "Code Three": PAGES + "code-three/", "Bullwhip": PAGES + "bullwhip/",
    "HoloCard": PAGES + "holocard-app/", "Paceline": PAGES + "paceline/",
}
STORY = [("2022", "M.Tech starts", "VIT Vellore"), ("2023", "Web intern", "WorxWide"), ("Jul 2026", "AI intern", "Bosch"), ("Now", "Ten projects", "built and tested")]
NEXT = ("Jul 2027", "Free for a", "full-time role")

def answers(url):
    for wait in (0, 5, 20):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "profile-check"}), timeout=40) as r:
                if r.status == 200: return True
        except Exception: pass
    return False

class Font:
    def __init__(self, name):
        self.font = hb.Font(hb.Face(hb.Blob.from_file_path(str(HERE / f"fonts/{name}.ttf")))); self.em = self.font.face.upem
    def text(self, s, x, y, size, fill, anchor="start", extra=""):
        buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(self.font, buf, {"kern": True, "liga": True}); k = size / self.em
        width = sum(p.x_advance for p in buf.glyph_positions) * k; at = x - {"start": 0, "middle": width / 2, "end": width}[anchor]; d = []
        for g, p in zip(buf.glyph_infos, buf.glyph_positions):
            pen = []; n = lambda a, b, at=at, p=p: f"{at + (a + p.x_offset) * k:.1f} {y - (b + p.y_offset) * k:.1f}"
            f = hb.DrawFuncs(); f.set_move_to_func(lambda a, b, c, n=n: c.append("M" + n(a, b))); f.set_line_to_func(lambda a, b, c, n=n: c.append("L" + n(a, b)))
            f.set_quadratic_to_func(lambda a, b, e, g_, c, n=n: c.append("Q" + n(a, b) + " " + n(e, g_))); f.set_cubic_to_func(lambda a, b, e, g_, h, i, c, n=n: c.append("C" + n(a, b) + " " + n(e, g_) + " " + n(h, i))); f.set_close_path_func(lambda c: c.append("Z"))
            self.font.draw_glyph(g.codepoint, f, pen); d += pen; at += p.x_advance * k
        self.width = width; return f'<path fill="{fill}" d="{"".join(d)}"{extra}/>'
BRUSH, BODY = Font("protest-revolution"), Font("source-sans")

def smooth(points):
    """A curve through every point."""
    p = [points[0], *points, points[-1]]; d = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for i in range(1, len(p) - 2):
        a, b, c, e = p[i - 1 : i + 3]; d += f"C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f} {c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f} {c[1]:.1f}"
    return d

def tail():
    """A tail that curls in on itself and thins to a point."""
    out, inn, n = [], [], 90
    for i in range(n + 1):
        t = i / n; a = math.radians(-38 - 830 * t); r = 37 * (1 - t) ** 0.8 + 3; cx, cy = 21, 109
        x, y, w = cx + r * math.cos(a), cy + r * math.sin(a), 9.5 * (1 - t) ** 0.75 + 1.1; out.append((x + w * math.cos(a), y + w * math.sin(a))); inn.append((x - w * math.cos(a), y - w * math.sin(a)))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in out + inn[::-1]) + "Z"

BACK = "M66 76C80 40 116 20 150 32C160 24 172 6 190 2C200 14 212 24 226 34C242 44 256 56 262 70C262 80 250 88 232 92C216 98 200 100 186 104C162 116 122 118 98 110C80 106 62 100 52 88Z"
def chameleon(x, y, scale, c, well):
    ridge = [(74, 62), (83, 50), (94, 40), (106, 33), (119, 29), (132, 28), (145, 30)]
    spikes = "".join(f"M{a - 5} {b + 4}L{a - 2} {b - 7}L{a + 6} {b + 1}Z" for a, b in ridge)
    spots = "".join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in [(88, 74, 4), (102, 60, 5), (104, 84, 5.5), (120, 48, 4), (122, 72, 6.5), (122, 96, 4), (140, 58, 5.5), (142, 84, 5.5), (158, 70, 4.5), (158, 94, 3.5), (172, 52, 3.4)])
    leg = lambda pts, w: f'<path d="{smooth(pts)}" fill="none" stroke="url(#skin)" stroke-width="{w}" stroke-linecap="round"/><path d="{smooth(pts)}" fill="none" stroke="{c["ink"]}" stroke-opacity=".16" stroke-width="{w}" stroke-linecap="round"/>'
    near = lambda pts, w: f'<path d="{smooth(pts)}" fill="none" stroke="url(#skin)" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    toes = lambda a, b: f'<path d="M{a - 9} {b + 13}C{a - 14} {b + 2} {a - 6} {b - 5} {a} {b - 3}C{a + 6} {b - 5} {a + 14} {b + 2} {a + 9} {b + 13}L{a + 2} {b + 9}L{a - 2} {b + 9}Z" fill="url(#skin)"/>'
    lid = "" if well else f'<path d="M203 50A15 15 0 0 1 233 50Z" fill="{c["ink"]}" opacity=".5"/>'
    return f'''<g transform="translate({x} {y}) scale({scale})">
{leg([(112, 104), (124, 122), (116, 140)], 11)}{leg([(178, 100), (166, 120), (174, 140)], 11)}
<path d="{tail()}" fill="url(#skin)"/><path d="M46 92L58 78L78 72L80 104L58 100Z" fill="url(#skin)"/><path d="{BACK}" fill="url(#skin)"/><path d="{spikes}" fill="url(#skin)"/>
<path d="M190 2C200 14 212 24 226 34C214 36 200 34 190 40C186 28 186 14 190 2Z" fill="{c["ink"]}" opacity=".13"/><g fill="{c["ink"]}" opacity=".17">{spots}</g>
<path d="M76 62C94 40 122 28 150 34" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="3" stroke-linecap="round"/>
{near([(92, 98), (76, 118), (88, 140)], 14)}{near([(196, 96), (208, 118), (200, 140)], 13)}{toes(88, 138)}{toes(200, 138)}{toes(116, 139)}{toes(174, 139)}
<path d="M262 70C250 76 236 77 220 74" fill="none" stroke="{c["ink"]}" stroke-width="2.6" stroke-linecap="round"/>
<circle cx="218" cy="50" r="17" fill="url(#skin)"/><circle cx="218" cy="50" r="17" fill="#fff" opacity=".45"/><circle cx="218" cy="50" r="11" fill="none" stroke="{c["ink"]}" stroke-opacity=".3" stroke-width="1.6"/>
<circle cx="221" cy="50" r="5.6" fill="{c["ink"]}"><animate attributeName="cx" values="222;222;214;214;222" keyTimes="0;.55;.6;.8;.85" dur="7s" repeatCount="indefinite"/></circle><circle cx="223" cy="48" r="1.7" fill="#fff"/>{lid}</g>'''

INK, SOFT, GOLD, BLACK = "#fff6ee", "#ffe3d8", "#ffe0a6", "#1a0d0d"
PAPER, NOW = "#f3e4d3", "#ffb45c"

def lantern(x, y, colour, lit=True):
    """A paper lantern hung at a point on the wire."""
    body = f"M{x - 13} {y + 15}C{x - 23} {y + 24} {x - 23} {y + 42} {x - 13} {y + 51}H{x + 13}C{x + 23} {y + 42} {x + 23} {y + 24} {x + 13} {y + 15}Z"
    if not lit: return f'<path d="M{x} {y}V{y + 10}" stroke="#1a0d0d" stroke-width="2"/><path d="{body}" fill="#4a0507" stroke="{colour}" stroke-width="2" stroke-dasharray="3 5" stroke-linecap="round"/>'
    ribs = "".join(f'<path d="M{x - w} {y + 15 + d}Q{x} {y + 20 + d} {x + w} {y + 15 + d}" fill="none" stroke="#8a0606" stroke-opacity=".5" stroke-width="1.5"/>' for d, w in ((6, 18), (13, 20.5), (20, 20.5), (27, 18)))
    return f'<circle cx="{x}" cy="{y + 33}" r="46" fill="{colour}" opacity=".34" filter="url(#haze)"/><path d="M{x} {y}V{y + 10}" stroke="#1a0d0d" stroke-width="2"/><path d="{body}" fill="{colour}"/><ellipse cx="{x}" cy="{y + 35}" rx="10" ry="12" fill="#fff6d8" opacity=".6"/>{ribs}<path d="M{x - 9} {y + 10}H{x + 9}V{y + 15}H{x - 9}ZM{x - 9} {y + 51}H{x + 9}V{y + 55}H{x - 9}Z" fill="#1a0d0d"/>'

def swipe(x, y, w, h, seed):
    """One stroke of a dry brush: solid in the middle, broken where the bristles run out."""
    r = random.Random(seed); n = 17; o = []
    for i in range(n):
        t = i / (n - 1); edge = abs(t - .5) * 2; a = x + r.uniform(0, 16) + 20 * edge ** 3; e = x + w - r.uniform(0, 70) - 46 * edge ** 2; yy = y + h * t; th = h / n * r.uniform(1.15, 1.75); lift = r.uniform(-3, 3)
        o.append(f"M{a:.0f} {yy - th / 2:.1f}Q{(a + e) / 2:.0f} {yy - th / 2 + lift - 5:.1f} {e:.0f} {yy - th * .2:.1f}L{e + r.uniform(4, 16):.0f} {yy:.1f}L{e - 6:.0f} {yy + th * .3:.1f}Q{(a + e) / 2:.0f} {yy + th / 2 + lift - 5:.1f} {a + 4:.0f} {yy + th / 2:.1f}Z")
    return f'<path d="{"".join(o)}" fill="{BLACK}"/>'

def sign(name, on, i, w, h, size):
    """A shop sign with one project's name on it, in a file of its own so it can carry its own link. Lit while the demo answers."""
    size = min(size, 9.6 * size / len(name) + 1); word = lambda fill: BRUSH.text(name, w / 2, h / 2 + size / 3, size, fill, "middle"); red = "#ff3527"
    frame = lambda c, t: f'<rect x="5" y="5" width="{w - 10}" height="{h - 10}" rx="3" fill="none" stroke="{c}" stroke-width="{t}"/>'
    lit = f'<g class="buzz"><g filter="url(#glow)">{frame(red, 2.6)}{word(red)}</g>{word(INK)}</g>' if on else frame("#5a5053", 2) + word("#8b8184")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{name}{"" if on else ", live demo not answering"}</title><style>.buzz{{animation:buzz 13s -{i * 2.7}s infinite}}@keyframes buzz{{0%,91%,93%,95%,100%{{opacity:1}}92%{{opacity:.6}}94%{{opacity:.75}}}}@media (prefers-reduced-motion:reduce){{.buzz{{animation:none}}}}</style>'
      f'<defs><filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="{w}" height="{h}" rx="7" fill="{BLACK}"/>{lit}</svg>\n')

def street(W, top, base, seed, quiet):
    """Two rows of buildings with a few people still awake."""
    r = random.Random(seed); o = []
    for layer, (fill, lo, hi, warm) in enumerate((("#6f0507", .45, 1, .10), ("#430507", .1, .62, .16))):
        x = -10
        while x < W:
            w = r.randint(58, 104); y = base - (base - top) * r.uniform(lo, hi); o.append(f'<path d="M{x} {base}V{y:.0f}H{x + w}V{base}Z" fill="{fill}"/>')
            for wy in range(int(y) + 13, int(base) - 14, 19):
                for wx in range(x + 11, x + w - 13, 16):
                    if r.random() < warm and not quiet(wx, wy): o.append(f'<rect x="{wx}" y="{wy}" width="7" height="9" fill="{r.choice(["#ffcf87", "#ffcf87", "#f3e4d3", "#ff7a5c"])}" opacity="{r.uniform(.3, .75):.2f}"/>')
            x += w + r.randint(0, 5)
    return "".join(o)

def picture(kind, up, day):
    wide = kind == "wide"; W, H = (860, 548) if wide else (400, 706); P = 36 if wide else 24; o = []; r = random.Random(7)
    good = sum(up.values()); well = good == len(up); say = f"{good} of {len(up)} live demos answering"; when = f"checked {day.day} {day:%B %Y}"; ground = 490 if wide else 638
    coat = ["#fff0da", "#f6c78f", "#dba578", "#f3e4d3", "#ffd08a", "#c98a5e"] if well else ["#77787d", "#8b8c91", "#66676c", "#808187", "#5d5e62", "#8f9095"]
    skin = "".join(f'<stop offset="{i / 5:.2f}" stop-color="{k}">' + f'<animate attributeName="stop-color" values="{";".join(coat[i:] + coat[:i] + [k])}" dur="18s" repeatCount="indefinite"/></stop>' for i, k in enumerate(coat))
    o.append(f'<style>.rain{{animation:fall .9s linear infinite}}@keyframes fall{{from{{transform:translate(18px,-90px)}}to{{transform:none}}}}.buzz{{animation:buzz 13s infinite}}@keyframes buzz{{0%,91%,93%,95%,100%{{opacity:1}}92%{{opacity:.6}}94%{{opacity:.75}}}}@media (prefers-reduced-motion:reduce){{.rain,.buzz{{animation:none}}}}</style>'
      f'<defs><radialGradient id="sky" gradientUnits="userSpaceOnUse" cx="{590 if wide else 190}" cy="{270 if wide else 345}" r="{560 if wide else 470}"><stop offset="0" stop-color="#ee1212"/><stop offset=".34" stop-color="#cf0405"/><stop offset=".72" stop-color="#ab0202"/><stop offset="1" stop-color="#7d0405"/></radialGradient><linearGradient id="wet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0d0d"/><stop offset="1" stop-color="#0d0606"/></linearGradient>'
      f'<linearGradient id="skin" gradientUnits="userSpaceOnUse" x1="0" y1="140" x2="250" y2="10">{skin}</linearGradient><clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath><filter id="haze" x="-60%" y="-90%" width="220%" height="280%"><feGaussianBlur stdDeviation="14"/></filter><filter id="glow" x="-20%" y="-70%" width="140%" height="240%"><feGaussianBlur stdDeviation="3.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2 5"/></filter><filter id="ink" x="-10%" y="-10%" width="125%" height="125%"><feDropShadow dx="6" dy="6" stdDeviation="0" flood-color="{BLACK}"/></filter></defs><g clip-path="url(#card)">')
    texts = (96, 240, 388, 560, 770); o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>{street(W, 225 if wide else 440, ground, 11 if wide else 5, (lambda x, y: 398 < y < 474 and any(abs(x + 3 - c) < 74 for c in texts)) if wide else (lambda x, y: y < 634))}')
    o.append(f'<rect y="{ground}" width="{W}" height="{H - ground}" fill="url(#wet)"/>')
    pools = [(x, NOW if x == 560 else PAPER, .5) for x in texts[:4]] if wide else [(70, "#ff3b2e", .5), (190, NOW, .4), (320, "#ff3b2e", .5)]
    o.append('<g filter="url(#blur)">' + "".join(f'<ellipse cx="{x}" cy="{ground + 8 + j * 13}" rx="{(34, 24, 30, 16)[j]}" ry="3.4" fill="{c}" opacity="{op * (1, .75, .5, .3)[j]:.2f}"/>' for x, c, op in pools for j in range(4)) + "</g>")
    if wide:
        o.append(swipe(16, 34, 738, 70, 4)); o.append(BRUSH.text("Siddharth T. Selvan", P + 4, 95, 82, INK)); o.append(BODY.text("I build machine learning and test it on data it has never seen.", P, 146, 20.5, INK))
        o.append(BRUSH.text(say, W - P, 141, 18.5, GOLD if well else INK, "end")); o.append(BODY.text(when, W - P, 161, 14, SOFT, "end"))
        pts = [(-20, 346), (96, 350), (240, 348), (388, 350), (560, 346), (680, 336)]; bud = (786, 290); cx, cy, k = 396, 170, 1.16
    else:
        o.append(swipe(6, 30, 356, 132, 9)); o.append(BRUSH.text("Siddharth", P, 86, 77, INK)); o.append(BRUSH.text("T. Selvan", P, 152, 77, INK))
        for i, l in enumerate(("I build machine learning and test", "it on data it has never seen.")): o.append(BODY.text(l, P, 194 + 26 * i, 21, INK))
        o.append(BRUSH.text(say, P, 252, 21, GOLD if well else INK)); o.append(BODY.text(when, P, 273, 15, SOFT))
        pts = [(-20, 428), (90, 430), (200, 428), (330, 422)]; bud = (366, 352); cx, cy, k = 38, 274, 1.02
    d = smooth(pts); o.append(f'<path d="{d}" fill="none" stroke="{BLACK}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#ff8a6e" stroke-opacity=".6" stroke-width="1.5" transform="translate(0 -2.6)"/>')
    ex, ey = pts[-1]; o.append(f'<path d="M{ex} {ey}C{ex + (bud[0] - ex) * .5:.0f} {ey - 4} {bud[0]} {bud[1] + 34} {bud[0]} {bud[1] - 2}" fill="none" stroke="{BLACK}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 9"/>')
    if wide:
        for i, (x, (a, b, e)) in enumerate(zip(texts, STORY)):
            now = i == 3; o.append(lantern(x, 350, NOW if now else PAPER)); o.append(BRUSH.text(a, x, 428, 23, GOLD if now else INK, "middle")); o.append(BODY.text(b, x, 448, 16, INK, "middle")); o.append(BODY.text(e, x, 467, 16, SOFT, "middle"))
        a, b, e = NEXT; o.append(BRUSH.text(a, 770, 428, 23, GOLD, "middle")); o.append(BODY.text(b, 770, 448, 16, INK, "middle")); o.append(BODY.text(e, 770, 467, 16, INK, "middle"))
        o.append(f'<path d="M770 406C770 390 784 376 786 358" fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>')
    else:
        for i, (a, b, e) in enumerate(STORY + [NEXT]):
            y = 474 + i * 35; now = i == 3; later = i == 4; c = NOW if now or later else PAPER
            o.append(f'<ellipse cx="{P + 8}" cy="{y - 6}" rx="6.5" ry="8" fill="{"none" if later else c}"' + (f' stroke="{c}" stroke-width="2" stroke-dasharray="3 3"/>' if later else "/>"))
            o.append(BRUSH.text(a, P + 30, y, 23, GOLD if now or later else INK)); o.append(BODY.text(f"{b} {e}" if i in (3, 4) else f"{b}, {e}", P + 128, y - 1, 17.5, INK))
    mx, my = cx + 261 * k, cy + 71 * k; bx, by = bud
    o.append(lantern(bx, by - 2, GOLD, False)); reach = f"M{mx:.0f} {my:.0f}C{mx + (bx - mx) * .35:.0f} {my + 14:.0f} {mx + (bx - mx) * .6:.0f} {by + 48:.0f} {bx - 21:.0f} {by + 34:.0f}"
    o.append(f'<path d="{reach}" fill="none" stroke="#ffb7a3" stroke-width="4.6" stroke-linecap="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;100;0;0;100;100" keyTimes="0;.42;.46;.86;.9;1" dur="7s" repeatCount="indefinite" begin="-3.5s"/></path>')
    o.append(f'<g filter="url(#ink)">{chameleon(cx, cy, k, {"ink": BLACK}, well)}</g>')
    drops = "".join(f"M{x} {y}l{-l * .2:.1f} {l}" for x, y, l in ((r.randint(0, W + 40), r.randint(-90, H), r.randint(12, 24)) for _ in range(70 if wide else 60)))
    o.append(f'<path class="rain" d="{drops}" stroke="#ffe9dc" stroke-opacity=".28" stroke-width="1.3" stroke-linecap="round"/></g>')
    if not well: say += ". Not answering: " + ", ".join(n for n, ok in up.items() if not ok)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{html.escape("Siddharth T. Selvan. " + say + ", " + when)}</title>{"".join(o)}</svg>\n'

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); day = dt.datetime.now(dt.timezone(dt.timedelta(hours=5.5))).date()
    up = {n: answers(u) for n, u in DEMOS.items()}; print(up)
    for kind in ("wide", "tall"): (out / f"{kind}.svg").write_text(picture(kind, up, day), "utf8")
    for i, (n, ok) in enumerate(up.items()):
        for kind, size in (("wide", (160, 54, 28)), ("tall", (134, 50, 24))): (out / f"{n.lower().removeprefix('the ').replace(' ', '-')}-{kind}.svg").write_text(sign(n, ok, i, *size), "utf8")
    (out / "status.txt").write_text("".join(f"{n} {'answering' if ok else 'NOT ANSWERING'}\n" for n, ok in up.items()))
