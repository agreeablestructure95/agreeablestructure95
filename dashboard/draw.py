"""Draws the picture at the top of the profile, after checking that every live demo answers.

    python dashboard/draw.py out        # out/wide-light.svg, wide-dark, tall-light, tall-dark

Lettering is drawn as outlines, because a picture on GitHub can't load a font.
"""
import datetime as dt, html, math, pathlib, sys, time, urllib.request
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

def leaf(x, y, up, c, now=False):
    s = -1 if up else 1; tip = y + s * 30
    return f'<path d="M{x} {y}C{x - 13} {y + s * 8} {x - 12} {y + s * 22} {x} {tip}C{x + 12} {y + s * 22} {x + 13} {y + s * 8} {x} {y}Z" fill="{c["now"] if now else c["leaf"]}"/><path d="M{x} {y}V{tip - s * 8}" stroke="{c["card"]}" stroke-width="1.6" stroke-linecap="round"/>'

LIGHT = dict(ink="#0f3b2c", soft="#446355", card="#eef8f1", leaf="#2f8a61", now="#d11f64", branch="#6b5a45", good="#14704a", bad="#b3261e", wash=["#d3f3e0", "#dfeeff", "#ece4ff", "#ffe4f0", "#fff0da"], edge="#ffffff")
DARK = dict(ink="#06231a", soft="#a9c7b8", card="#0c241c", leaf="#4fc08d", now="#ff6fa5", branch="#a08a6c", good="#6fe0a8", bad="#ff8d7f", wash=["#0f3427", "#12303a", "#221f3f", "#36202f", "#33291a"], edge="#2b5a48", text="#f1fbf5")

