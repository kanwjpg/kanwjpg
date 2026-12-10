"""Header v2 for the kanwjpg profile: phosphor-terminal look.

Giant glowing name with a short glitch, a terminal panel that types real
facts, faint code rain behind, and a contribution strip that lights up in a
wave. No scripts, no external fonts or images: CSS + SMIL only, so it animates
inside GitHub's <img>.
"""
import random
import sys

random.seed(7)
OUT = sys.argv[1] if len(sys.argv) > 1 else "hero.svg"

W, H = 1200, 470
BG = "#050b07"
PANEL = "#08130c"
LINE = "#1d3a26"
PHOS = "#4ef07a"      # phosphor green
PHOS_DIM = "#2ea043"
TEXT = "#e9ffee"
MUTED = "#7d9c86"
PURPLE = "#a371f7"
CYAN = "#39c5cf"
GOLD = "#e3b341"
SANS = 'Inter, -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, &quot;SF Mono&quot;, Menlo, Consolas, monospace'
CH = 9.65  # mono advance at 16px


def f(x):
    return f"{x:.4f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------ code rain
def rain():
    glyphs = list("01{}<>/;=+*#[]()$_&|01010110")
    cols = []
    for i in range(26):
        x = 30 + i * 26 + random.randint(-4, 4)
        n = 20
        chars = [random.choice(glyphs) for _ in range(n)]
        col = chars + chars  # doubled for a seamless loop
        spans = "".join(f'<tspan x="{x}" dy="22">{c.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</tspan>' for c in col)
        dur = random.uniform(9, 18)
        op = random.choice([.10, .14, .18, .24])
        cols.append(
            f'<text y="0" font-family="{MONO}" font-size="15" fill="{PHOS}" opacity="{op}">{spans}'
            f'<animateTransform attributeName="transform" type="translate" from="0 {-n * 22}" to="0 0" dur="{dur:.1f}s" repeatCount="indefinite"/></text>'
        )
    return "".join(cols)


