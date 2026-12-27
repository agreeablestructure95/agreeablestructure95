"""Draws the picture at the top of the profile, after checking that every live demo answers.

    python dashboard/draw.py out        # out/wide.svg and out/tall.svg

Lettering is drawn as outlines, because a picture on GitHub can't load a font.
"""
import datetime as dt, html, math, pathlib, random, sys, time, urllib.request
import uharfbuzz as hb

HERE = pathlib.Path(__file__).parent
PAGES = "https://agreeablestructure95.github.io/"
DEMOS = {
    "Unmask": PAGES + "deepfake-detector/", "Tripwire": PAGES + "tripwire/", "Normative": "https://request-for-answers-six.vercel.app/api/ready",
    "HoloCard": PAGES + "holocard-app/", "Paceline": PAGES + "paceline/",
}
STORY = [("2022", "M.Tech starts", "VIT Vellore"), ("2023", "Web intern", "WorxWide"), ("Jul 2026", "AI intern", "Bosch"), ("Now", "Six projects", "built and tested")]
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
NAME, LABEL, BODY = Font("archivo-name"), Font("archivo-label"), Font("source-sans")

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

INK, SOFT = "#fff3ea", "#cdbfe6"
SIGNS = {"Unmask": "#ff5c8a", "Tripwire": "#ffb03a", "Normative": "#5fe6a4", "HoloCard": "#b79bff", "Paceline": "#4fdcff"}
AMBER, PINK, DEAD = "#ffb347", "#ff5c8a", "#5b5274"

def lantern(x, y, colour, lit=True):
    """A paper lantern hung at a point on the wire."""
    body = f"M{x - 13} {y + 15}C{x - 23} {y + 24} {x - 23} {y + 42} {x - 13} {y + 51}H{x + 13}C{x + 23} {y + 42} {x + 23} {y + 24} {x + 13} {y + 15}Z"
    if not lit: return f'<path d="M{x} {y}V{y + 10}" stroke="#1b1030" stroke-width="2"/><path d="{body}" fill="#2a1a48" stroke="{colour}" stroke-width="2" stroke-dasharray="3 5" stroke-linecap="round"/>'
    ribs = "".join(f'<path d="M{x - w} {y + 15 + d}Q{x} {y + 20 + d} {x + w} {y + 15 + d}" fill="none" stroke="#7a2a12" stroke-opacity=".38" stroke-width="1.5"/>' for d, w in ((6, 18), (13, 20.5), (20, 20.5), (27, 18)))
    return f'<circle cx="{x}" cy="{y + 33}" r="46" fill="{colour}" opacity=".2" filter="url(#haze)"/><path d="M{x} {y}V{y + 10}" stroke="#1b1030" stroke-width="2"/><path d="{body}" fill="{colour}"/><ellipse cx="{x}" cy="{y + 35}" rx="10" ry="12" fill="#fff6d8" opacity=".6"/>{ribs}<path d="M{x - 9} {y + 10}H{x + 9}V{y + 15}H{x - 9}ZM{x - 9} {y + 51}H{x + 9}V{y + 55}H{x - 9}Z" fill="#1b1030"/>'

def sign(name, x, y, w, h, on, i):
    """A shop sign with the project's name in neon tube. Its light is on while the demo answers."""
    c = SIGNS[name]; size = min(22, h * .48); word = lambda fill, extra="": LABEL.text(name, x + w / 2, y + h / 2 + size * .35, size, fill, "middle", extra)
    board = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#170d2b"/>'
    if not on: return board + f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="6" fill="none" stroke="{DEAD}" stroke-width="2"/>' + word(DEAD)
    tube = f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="6" fill="none" stroke="{c}" stroke-width="2.6"/>'
    return f'<g class="buzz" style="animation-delay:-{i * 2.7}s"><rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" rx="16" fill="{c}" opacity=".34" filter="url(#haze)"/>{board}{tube}<g filter="url(#glow)">{word(c)}</g>{word("#fff", f' opacity=".82"')}</g>'

def street(W, top, base, seed, quiet):
    """Two rows of buildings with a few people still awake."""
    r = random.Random(seed); o = []
    for layer, (fill, lo, hi, warm) in enumerate((("#2c1a50", .45, 1, .10), ("#20123e", .1, .62, .16))):
        x = -10
        while x < W:
            w = r.randint(58, 104); y = base - (base - top) * r.uniform(lo, hi); o.append(f'<path d="M{x} {base}V{y:.0f}H{x + w}V{base}Z" fill="{fill}"/>')
            for wy in range(int(y) + 13, int(base) - 14, 19):
                for wx in range(x + 11, x + w - 13, 16):
                    if r.random() < warm and not quiet(wx, wy): o.append(f'<rect x="{wx}" y="{wy}" width="7" height="9" fill="{r.choice(["#ffcf87", "#ffcf87", "#8fd6ff", "#ff9dbd"])}" opacity="{r.uniform(.3, .75):.2f}"/>')
            x += w + r.randint(0, 5)
    return "".join(o)