def picture(kind, c, up, day):
    wide = kind == "wide"; W, H = (860, 470) if wide else (400, 690); text = c.get("text", c["ink"]); P = 36 if wide else 24; o = []
    good = sum(up.values()); well = good == len(up); say = f"{good} of {len(up)} live demos answering" ; when = f"checked {day.day} {day:%B %Y}"
    stops = "".join(f'<stop offset="{i / 4:.2f}" stop-color="{k}"/>' for i, k in enumerate(c["wash"]))
    foil = ["#7fe3b4", "#7cc4ff", "#b49bff", "#ff9fcb", "#ffc98a", "#d6ec86"] if well else ["#b9bfbb", "#cdd2cf", "#aab1ad", "#c4c9c6", "#b5bbb8", "#cfd4d1"]
    skin = "".join(f'<stop offset="{i / 5:.2f}" stop-color="{k}">' + f'<animate attributeName="stop-color" values="{";".join(foil[i:] + foil[:i] + [k])}" dur="18s" repeatCount="indefinite"/></stop>' for i, k in enumerate(foil))
    o.append(f'<defs><linearGradient id="wash" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient><linearGradient id="skin" gradientUnits="userSpaceOnUse" x1="0" y1="140" x2="250" y2="10">{skin}</linearGradient><clipPath id="card"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="27"/></clipPath></defs>')
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="url(#wash)" stroke="{c["edge"]}" stroke-width="2"/>')
    if wide:
        o.append(NAME.text("Siddharth T. Selvan", P, 78, 47, text)); o.append(BODY.text("I build machine learning and test it on data it has never seen.", P, 114, 22.5, text))
        o.append(LABEL.text(say, W - P, 62, 15, c["good"] if well else c["bad"], "end")); o.append(BODY.text(when, W - P, 81, 14, c["soft"], "end"))
        pts = [(-20, 352), (90, 338), (240, 330), (400, 338), (560, 332), (668, 322)]; spots = [(96, 338), (240, 330), (388, 337.5), (560, 332)]; bud = (786, 268)
    else:
        o.append(NAME.text("Siddharth", P, 66, 43, text)); o.append(NAME.text("T. Selvan", P, 110, 43, text))
        for i, l in enumerate(("I build machine learning and test", "it on data it has never seen.")): o.append(BODY.text(l, P, 146 + 26 * i, 21, text))
        o.append(LABEL.text(say, P, 214, 16, c["good"] if well else c["bad"])); o.append(BODY.text(when, P, 235, 15, c["soft"]))
        pts = [(-20, 410), (60, 398), (170, 392), (270, 392), (330, 384)]; spots = None; bud = (366, 330)
    d = smooth(pts); o.append(f'<g clip-path="url(#card)"><path d="{d}" fill="none" stroke="{c["branch"]}" stroke-width="11" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2.4" transform="translate(0 -2.6)"/></g>')
    twig = f"M{pts[-1][0]} {pts[-1][1]}C{pts[-1][0] + 50} {pts[-1][1] - 6} {bud[0] - 10} {bud[1] + 40} {bud[0]} {bud[1] + 8}" if wide else f"M{pts[-1][0]} {pts[-1][1]}C{pts[-1][0] + 26} {pts[-1][1] - 4} {bud[0]} {bud[1] + 34} {bud[0]} {bud[1] + 8}"
    o.append(f'<path d="{twig}" fill="none" stroke="{c["branch"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 10"/>')
    if wide:
        for i, ((x, y), (a, b, e)) in enumerate(zip(spots, STORY)):
            now = i == 3; o.append(leaf(x, y + 4, False, c, now)); o.append(LABEL.text(a, x, y + 57, 16.5, c["now"] if now else text, "middle")); o.append(BODY.text(b, x, y + 77, 16, text, "middle")); o.append(BODY.text(e, x, y + 96, 16, c["soft"], "middle"))
        cx, cy, k = 396, 158, 1.16; mouth = (cx + 261 * k, cy + 71 * k)
    else:
        for i, (a, b, e) in enumerate(STORY + [NEXT]):
            y = 474 + i * 46; now = i == 3; later = i == 4
            o.append(f'<circle cx="{P + 7}" cy="{y - 5.5}" r="6" fill="{"none" if later else c["now"] if now else c["leaf"]}"' + (f' stroke="{c["now"]}" stroke-width="2.4" stroke-dasharray="3 3"/>' if later else "/>"))
            if i < 4: o.append(f'<path d="M{P + 7} {y + 6}V{y + 29}" stroke="{c["soft"]}" stroke-opacity=".45" stroke-width="2"' + (' stroke-dasharray="1 5" stroke-linecap="round"' if i == 3 else "") + "/>")
            o.append(LABEL.text(a, P + 28, y, 17, c["now"] if now or later else text)); o.append(BODY.text(f"{b} {e}" if i in (3, 4) else f"{b}, {e}", P + 116, y, 18, text))
        cx, cy, k = 38, 240, 1.02; mouth = (cx + 261 * k, cy + 71 * k)
    mx, my = mouth; bx, by = bud
    reach = f"M{mx:.0f} {my:.0f}C{mx + (bx - mx) * .4:.0f} {my + 16:.0f} {mx + (bx - mx) * .7:.0f} {by + 18:.0f} {bx - 9:.0f} {by:.0f}"
    o.append(f'<path d="{reach}" fill="none" stroke="#f0648f" stroke-width="4.4" stroke-linecap="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;100;0;0;100;100" keyTimes="0;.42;.46;.86;.9;1" dur="7s" repeatCount="indefinite" begin="-3.5s"/></path>')
    o.append(f'<circle cx="{bx}" cy="{by}" r="11" fill="{c["now"]}"/><path d="M{bx} {by - 11}C{bx - 2} {by - 20} {bx + 5} {by - 25} {bx + 11} {by - 25}C{bx + 11} {by - 18} {bx + 7} {by - 12} {bx} {by - 11}Z" fill="{c["leaf"]}"/><circle cx="{bx - 4}" cy="{by - 4}" r="2.6" fill="#fff" opacity=".7"/>')
    if wide:
        a, b, e = NEXT; o.append(LABEL.text(a, 762, 389, 16.5, c["now"], "middle")); o.append(BODY.text(b, 762, 409, 16, text, "middle")); o.append(BODY.text(e, 762, 428, 16, text, "middle"))
        o.append(f'<path d="M762 368C764 340 780 318 785 290" fill="none" stroke="{c["now"]}" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>')
    o.append(chameleon(cx, cy, k, c | {"ink": "#0f3b2c"}, well))
    if not well: say += ". Not answering: " + ", ".join(n for n, ok in up.items() if not ok)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{html.escape("Siddharth T. Selvan. " + say + ", " + when)}</title>{"".join(o)}</svg>\n'

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); day = dt.datetime.now(dt.timezone(dt.timedelta(hours=5.5))).date()
    up = {n: answers(u) for n, u in DEMOS.items()}; print(up)
    for kind in ("wide", "tall"):
        for shade, c in (("light", LIGHT), ("dark", DARK)): (out / f"{kind}-{shade}.svg").write_text(picture(kind, c, up, day), "utf8")
    pathlib.Path(out / "status.txt").write_text("".join(f"{n} {'answering' if ok else 'NOT ANSWERING'}\n" for n, ok in up.items()))
