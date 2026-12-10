"""Generates the animated SVGs for the kanwjpg profile README.

Everything is drawn here from scratch: no external fonts, no scripts
(GitHub strips them), only CSS keyframes and SMIL, which both run inside <img>.
"""
import math
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "kanwjpg"

# tokens
BG = "#0d1117"
CARD = "#161b22"
LINE = "#30363d"
TEXT = "#f0f6fc"
BODY = "#c9d1d9"
MUTED = "#8b949e"
GREEN = "#2ea043"
GREEN_HI = "#56d364"
PURPLE = "#a371f7"
CYAN = "#39c5cf"
GOLD = "#e3b341"
BRONZE = "#d18a5a"
SANS = '-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, &quot;SF Mono&quot;, Menlo, Consolas, monospace'


def write(name, svg):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(name, len(svg), "bytes")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ellipse_path(cx, cy, rx, ry, rot_deg, start_deg=0, n=96):
    r = math.radians(rot_deg)
    pts = []
    for i in range(n + 1):
        t = math.radians(start_deg + 360 * i / n)
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1200, 420
    roles = ["UI/UX Designer", "Front-end Developer", "IoT &amp; Robotics Tinkerer", "Workshop Teacher"]
    raw = ["UI/UX Designer", "Front-end Developer", "IoT & Robotics Tinkerer", "Workshop Teacher"]
    CH = 17.2          # mono advance at 31px
    X0 = 104           # where the typed text starts
    SLOT = 4.0         # seconds per role
    TOTAL = SLOT * len(roles)

    typing = []
    for i, (role, plain) in enumerate(zip(roles, raw)):
        n = len(plain)
        # timeline inside this role's slot: type (55%), hold, erase fast
        t0 = i * SLOT
        type_end = t0 + min(1.6, 0.075 * n)
        hold_end = t0 + SLOT - 0.6
        erase_end = t0 + SLOT - 0.1
        times, widths = [0.0], [0.0]
        if t0 > 0:
            times.append(t0); widths.append(0)
        for k in range(1, n + 1):
            times.append(t0 + (type_end - t0) * k / n); widths.append(k * CH + 2)
        times.append(hold_end); widths.append(n * CH + 2)
        steps = 6
        for k in range(1, steps + 1):
            times.append(hold_end + (erase_end - hold_end) * k / steps); widths.append((n * CH + 2) * (1 - k / steps))
        times.append(TOTAL); widths.append(0)
        kt = ";".join(f"{t / TOTAL:.4f}" for t in times)
        vals = ";".join(f"{w:.1f}" for w in widths)
        xs = ";".join(f"{X0 + w:.1f}" for w in widths)
        typing.append((role, kt, vals, xs, i))

    clips = "".join(
        f'<clipPath id="r{i}"><rect x="{X0}" y="222" height="46" width="0">'
        f'<animate attributeName="width" dur="{TOTAL}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{vals}"/>'
        f"</rect></clipPath>"
        for role, kt, vals, xs, i in typing
    )
    texts = "".join(
        f'<text x="{X0}" y="257" clip-path="url(#r{i})" font-family="{MONO}" font-size="31" fill="{TEXT}">{role}</text>'
        for role, kt, vals, xs, i in typing
    )
    # cursor follows whichever role is active: one discrete x track per slot
    cur_times, cur_x = [], []
    for role, kt, vals, xs, i in typing:
        ks = [float(k) for k in kt.split(";")]
        xv = xs.split(";")
        lo, hi = i / len(roles), (i + 1) / len(roles)
        for k, x in zip(ks, xv):
            if lo <= k < hi or (k == 1.0 and i == len(roles) - 1):
                cur_times.append(k); cur_x.append(x)
    pairs = sorted(dict(zip(cur_times, cur_x)).items())
    if pairs[0][0] != 0:
        pairs.insert(0, (0.0, str(X0)))
    if pairs[-1][0] != 1:
        pairs.append((1.0, str(X0)))
    cur_kt = ";".join(f"{k:.4f}" for k, _ in pairs)
    cur_vals = ";".join(x for _, x in pairs)

    cx, cy = 935, 205
    orbits = [
        (215, 64, -18, "Design", PURPLE, 14, 0),
        (168, 108, 32, "Code", GREEN_HI, 11, 120),
        (120, 150, -64, "IoT", CYAN, 9, 240),
    ]
    orbit_svg = ""
    for rx, ry, rot, label, col, dur, start in orbits:
        d = ellipse_path(cx, cy, rx, ry, rot, start)
        orbit_svg += f'<path d="{ellipse_path(cx, cy, rx, ry, rot)}" fill="none" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 7"/>'
        lw = len(label) * 9.4 + 26
        orbit_svg += (
            f'<g><animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/>'
            f'<circle r="16" fill="{col}" opacity=".18"><animate attributeName="r" values="12;20;12" dur="2.4s" repeatCount="indefinite"/></circle>'
            f'<circle r="7" fill="{col}"/>'
            f'<rect x="14" y="-30" width="{lw:.0f}" height="26" rx="13" fill="{CARD}" stroke="{col}" stroke-opacity=".6"/>'
            f'<text x="{14 + lw / 2:.0f}" y="-12" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{col}">{label}</text>'
            f"</g>"
        )

    chips = [("13 websites shipped", GREEN_HI, "#132a1a", GREEN), ("2× 1st place", GOLD, "#2b2410", GOLD), ("Bogor, Indonesia", BODY, CARD, LINE)]
    chip_svg, x = "", 72
    for label, fg, bg, stroke in chips:
        w = len(label) * 8.6 + 36
        chip_svg += (
            f'<rect x="{x}" y="304" width="{w:.0f}" height="36" rx="18" fill="{bg}" stroke="{stroke}" stroke-opacity=".55"/>'
            f'<text x="{x + w / 2:.0f}" y="327" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="600" fill="{fg}">{esc(label)}</text>'
        )
        x += w + 12

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Kanawa: UI/UX designer, front-end developer, IoT and robotics tinkerer, workshop teacher">
<defs>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#21262d"/></pattern>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
<linearGradient id="name" x1="0" x2="1" gradientUnits="objectBoundingBox">
<stop offset="0" stop-color="{TEXT}"/><stop offset=".42" stop-color="{TEXT}"/><stop offset=".5" stop-color="{GREEN_HI}"/><stop offset=".58" stop-color="{TEXT}"/><stop offset="1" stop-color="{TEXT}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;1 0" keyTimes="0;.45;1" dur="5s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".5" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>
<radialGradient id="core"><stop offset="0" stop-color="#1f6f3a"/><stop offset="1" stop-color="{BG}"/></radialGradient>
<clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20"/></clipPath>
{clips}
<style>
.caret{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.fade{{animation:rise .9s ease-out both}}
.f2{{animation-delay:.15s}} .f3{{animation-delay:.3s}} .f4{{animation-delay:.45s}}
@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{BG}"/>
<circle cx="980" cy="120" r="190" fill="{GREEN}" opacity=".30" filter="url(#blur)"><animate attributeName="cx" values="980;860;1010;980" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" values="120;230;160;120" dur="14s" repeatCount="indefinite"/></circle>
<circle cx="760" cy="360" r="170" fill="{PURPLE}" opacity=".22" filter="url(#blur)"><animate attributeName="cx" values="760;900;700;760" dur="17s" repeatCount="indefinite"/></circle>
<circle cx="140" cy="40" r="150" fill="{CYAN}" opacity=".10" filter="url(#blur)"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
<rect x="-400" y="0" width="300" height="{H}" fill="url(#sweep)" transform="skewX(-20)"><animate attributeName="x" values="-400;1500;1500" keyTimes="0;.5;1" dur="8s" repeatCount="indefinite"/></rect>
<rect x="0" y="{H - 2}" width="{W}" height="2" fill="url(#edge)"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{LINE}" stroke-width="2"/>

<text class="fade" x="72" y="96" font-family="{MONO}" font-size="20" fill="{GREEN}">~/kanwjpg <tspan fill="{MUTED}">$</tspan> whoami</text>
<text class="fade f2" x="66" y="196" font-family="{SANS}" font-size="104" font-weight="800" letter-spacing="-3" fill="url(#name)">Kanawa</text>
<g class="fade f3">
<text x="72" y="257" font-family="{MONO}" font-size="31" fill="{GREEN}">&gt;</text>
{texts}
<rect class="caret" y="230" width="15" height="34" fill="{GREEN_HI}" x="{X0}"><animate attributeName="x" dur="{TOTAL}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{cur_kt}" values="{cur_vals}"/></rect>
</g>
<g class="fade f4">{chip_svg}</g>

<g>
{orbit_svg}
<circle cx="{cx}" cy="{cy}" r="62" fill="url(#core)" stroke="{GREEN}" stroke-opacity=".5" stroke-width="1.5"/>
<circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="{GREEN_HI}" stroke-width="2" opacity=".6" filter="url(#soft)"><animate attributeName="r" values="58;70;58" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;.1;.7" dur="3s" repeatCount="indefinite"/></circle>
<text x="{cx}" y="{cy + 12}" text-anchor="middle" font-family="{MONO}" font-size="34" font-weight="700" fill="{TEXT}">&lt;/&gt;</text>
</g>
<text x="{W - 40}" y="{H - 30}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{MUTED}">designed, then built <tspan fill="{GREEN}">✓</tspan></text>
</svg>
'''
    write("hero.svg", svg)


# ---------------------------------------------------------------- trophies
TROPHY = '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>'
MEDAL = '<path d="M7.21 15 2.66 7.14a2 2 0 0 1 .13-2.2L4.4 2.8A2 2 0 0 1 6 2h12a2 2 0 0 1 1.6.8l1.6 2.14a2 2 0 0 1 .14 2.2L16.79 15"/><path d="M11 12 5.12 2.2"/><path d="m13 12 5.88-9.8"/><path d="M8 7h8"/><circle cx="12" cy="17" r="5"/><path d="M12 18v-2h-.5"/>'
MAP = '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15"/><path d="M15 6v15"/>'


def trophies():
    W, H = 1200, 270
    cards = [
        ("1ST PLACE", "Python category", "Lomba Merdeka Berkarya", GOLD, "#2b2410", TROPHY),
        ("1ST PLACE", "Website competition", "SPPG Manager", GOLD, "#2b2410", TROPHY),
        ("3RD PLACE", "Creative Robot", "Magnet School", BRONZE, "#2b1c12", MEDAL),
        ("FIELD-TESTED", "GeoMapping", "Bombana, Sulawesi Tenggara", GREEN_HI, "#132a1a", MAP),
    ]
    cw, gap = 276, 18
    x0 = (W - (4 * cw + 3 * gap)) / 2
    body = ""
    for i, (rank, line1, line2, col, tint, icon) in enumerate(cards):
        x = x0 + i * (cw + gap)
        d = i * 0.35
        body += f'''<g transform="translate({x:.0f} 28)">
<animateTransform attributeName="transform" type="translate" additive="replace" values="{x:.0f} 28;{x:.0f} 20;{x:.0f} 28" dur="4s" begin="{d}s" repeatCount="indefinite"/>
<rect width="{cw}" height="214" rx="16" fill="{CARD}" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>
<rect x="1" y="1" width="{cw - 2}" height="92" rx="15" fill="{tint}"/>
<rect x="1" y="80" width="{cw - 2}" height="14" fill="{tint}"/>
<g clip-path="url(#c{i})"><rect x="-120" y="0" width="70" height="214" fill="url(#shine)" transform="skewX(-18)"><animate attributeName="x" values="-120;{cw + 60};{cw + 60}" keyTimes="0;.35;1" dur="5s" begin="{0.6 + d}s" repeatCount="indefinite"/></rect></g>
<circle cx="{cw / 2:.0f}" cy="58" r="34" fill="{BG}" stroke="{col}" stroke-opacity=".7" stroke-width="1.5"/>
<g transform="translate({cw / 2 - 18:.0f} 40) scale(1.5)" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
<text x="{cw / 2:.0f}" y="132" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="800" letter-spacing="1.5" fill="{col}">{rank}</text>
<text x="{cw / 2:.0f}" y="160" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="600" fill="{TEXT}">{esc(line1)}</text>
<text x="{cw / 2:.0f}" y="182" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(line2)}</text>
<text x="{cw / 2:.0f}" y="203" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">2026</text>
</g>
'''
    clips = "".join(f'<clipPath id="c{i}"><rect width="{cw}" height="214" rx="16"/></clipPath>' for i in range(4))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Awards: 1st place Python category, Lomba Merdeka Berkarya 2026; 1st place SPPG website competition 2026; 3rd place Creative Robot, Magnet School 2026; GeoMapping field-tested in Bombana, Sulawesi Tenggara 2026">
<defs>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
{clips}
</defs>
{body}</svg>
'''
    write("trophies.svg", svg)