# ------------------------------------------------------------ typed roles
def roles(x0, y):
    roles = ["UI/UX Designer", "Front-end Developer", "IoT & Robotics Tinkerer", "Workshop Teacher"]
    ch = 14.5  # mono advance at 26px
    slot = 3.6
    total = slot * len(roles)
    clips, texts, cur = "", "", []
    for i, r in enumerate(roles):
        n = len(r)
        t0, t_type = i * slot, min(1.4, .07 * n)
        hold = t0 + slot - .5
        times, widths = [0.0], [0.0]
        if t0:
            times.append(t0); widths.append(0)
        for k in range(1, n + 1):
            times.append(t0 + t_type * k / n); widths.append(k * ch + 2)
        times.append(hold); widths.append(n * ch + 2)
        for k in range(1, 6):
            times.append(hold + .4 * k / 5); widths.append((n * ch + 2) * (1 - k / 5))
        times.append(total); widths.append(0)
        kt = ";".join(f(t / total) for t in times)
        clips += (f'<clipPath id="ro{i}"><rect x="{x0}" y="{y - 30}" height="40" width="0">'
                  f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{";".join(f(w) for w in widths)}"/></rect></clipPath>')
        texts += f'<text x="{x0}" y="{y}" clip-path="url(#ro{i})" font-family="{MONO}" font-size="26" fill="{TEXT}">{r.replace("&", "&amp;")}</text>'
        lo, hi = i / len(roles), (i + 1) / len(roles)
        for t, w in zip(times, widths):
            k = t / total
            if lo <= k < hi:
                cur.append((k, x0 + w))
    cur = sorted(dict(cur).items())
    cur.append((1.0, x0))
    caret = (f'<rect y="{y - 23}" width="13" height="28" fill="{PHOS}" class="blink" x="{x0}">'
             f'<animate attributeName="x" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
             f'keyTimes="{";".join(f(k) for k, _ in cur)}" values="{";".join(f(x) for _, x in cur)}"/></rect>')
    return clips, texts + caret


# ------------------------------------------------------------ terminal panel
def terminal(px, py, pw, ph):
    # kinds: cmd (typed), out (appears), bar (progress bar fills)
    lines = [
        ("cmd", "whoami"),
        ("out", "kanawa · ui/ux · front-end · iot"),
        ("cmd", "./build --portfolio"),
        ("out", "design ............... ok"),
        ("out", "code ................. ok"),
        ("out", "hardware ............. ok"),
        ("bar", "15 sites shipped"),
        ("cmd", "cat awards.txt"),
        ("out", "1st python · 1st web · 3rd robot"),
        ("cmd", "ping kanawa.id"),
        ("out", "reply: open for projects"),
    ]
    total = 16.0
    t = 0.6
    clips, body = "", ""
    y = py + 60
    x = px + 22
    for i, (kind, s) in enumerate(lines):
        if kind == "cmd":
            full = "$ " + s
            n = len(full)
            dur = .05 * n
            times = [0, t] + [t + dur * k / n for k in range(1, n + 1)] + [total - .6, total - .59, total]
            widths = [0, 0] + [(k * CH + 3) for k in range(1, n + 1)] + [n * CH + 3, 0, 0]
            body += (f'<text x="{x}" y="{y}" clip-path="url(#tl{i})" font-family="{MONO}" font-size="16" fill="{MUTED}">'
                     f'<tspan fill="{PHOS}">$</tspan> {s}</text>')
            t += dur + .3
        else:
            start = t
            times = [0, start, start + .02, total - .6, total - .59, total]
            widths = [0, 0, pw, pw, 0, 0]
            if kind == "out":
                txt = s.replace(" ok", f' <tspan fill="{TEXT}" font-weight="700">ok</tspan>')
                body += f'<text x="{x + 2 * CH:.1f}" y="{y}" clip-path="url(#tl{i})" font-family="{MONO}" font-size="16" fill="{PHOS}">{txt}</text>'
                t += .28 if "...." in s else .6
            else:
                bx, bw = x + 2 * CH, 170
                body += (f'<g clip-path="url(#tl{i})">'
                         f'<rect x="{bx}" y="{y - 12}" width="{bw}" height="13" rx="2" fill="none" stroke="{PHOS_DIM}" stroke-width="1.2"/>'
                         f'<rect x="{bx + 2}" y="{y - 10}" height="9" rx="1" fill="{PHOS}" width="0">'
                         f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
                         f'keyTimes="0;{f(t / total)};{f((t + 1.1) / total)};{f((total - .6) / total)};{f((total - .59) / total)};1" '
                         f'values="0;0;{bw - 4};{bw - 4};0;0"/></rect>'
                         f'<text x="{bx + bw + 12}" y="{y}" font-family="{MONO}" font-size="16" fill="{TEXT}" font-weight="700">{s}</text></g>')
                t += 1.4
        kt = ";".join(f(tt / total) for tt in times)
        clips += (f'<clipPath id="tl{i}"><rect x="{x - 2}" y="{y - 17}" height="23" width="0">'
                  f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{";".join(f(w) for w in widths)}"/></rect></clipPath>')
        y += 23 if (i + 1 < len(lines) and lines[i + 1][0] != "cmd") else 31
    last_end = t
    y -= 8
    body += (f'<g opacity="0"><animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
             f'keyTimes="0;{f(last_end / total)};{f((total - .6) / total)}" values="0;1;0"/>'
             f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="16" fill="{PHOS}">$</text>'
             f'<rect class="blink" x="{x + 2 * CH}" y="{y - 14}" width="9" height="18" fill="{PHOS}"/></g>')
    panel = (f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{PANEL}" fill-opacity=".88" stroke="{LINE}" stroke-width="1.5"/>'
             f'<path d="M{px} {py + 34}h{pw}" stroke="{LINE}" stroke-width="1.5"/>'
             f'<text x="{px + 22}" y="{py + 22}" font-family="{MONO}" font-size="12.5" letter-spacing="1" fill="{MUTED}">~/kanwjpg</text>'
             f'<text x="{px + pw - 22}" y="{py + 22}" text-anchor="end" font-family="{MONO}" font-size="12.5" letter-spacing="1" fill="{PHOS_DIM}">LIVE<tspan class="blink"> ●</tspan></text>')
    return clips, panel + f'<g filter="url(#softglow)">{body}</g>'


# ------------------------------------------------------------ contribution strip
def strip(y):
    n, size, gap = 62, 13, 4
    x0 = (W - (n * size + (n - 1) * gap)) / 2
    shades = ["#0d1f14", "#0e4429", "#006d32", "#26a641", "#39d353"]
    out = ""
    for i in range(n):
        x = x0 + i * (size + gap)
        base = random.choices(shades, weights=[5, 3, 2, 1, .6])[0]
        out += (f'<rect x="{x:.1f}" y="{y}" width="{size}" height="{size}" rx="3" fill="{base}"/>'
                f'<rect x="{x:.1f}" y="{y}" width="{size}" height="{size}" rx="3" fill="{PHOS}" opacity="0">'
                f'<animate attributeName="opacity" values="0;.95;0;0" keyTimes="0;.06;.2;1" dur="5s" begin="{i * .05:.2f}s" repeatCount="indefinite"/></rect>')
    return out


def build():
    role_clips, role_svg = roles(102, 318)
    term_clips, term_svg = terminal(738, 54, 420, 348)
    name = "Kanawa"
    ny = 262
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Kanawa. UI/UX designer, front-end developer, IoT and robotics tinkerer, workshop teacher. 15 websites shipped; 1st place Python, 1st place web, 3rd place robotics in 2026; open for projects.">
<defs>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity=".38"/></pattern>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<radialGradient id="glowbg" cx=".28" cy=".52" r=".55"><stop offset="0" stop-color="{PHOS_DIM}" stop-opacity=".22"/><stop offset="1" stop-color="{PHOS_DIM}" stop-opacity="0"/></radialGradient>
<linearGradient id="roll" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PHOS}" stop-opacity="0"/><stop offset=".5" stop-color="{PHOS}" stop-opacity=".07"/><stop offset="1" stop-color="{PHOS}" stop-opacity="0"/></linearGradient>
<linearGradient id="rainfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity="1"/><stop offset=".8" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="rainmask"><rect width="{W}" height="{H}" fill="url(#rainfade)"/></mask>
<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="softglow" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22"/></clipPath>
<clipPath id="slice1"><rect x="0" y="{ny - 70}" width="{W}" height="26"/></clipPath>
<clipPath id="slice2"><rect x="0" y="{ny - 30}" width="{W}" height="18"/></clipPath>
{role_clips}{term_clips}
<style>
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.flicker{{animation:flicker 7s infinite}}
@keyframes flicker{{0%,100%{{opacity:1}}41%{{opacity:1}}42%{{opacity:.82}}43%{{opacity:1}}77%{{opacity:1}}78%{{opacity:.9}}79%{{opacity:1}}}}
.in{{animation:in 1s ease-out both}} .d2{{animation-delay:.2s}} .d3{{animation-delay:.4s}} .d4{{animation-delay:.6s}}
@keyframes in{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
</defs>

<g clip-path="url(#frame)" class="flicker">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#glowbg)"/>
<g mask="url(#rainmask)">{rain()}</g>

<!-- top labels -->
<g class="in" font-family="{MONO}" font-size="13" letter-spacing="2">
<circle cx="76" cy="58" r="5" fill="{PHOS}" class="blink"/>
<text x="90" y="63" fill="{PHOS}">ONLINE</text>
<text x="160" y="63" fill="{MUTED}">/ BOGOR, ID / UTC+7</text>
</g>
<text class="in d2" x="70" y="140" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{MUTED}">DESIGNED, <tspan fill="{PHOS}">THEN BUILT.</tspan></text>

<!-- name: glow + glitch -->
<g class="in d2">
<text x="62" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{PHOS}" opacity=".55" filter="url(#glow)">{name}</text>
<g opacity="0"><animate attributeName="opacity" values="0;0;.85;0;.85;0;0" keyTimes="0;.86;.87;.89;.91;.93;1" dur="6s" repeatCount="indefinite"/>
<text x="56" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{PURPLE}">{name}</text>
<text x="69" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{CYAN}">{name}</text>
</g>
<text x="62" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{TEXT}">{name}</text>
<g clip-path="url(#slice1)" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.875;.88;.905;1" dur="6s" repeatCount="indefinite"/>
<rect x="40" y="{ny - 70}" width="640" height="26" fill="{BG}"/>
<text x="80" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{PHOS}">{name}</text></g>
<g clip-path="url(#slice2)" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.9;.905;.925;1" dur="6s" repeatCount="indefinite"/>
<rect x="40" y="{ny - 30}" width="640" height="18" fill="{BG}"/>
<text x="48" y="{ny}" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-5" fill="{TEXT}">{name}</text></g>
</g>

<!-- typed role -->
<g class="in d3" filter="url(#softglow)">
<text x="70" y="318" font-family="{MONO}" font-size="26" fill="{PHOS}">&gt;</text>
{role_svg}
</g>

<!-- facts -->
<g class="in d4" font-family="{MONO}">
<text x="70" y="376" font-size="30" font-weight="700" fill="{TEXT}">15</text>
<text x="70" y="398" font-size="12" letter-spacing="2" fill="{MUTED}">WEBSITES SHIPPED</text>
<path d="M236 352v50" stroke="{LINE}" stroke-width="1.5"/>
<text x="258" y="376" font-size="30" font-weight="700" fill="{GOLD}">2×</text>
<text x="258" y="398" font-size="12" letter-spacing="2" fill="{MUTED}">1ST PLACE · 2026</text>
<path d="M424 352v50" stroke="{LINE}" stroke-width="1.5"/>
<text x="446" y="376" font-size="30" font-weight="700" fill="{CYAN}">IoT</text>
<text x="446" y="398" font-size="12" letter-spacing="2" fill="{MUTED}">WEB · UI/UX · HARDWARE</text>
</g>

<!-- terminal -->
<g class="in d3">{term_svg}</g>

<!-- contribution strip -->
<g class="in d4">{strip(426)}</g>

<!-- CRT layers -->
<rect width="{W}" height="{H}" fill="url(#scan)"/>
<rect x="0" y="-160" width="{W}" height="160" fill="url(#roll)"><animate attributeName="y" values="-160;{H}" dur="6s" repeatCount="indefinite"/></rect>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="none" stroke="{LINE}" stroke-width="2"/>
</svg>
'''
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print(OUT, len(svg), "bytes")


build()