def picture(kind, up, day):
    wide = kind == "wide"; W, H = (860, 590) if wide else (400, 880); P = 36 if wide else 24; o = []; r = random.Random(7)
    good = sum(up.values()); well = good == len(up); say = f"{good} of {len(up)} live demos answering"; when = f"checked {day.day} {day:%B %Y}"; ground = 520 if wide else 800
    foil = ["#5fe6a4", "#4fdcff", "#b79bff", "#ff7fb0", "#ffb45e", "#f2e66b"] if well else ["#8d86a3", "#a29bb8", "#7f7896", "#9a93b0", "#8a839f", "#a8a1bd"]
    skin = "".join(f'<stop offset="{i / 5:.2f}" stop-color="{k}">' + f'<animate attributeName="stop-color" values="{";".join(foil[i:] + foil[:i] + [k])}" dur="18s" repeatCount="indefinite"/></stop>' for i, k in enumerate(foil))
    o.append(f'<style>.rain{{animation:fall .9s linear infinite}}@keyframes fall{{from{{transform:translate(18px,-90px)}}to{{transform:none}}}}.buzz{{animation:buzz 13s infinite}}@keyframes buzz{{0%,91%,93%,95%,100%{{opacity:1}}92%{{opacity:.55}}94%{{opacity:.7}}}}@media (prefers-reduced-motion:reduce){{.rain,.buzz{{animation:none}}}}</style>'
      f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1140"/><stop offset=".5" stop-color="#41205f"/><stop offset=".86" stop-color="#8a2f66"/><stop offset="1" stop-color="#8a2f66"/></linearGradient><linearGradient id="wet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0f31"/><stop offset="1" stop-color="#0f0820"/></linearGradient>'
      f'<linearGradient id="skin" gradientUnits="userSpaceOnUse" x1="0" y1="140" x2="250" y2="10">{skin}</linearGradient><clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath><filter id="haze" x="-60%" y="-90%" width="220%" height="280%"><feGaussianBlur stdDeviation="14"/></filter><filter id="glow" x="-20%" y="-70%" width="140%" height="240%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2 5"/></filter></defs><g clip-path="url(#card)">')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>{street(W, 190 if wide else 420, ground, 11 if wide else 5, (lambda x, y: 372 < y < 445 and any(abs(x + 3 - c) < 72 for c in (96, 240, 388, 560, 770))) if wide else (lambda x, y: y < 608))}')
    signs = []; n = len(DEMOS)
    if wide:
        gap, w, h = 14, (W - 2 * P - 14 * (n - 1)) / n, 48; signs = [sign(k, P + i * (w + gap), ground - 62, w, h, up[k], i) for i, k in enumerate(DEMOS)]
    else:
        w, h = (W - 2 * P - 12) / 2, 46; spots = [(P, 0), (P + w + 12, 0), (P, 1), (P + w + 12, 1), (P + (w + 12) / 2, 2)]; signs = [sign(k, x, ground - 186 + row * 60, w, h, up[k], i) for i, (k, (x, row)) in enumerate(zip(DEMOS, spots))]
    o.append(f'<rect y="{ground}" width="{W}" height="{H - ground}" fill="url(#wet)"/>')
    last = signs if wide else signs[2:]
    o.append(f'<g opacity=".5" filter="url(#blur)" transform="translate(0 {2 * ground}) scale(1 -1)"><svg y="{ground - (H - ground)}" width="{W}" height="{H - ground}" viewBox="0 {ground - (H - ground)} {W} {H - ground}">{"".join(last)}</svg></g>' + "".join(signs))
    if wide:
        o.append(NAME.text("Siddharth T. Selvan", P, 78, 47, INK)); o.append(BODY.text("I build machine learning and test it on data it has never seen.", P, 114, 22.5, INK))
        o.append(LABEL.text(say, W - P, 62, 15, "#8dffc4" if well else "#ff9c8f", "end")); o.append(BODY.text(when, W - P, 81, 14, SOFT, "end"))
        pts = [(-20, 318), (96, 322), (240, 320), (388, 322), (560, 318), (680, 308)]; hang = [96, 240, 388, 560]; bud = (786, 262); cx, cy, k = 396, 142, 1.16
    else:
        o.append(NAME.text("Siddharth", P, 66, 43, INK)); o.append(NAME.text("T. Selvan", P, 110, 43, INK))
        for i, l in enumerate(("I build machine learning and test", "it on data it has never seen.")): o.append(BODY.text(l, P, 146 + 26 * i, 21, INK))
        o.append(LABEL.text(say, P, 214, 16, "#8dffc4" if well else "#ff9c8f")); o.append(BODY.text(when, P, 235, 15, SOFT))
        pts = [(-20, 392), (90, 394), (200, 392), (330, 386)]; hang = []; bud = (366, 316); cx, cy, k = 38, 238, 1.02
    d = smooth(pts); o.append(f'<path d="{d}" fill="none" stroke="#120926" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#ff9ec4" stroke-opacity=".55" stroke-width="1.6" transform="translate(0 -2.6)"/>')
    ex, ey = pts[-1]; o.append(f'<path d="M{ex} {ey}C{ex + (bud[0] - ex) * .5:.0f} {ey - 4} {bud[0]} {bud[1] + 34} {bud[0]} {bud[1] - 2}" fill="none" stroke="{SOFT}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 9"/>')
    if wide:
        for i, (x, (a, b, e)) in enumerate(zip(hang, STORY)):
            now = i == 3; o.append(lantern(x, 322, PINK if now else AMBER)); o.append(LABEL.text(a, x, 396, 16.5, "#ff9dbd" if now else INK, "middle")); o.append(BODY.text(b, x, 416, 16, INK, "middle")); o.append(BODY.text(e, x, 435, 16, SOFT, "middle"))
        a, b, e = NEXT; o.append(LABEL.text(a, 770, 396, 16.5, "#ff9dbd", "middle")); o.append(BODY.text(b, 770, 416, 16, INK, "middle")); o.append(BODY.text(e, 770, 435, 16, INK, "middle"))
        o.append(f'<path d="M770 378C770 360 784 346 786 330" fill="none" stroke="#ff9dbd" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>')
    else:
        for i, (a, b, e) in enumerate(STORY + [NEXT]):
            y = 440 + i * 37; now = i == 3; later = i == 4; c = PINK if now or later else AMBER
            o.append(f'<circle cx="{P + 8}" cy="{y - 5.5}" r="13" fill="{c}" opacity="{0 if later else .3}"/><ellipse cx="{P + 8}" cy="{y - 5.5}" rx="6.5" ry="8" fill="{"none" if later else c}"' + (f' stroke="{c}" stroke-width="2" stroke-dasharray="3 3"/>' if later else "/>"))
            o.append(LABEL.text(a, P + 30, y, 17, "#ff9dbd" if now or later else INK)); o.append(BODY.text(f"{b} {e}" if i in (3, 4) else f"{b}, {e}", P + 118, y, 18, INK))
    mx, my = cx + 261 * k, cy + 71 * k; bx, by = bud
    o.append(lantern(bx, by - 2, PINK, False)); reach = f"M{mx:.0f} {my:.0f}C{mx + (bx - mx) * .35:.0f} {my + 14:.0f} {mx + (bx - mx) * .6:.0f} {by + 48:.0f} {bx - 21:.0f} {by + 34:.0f}"
    o.append(f'<path d="{reach}" fill="none" stroke="#ff6f9f" stroke-width="4.4" stroke-linecap="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;100;0;0;100;100" keyTimes="0;.42;.46;.86;.9;1" dur="7s" repeatCount="indefinite" begin="-3.5s"/></path>')
    o.append(chameleon(cx, cy, k, {"ink": "#1b1030"}, well))
    drops = "".join(f"M{x} {y}l{-l * .2:.1f} {l}" for x, y, l in ((r.randint(0, W + 40), r.randint(-90, H), r.randint(12, 24)) for _ in range(70 if wide else 60)))
    o.append(f'<path class="rain" d="{drops}" stroke="#cfe4ff" stroke-opacity=".26" stroke-width="1.3" stroke-linecap="round"/></g>')
    if not well: say += ". Not answering: " + ", ".join(n for n, ok in up.items() if not ok)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{html.escape("Siddharth T. Selvan. " + say + ", " + when)}</title>{"".join(o)}</svg>\n'

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); day = dt.datetime.now(dt.timezone(dt.timedelta(hours=5.5))).date()
    up = {n: answers(u) for n, u in DEMOS.items()}; print(up)
    for kind in ("wide", "tall"): (out / f"{kind}.svg").write_text(picture(kind, up, day), "utf8")
    (out / "status.txt").write_text("".join(f"{n} {'answering' if ok else 'NOT ANSWERING'}\n" for n, ok in up.items()))