# ---------------------------------------------------------------- quotes
def quotes():
    W, H = 900, 170
    qs = [
        (["Simplicity is prerequisite for reliability."], "Edsger W. Dijkstra"),
        (["Make it work, make it right, make it fast."], "Kent Beck"),
        (["Design is not just what it looks like and feels like.", "Design is how it works."], "Steve Jobs"),
    ]
    slot, n = 6, len(qs)
    total = slot * n
    body = ""
    for i, (lines, who) in enumerate(qs):
        a, b = i / n, (i + 1) / n
        e = 0.6 / total
        kt = sorted({0, max(0, a), min(1, a + e), max(0, b - e), min(1, b), 1})
        vals = []
        for k in kt:
            vals.append("1" if (a + e <= k <= b - e) else "0")
        if i == 0:
            kt, vals = [0, b - e, b, 1 - e, 1], ["1", "1", "0", "0", "1"]
        y0 = 78 if len(lines) == 1 else 66
        tl = "".join(f'<tspan x="{W / 2}" dy="{0 if j == 0 else 32}">{esc(t)}</tspan>' for j, t in enumerate(lines))
        body += (
            f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(vals)}"/>'
            f'<text x="{W / 2}" y="{y0}" text-anchor="middle" font-family="{SANS}" font-size="23" font-weight="600" fill="{TEXT}">{tl}</text>'
            f'<text x="{W / 2}" y="{y0 + (32 if len(lines) == 1 else 64) + 6}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{GREEN_HI}">— {esc(who)}</text>'
            f"</g>"
        )
    dots = "".join(
        f'<circle cx="{W / 2 - 16 + 16 * i}" cy="{H - 16}" r="3.5" fill="{LINE}"/>' for i in range(n)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Rotating quotes: Simplicity is prerequisite for reliability (Edsger W. Dijkstra). Make it work, make it right, make it fast (Kent Beck). Design is not just what it looks like and feels like; design is how it works (Steve Jobs).">
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
<clipPath id="q"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath><rect x="0" y="0" width="6" height="{H}" fill="{GREEN}" clip-path="url(#q)"/>
<text x="34" y="72" font-family="Georgia, serif" font-size="80" fill="{GREEN}" opacity=".35">“</text>
{body}
{dots}
<circle cy="{H - 16}" r="3.5" fill="{GREEN_HI}" cx="{W / 2 - 16}"><animate attributeName="cx" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{1 / n:.4f};{2 / n:.4f}" values="{W / 2 - 16};{W / 2};{W / 2 + 16}"/></circle>
</svg>
'''
    write("quote.svg", svg)


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 150

    def wave(amp, phase, base, k=2.0):
        pts = []
        for i in range(0, 61):
            x = W * i / 60
            y = base + amp * math.sin(k * math.pi * i / 60 * 2 + phase)
            pts.append(f"{x:.0f} {y:.1f}")
        return f"M0 {H} L" + " L".join(pts) + f" L{W} {H}Z"

    layers = ""
    for amp, base, col, op, dur, k in [(10, 98, PURPLE, .18, 9, 1.5), (12, 108, CYAN, .16, 7, 2.0), (9, 120, GREEN, .55, 6, 2.5)]:
        frames = ";".join(wave(amp, p, base, k) for p in (0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi))
        layers += f'<path fill="{col}" opacity="{op}" d="{wave(amp, 0, base, k)}"><animate attributeName="d" dur="{dur}s" repeatCount="indefinite" values="{frames}"/></path>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Thanks for stopping by. kanawa.id">
<defs><clipPath id="f"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
<g clip-path="url(#f)"><rect width="{W}" height="{H}" fill="{BG}"/>{layers}</g>
<text x="{W / 2}" y="46" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="700" fill="{TEXT}">Thanks for stopping by</text>
<text x="{W / 2}" y="74" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{GREEN_HI}">kanawa.id · open for projects</text>
</svg>
'''
    write("footer.svg", svg)


# hero.svg is generated by hero_v2.py (phosphor-terminal header)
trophies()
quotes()
footer()
