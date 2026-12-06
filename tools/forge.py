#!/usr/bin/env python3
"""forge.py — renders every SVG in ../assets from one palette.

    python3 tools/forge.py

Stdlib only. Edit the copy below, run it, commit the SVGs.
Animations are CSS + SMIL, so they play inside GitHub's <img> sandbox.
"""
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(__file__).resolve().parent.parent / "assets"

MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono','Courier New',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,'Times New Roman',serif"

C = dict(
    ink="#0A0E13", panel="#0E141B", panel2="#141C26", line="#243241",
    paper="#EEF0EA", muted="#A3B0BB", dim="#66778A",
    mint="#97E5C6", ember="#FF7A45", amber="#F5BE85",
    violet="#B9A7FF", sky="#7CC4FF", red="#FF6B6B",
)

BASE_CSS = f"""
.m{{font-family:{MONO}}} .s{{font-family:{SANS}}} .f{{font-family:{SERIF};font-style:italic}}
.blink{{animation:blink 1.1s steps(1) infinite}}
.pulse{{animation:pulse 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes pulse{{0%,100%{{opacity:1;transform:scale(1)}}50%{{opacity:.35;transform:scale(.8)}}}}
@keyframes dash{{to{{stroke-dashoffset:-40}}}}
@keyframes rise{{0%{{transform:translateY(0);opacity:0}}15%{{opacity:1}}100%{{transform:translateY(-90px);opacity:0}}}}
@keyframes twinkle{{0%,100%{{opacity:.15}}50%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def svg(name, w, h, title, desc, body, css="", defs=""):
    doc = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>
<style>{BASE_CSS}{css}</style>
<defs>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#A1B4BB" fill-opacity=".11"/></pattern>
{defs}
</defs>
{body}
</svg>
"""
    (OUT / name).write_text(doc)
    print(f"  {name:24s} {len(doc):>6,d} bytes")


def crop_marks(x0, y0, x1, y1, s=12, color=C["dim"]):
    p = []
    for x, y, dx, dy in ((x0, y0, -1, -1), (x1, y0, 1, -1), (x0, y1, -1, 1), (x1, y1, 1, 1)):
        p.append(f"M{x + dx * 4} {y}h{dx * s}M{x} {y + dy * 4}v{dy * s}")
    return f'<path d="{"".join(p)}" stroke="{color}" stroke-width="1"/>'


def typed(cid, x, y, inner, n, start, dur, total, size=15, cw=None):
    """Typewriter reveal: clip-rect widens one char at a time.
    Base width is full, so renderers without SMIL still show the text."""
    cw = cw or size * 0.62
    vals = [0] + [round(i * cw, 1) for i in range(1, n)] + [900]
    kt = [0] + [round((start + i / n * dur) / total, 4) for i in range(1, n + 1)]
    return (
        f'<clipPath id="{cid}"><rect x="{x - 2}" y="{y - size - 2}" width="900" height="{size + 10}">'
        f'<animate attributeName="width" dur="{total}s" fill="freeze" calcMode="discrete" '
        f'values="{";".join(map(str, vals))}" keyTimes="{";".join(map(str, kt))}"/></rect></clipPath>'
        f'<text x="{x}" y="{y}" class="m" font-size="{size}" clip-path="url(#{cid})">{inner}</text>'
    )


def appear(t, total):
    """Opacity 0 -> 1 at time t (seconds); visible by default without SMIL."""
    return (f'<animate attributeName="opacity" dur="{total}s" fill="freeze" calcMode="discrete" '
            f'values="0;1" keyTimes="0;{round(t / total, 4)}"/>')


# ───────────────────────────────────────────────────────────────── header
def header():
    W, H = 1280, 580
    cx, w, h, t = 940, 260, 130, 10
    layers = [  # bottom -> top
        ("01", "BARE METAL", C["amber"]),
        ("02", "STORAGE", C["mint"]),
        ("03", "DATA", C["sky"]),
        ("04", "APIS", C["violet"]),
        ("05", "PRODUCT", C["paper"]),
        ("06", "AGENTS", C["ember"]),
    ]
    ys = [400 - i * 46 for i in range(6)]

    def plate(i, num, label, col, y):
        top = f"{cx},{y - h / 2} {cx + w / 2},{y} {cx},{y + h / 2} {cx - w / 2},{y}"
        left = f"{cx - w / 2},{y} {cx},{y + h / 2} {cx},{y + h / 2 + t} {cx - w / 2},{y + t}"
        right = f"{cx + w / 2},{y} {cx},{y + h / 2} {cx},{y + h / 2 + t} {cx + w / 2},{y + t}"
        # iso matrix: (u,v) in 0..100 -> top face
        a, b, c_, d = w / 200, h / 200, -w / 200, h / 200
        e, f = cx, y - h / 2
        iso = f'matrix({a} {b} {c_} {d} {e} {f})'
        deco = ""
        ns = 'vector-effect="non-scaling-stroke"'
        if label == "BARE METAL":
            for r in range(4):
                for k in range(4):
                    deco += f'<rect x="{14 + k * 19}" y="{14 + r * 19}" width="14" height="14" stroke="{col}" stroke-opacity=".5" {ns}/>'
                    deco += f'<circle cx="{21 + k * 19}" cy="{21 + r * 19}" r="2.6" fill="{col}" style="animation:twinkle {1.2 + ((r * 4 + k) * 37 % 17) / 10}s {((r * 3 + k) * 13 % 10) / 10}s infinite"/>'
        elif label == "STORAGE":
            for r, ln in enumerate((70, 55, 80, 40, 65)):
                deco += f'<path d="M15 {18 + r * 15}h{ln}" stroke="{col}" stroke-width="2" stroke-opacity=".7" {ns}/>'
        elif label == "DATA":
            for r in range(6):
                for k in range(6):
                    deco += f'<circle cx="{17 + k * 13}" cy="{17 + r * 13}" r="2" fill="{col}" fill-opacity="{.25 + ((r * k) % 4) * .2}"/>'
        elif label == "APIS":
            deco += f'<path d="M20 30h60M20 50h45M20 70h55" stroke="{col}" stroke-width="2" stroke-opacity=".7" stroke-dasharray="6 5" style="animation:dash 2s linear infinite" {ns}/>'
        elif label == "PRODUCT":
            deco += f'<rect x="18" y="18" width="64" height="64" rx="4" stroke="{col}" stroke-opacity=".6" {ns}/><path d="M18 30h64M28 44h30M28 56h40M28 68h22" stroke="{col}" stroke-opacity=".5" {ns}/>'
        elif label == "AGENTS":
            deco += (f'<circle cx="50" cy="50" r="30" stroke="{col}" stroke-opacity=".5" stroke-dasharray="4 4" {ns}/>'
                     f'<circle cx="50" cy="50" r="14" stroke="{col}" stroke-opacity=".8" {ns}/>'
                     f'<circle cx="50" cy="50" r="4" fill="{col}"/>')
        amp = 2 + i * 1.6
        return f"""<g style="animation:float{i} 6s {-i * .35}s ease-in-out infinite">
<polygon points="{left}" fill="{C['panel2']}" stroke="{col}" stroke-opacity=".35"/>
<polygon points="{right}" fill="#0C1219" stroke="{col}" stroke-opacity=".35"/>
<polygon points="{top}" fill="{col}" fill-opacity=".07" stroke="{col}" stroke-opacity=".85"/>
<g transform="{iso}">{deco}</g>
<path d="M{cx + w / 2 + 6} {y}H1112" stroke="{col}" stroke-opacity=".45" stroke-dasharray="2 4"/>
<circle cx="{cx + w / 2}" cy="{y}" r="3" fill="{col}"/>
<text x="1120" y="{y + 5}" class="m" font-size="13" letter-spacing="1.5"><tspan fill="{C['dim']}">{num}</tspan><tspan fill="{col}" dx="8">{label}</tspan></text>
</g>""", amp

    plates, float_css = [], ""
    for i, ((num, label, col), y) in enumerate(zip(layers, ys)):
        p, amp = plate(i, num, label, col, y)
        plates.append(p)
        float_css += f"@keyframes float{i}{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-{amp:.1f}px)}}}}\n"

    embers = ""
    for k in range(12):
        ex = cx - 60 + (k * 47) % 120
        ey = ys[-1] - 20 + (k * 13) % 25
        col = (C["ember"], C["amber"], C["red"])[k % 3]
        embers += f'<circle cx="{ex}" cy="{ey}" r="{1.4 + (k % 3) * .7}" fill="{col}" style="animation:rise {3 + (k * 7) % 5 * .5}s {-(k * .53):.2f}s ease-out infinite"/>'

    ticker_txt = ("LSM TREES ◆ WRITE-AHEAD LOGS ◆ BLOOM FILTERS ◆ SSTABLES ◆ COMPACTION ◆ CONTROL PLANES ◆ "
                  "BARE METAL ◆ S3 ◆ POSTGRES ◆ PARQUET ◆ TERRAFORM ◆ TOOL-CALLING AGENTS ◆ MCP ◆ ")
    TL = 1960

    def tick(x):
        parts = ticker_txt.split("◆")
        inner = f'<tspan fill="{C["ember"]}">◆</tspan>'.join(esc(p) for p in parts)
        return f'<text x="{x}" y="537" class="m" font-size="13" letter-spacing="2.5" fill="{C["muted"]}" textLength="{TL}" lengthAdjust="spacing">{inner}</text>'

    term_total = 6.2
    term = f"""
<rect x="64" y="326" width="600" height="146" rx="10" fill="{C['panel']}" stroke="{C['line']}"/>
<path d="M64 352H664" stroke="{C['line']}"/>
<circle cx="84" cy="339" r="5" fill="{C['red']}" fill-opacity=".8"/><circle cx="102" cy="339" r="5" fill="{C['amber']}" fill-opacity=".8"/><circle cx="120" cy="339" r="5" fill="{C['mint']}" fill-opacity=".8"/>
<text x="364" y="344" class="m" font-size="12" fill="{C['dim']}" text-anchor="middle">~/agnibha — zsh — 80×4</text>
<g fill="{C['paper']}">
{typed('l1', 86, 382, f'<tspan fill="{C["ember"]}">$</tspan> whoami --verbose', 18, .3, .8, term_total)}
{typed('l2', 86, 408, f'<tspan fill="{C["mint"]}">→</tspan> data engineer · financial data products', 41, 1.4, 1.3, term_total)}
{typed('l3', 86, 432, f'<tspan fill="{C["mint"]}">→</tspan> after hours: a database, a cloud, agents', 41, 2.9, 1.3, term_total)}
{typed('l4', 86, 456, f'<tspan fill="{C["mint"]}">→</tspan> go · python · typescript · sql', 31, 4.4, 1.0, term_total)}
</g>
<rect x="388" y="444" width="9" height="16" fill="{C['mint']}" class="blink" opacity="1">{appear(5.5, term_total)}</rect>"""

    body = f"""
<rect width="{W}" height="{H}" rx="20" fill="{C['ink']}"/>
<radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(960 160) scale(420 340)"><stop stop-color="{C['ember']}" stop-opacity=".16"/><stop offset="1" stop-color="{C['ember']}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(120 520) scale(520 300)"><stop stop-color="{C['mint']}" stop-opacity=".09"/><stop offset="1" stop-color="{C['mint']}" stop-opacity="0"/></radialGradient>
<rect width="{W}" height="{H}" rx="20" fill="url(#g1)"/><rect width="{W}" height="{H}" rx="20" fill="url(#g2)"/>
<rect x="700" y="96" width="548" height="404" fill="url(#dots)"/>
<rect x="32.5" y="32.5" width="1215" height="467" rx="6" stroke="{C['line']}"/>
{crop_marks(32, 32, 1248, 500)}
<circle cx="70" cy="60" r="4" fill="{C['mint']}" class="pulse"/>
<text x="84" y="65" class="m" font-size="13" letter-spacing="2" fill="{C['muted']}"><tspan fill="{C['ember']}" font-weight="700">AGNI-26</tspan>  ▸  DATASHEET  ▸  REV 2026.12</text>
<text x="1216" y="65" class="m" font-size="13" letter-spacing="2" fill="{C['dim']}" text-anchor="end">22.99°N 88.40°E · TRIBENI, IN · UTC+05:30</text>
<path d="M64 84H1216" stroke="{C['line']}" stroke-dasharray="3 5"/>

<text x="66" y="146" class="m" font-size="14" letter-spacing="3.5" fill="{C['muted']}">GENERAL-PURPOSE SYSTEMS ENGINEER</text>
<text x="60" y="242" class="s" font-size="100" font-weight="800" letter-spacing="-4" fill="{C['paper']}">Agnibha Ray<tspan fill="{C['ember']}">.</tspan></text>
<text x="66" y="294" class="f" font-size="36" fill="{C['mint']}">systems, from the inside out.</text>
{term}

<path d="M{cx} {ys[0] + h / 2}V{ys[-1] - 30}" stroke="{C['paper']}" stroke-opacity=".18" stroke-dasharray="2 5"/>
{''.join(plates)}
<circle r="3.5" fill="{C['paper']}"><animateMotion dur="3.2s" repeatCount="indefinite" path="M{cx} {ys[0] + 40}V{ys[-1] - 26}"/><animate attributeName="opacity" values="0;1;1;0" dur="3.2s" repeatCount="indefinite"/></circle>
{embers}
<text x="1216" y="486" class="f" font-size="15" fill="{C['dim']}" text-anchor="end">fig. 1 — the whole path, exploded.</text>

<rect x="32" y="512" width="1216" height="38" rx="6" fill="{C['panel']}" stroke="{C['line']}"/>
<clipPath id="tk"><rect x="33" y="512" width="1214" height="38"/></clipPath>
<g clip-path="url(#tk)"><g style="animation:ticker 48s linear infinite">{tick(48)}{tick(48 + TL)}</g></g>
"""
    css = float_css + f"@keyframes ticker{{to{{transform:translateX(-{TL}px)}}}}"
    svg("hero.svg", W, H, "Agnibha Ray — systems, from the inside out",
        "Datasheet-style banner. Agnibha Ray, general-purpose systems engineer based in Tribeni, India. "
        "Data engineer on financial data products; after hours building a database, a bare-metal cloud and AI agents. "
        "Works in Go, Python, TypeScript and SQL. An exploded diagram stacks bare metal, storage, data, APIs, product and agents.",
        body, css)


# ──────────────────────────────────────────────────────────────── dividers
DIVIDERS = [
    ("00", "Spec sheet", "the human, in tabular form"),
    ("01", "Modules", "things I'm building and running"),
    ("02", "Side quests", "products, prototypes, weekends"),
    ("03", "Field notes", "the day job, in one diagram"),
    ("04", "Pinout", "tools of the trade"),
    ("05", "Changelog", "git log --reverse, roughly"),
    ("06", "Handshake", "say hello"),
]


def dividers():
    for n, title, sub in DIVIDERS:
        accent = (C["mint"], C["ember"], C["amber"], C["sky"], C["violet"], C["mint"], C["ember"])[int(n)]
        body = f"""
<rect width="1280" height="84" rx="14" fill="{C['ink']}"/>
<rect x="14" y="24" width="4" height="36" rx="2" fill="{accent}"/>
<text x="32" y="45" class="m" font-size="17" font-weight="700" fill="{accent}">§{n}</text>
<text x="84" y="46" class="s" font-size="28" font-weight="800" letter-spacing="-.6" fill="{C['paper']}">{esc(title)}</text>
<text x="1240" y="45" class="f" font-size="20" fill="{C['muted']}" text-anchor="end">{esc(sub)}</text>
<path d="M32 66H1236" stroke="{C['dim']}" stroke-opacity=".5" stroke-dasharray="2 6"/>
<rect x="32" y="64" width="90" height="4" fill="{accent}" style="animation:scan 7s {int(n) * -0.9}s ease-in-out infinite"/>
<rect x="1240" y="62" width="8" height="8" fill="{accent}" class="blink"/>"""
        css = "@keyframes scan{0%,100%{transform:translateX(0)}50%{transform:translateX(1110px)}}"
        svg(f"divider-{n}.svg", 1280, 84, f"§{n} {title}", sub, body, css)


# ────────────────────────────────────────────────────────────────── modules
def module_card(name, idx, kind, title, tagline, status, accent, specs, tags, art, css="", defs=""):
    W, H = 600, 340
    pill_w = len(status) * 9.4 + 26
    spec_txt = "".join(
        f'<text x="32" y="{226 + i * 24}" class="m" font-size="15"><tspan fill="{C["dim"]}">{esc(k):<6s}</tspan>'
        f'<tspan fill="{C["muted"]}" x="96">{esc(v)}</tspan></text>' for i, (k, v) in enumerate(specs))
    body = f"""
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{C['panel']}" stroke="{accent}" stroke-opacity=".28"/>
<rect x="300" y="64" width="284" height="262" rx="10" fill="url(#dots)"/>
<text x="32" y="44" class="m" font-size="14" letter-spacing="2" fill="{accent}">MODULE {idx} <tspan fill="{C['dim']}">/ {esc(kind)}</tspan></text>
<rect x="{W - 24 - pill_w}" y="25" width="{pill_w}" height="26" rx="13" fill="{accent}" fill-opacity=".1" stroke="{accent}" stroke-opacity=".45"/>
<text x="{W - 24 - pill_w / 2}" y="43" class="m" font-size="13" letter-spacing="1" fill="{accent}" text-anchor="middle">{esc(status)}</text>
<text x="29" y="128" class="s" font-size="58" font-weight="800" letter-spacing="-2.5" fill="{C['paper']}">{esc(title)}</text>
<text x="32" y="166" class="f" font-size="21" fill="{C['muted']}">{esc(tagline)}</text>
<path d="M32 194H276" stroke="{C['line']}" stroke-dasharray="3 4"/>
{spec_txt}
<text x="32" y="{H - 22}" class="m" font-size="13" letter-spacing="1.5" fill="{accent}">{esc(tags)}</text>
{art}"""
    svg(f"module-{name}.svg", W, H, f"{title} — {kind.lower()}", f"{tagline} {status}. " + "; ".join(f"{k}: {v}" for k, v in specs), body, css, defs)


def modules():
    m, e, a, v, s = C["mint"], C["ember"], C["amber"], C["violet"], C["sky"]

    # SIDER — an LSM tree that actually flushes
    lv = ""
    for row, (y, n, wd) in enumerate(((168, 2, 70), (208, 4, 50), (248, 7, 28))):
        lv += f'<text x="318" y="{y + 13}" class="m" font-size="12" fill="{C["dim"]}">L{row}</text>'
        for k in range(n):
            lv += f'<rect x="{352 + k * (wd + 4)}" y="{y}" width="{wd}" height="18" rx="2" fill="{m}" fill-opacity="{.10 + .05 * row}" stroke="{m}" stroke-opacity=".55"/>'
    bloom = "".join(
        f'<rect x="{352 + k * 13}" y="292" width="9" height="9" fill="{m}" style="animation:twinkle {1 + (k * 7 % 5) * .35}s {-(k * .31):.2f}s infinite"/>'
        for k in range(16))
    writes = "".join(
        f'<circle cx="0" cy="0" r="3.5" fill="{e}" style="animation:write 1.6s {-k * .53:.2f}s linear infinite"/>'
        for k in range(3))
    art = f"""
<text x="318" y="86" class="m" font-size="12" fill="{C['dim']}">PUT</text>
<g transform="translate(318 110)">{writes}</g>
<rect x="390" y="90" width="186" height="40" rx="5" stroke="{m}" stroke-opacity=".8"/>
<rect x="394" y="94" width="178" height="32" rx="3" fill="{m}" fill-opacity=".22" style="animation:fill 4s linear infinite;transform-box:fill-box;transform-origin:left"/>
<text x="483" y="115" class="m" font-size="12" letter-spacing="2" fill="{C['paper']}" text-anchor="middle">MEMTABLE</text>
<rect x="390" y="130" width="70" height="18" rx="2" fill="{m}" fill-opacity=".5" style="animation:flush 4s linear infinite"/>
<path d="M386 186V200M450 186V200" stroke="{m}" stroke-opacity=".5" stroke-dasharray="3 3" style="animation:dash 1.4s linear infinite"/>
{lv}
<text x="318" y="301" class="m" font-size="12" fill="{C['dim']}">BF</text>{bloom}
"""
    css = ("@keyframes write{0%{transform:translateX(0);opacity:0}20%{opacity:1}100%{transform:translateX(70px);opacity:0}}"
           "@keyframes fill{0%{transform:scaleX(0)}85%{transform:scaleX(1)}100%{transform:scaleX(1);opacity:0}}"
           "@keyframes flush{0%,84%{transform:translate(0,-40px);opacity:0}86%{opacity:1}100%{transform:translate(-38px,38px);opacity:0}}")
    module_card("sider", "01", "STORAGE ENGINE", "Sider", "understand the machinery.", "● OPEN SOURCE", m,
                [("kind", "persistent kv store"), ("core", "lsm · wal · bloom"), ("sdk", "python · java")],
                "GO · TCP · STORAGE INTERNALS", art, css)

    # SKIFF — a boat carrying containers, floating on my own metal
    leds = ""
    for r in range(4):
        y = 232 + r * 19
        leds += f'<rect x="392" y="{y}" width="160" height="15" rx="2" fill="{C["panel2"]}" stroke="{a}" stroke-opacity=".4"/>'
        leds += f'<path d="M400 {y + 7.5}h60" stroke="{a}" stroke-opacity=".25" stroke-dasharray="2 2"/>'
        for k in range(3):
            col = (m, a, e)[(r + k) % 3]
            leds += f'<circle cx="{514 + k * 11}" cy="{y + 7.5}" r="2.6" fill="{col}" style="animation:twinkle {.8 + ((r + k * 3) % 5) * .3:.1f}s {-(r * .4 + k * .2):.1f}s infinite"/>'
    wave = "M240 196" + "".join("q15 -8 30 0t30 0" for _ in range(9))
    art = f"""
<clipPath id="sea"><rect x="301" y="65" width="282" height="260" rx="10"/></clipPath>
<g clip-path="url(#sea)">
<g style="animation:drift 14s linear infinite"><path d="M330 104a12 12 0 0 1 22-7a14 14 0 0 1 26 4a10 10 0 0 1-2 20h-42a9 9 0 0 1-4-17z" stroke="{C['muted']}" stroke-opacity=".5"/><text x="358" y="140" class="m" font-size="10" fill="{C['dim']}" text-anchor="middle">"the cloud"</text></g>
<rect x="301" y="200" width="282" height="125" fill="{a}" fill-opacity=".04"/>
<g style="animation:sway 4s linear infinite"><path d="{wave}" stroke="{a}" stroke-opacity=".7" stroke-width="1.6"/><path d="{wave.replace('M240 196', 'M225 208')}" stroke="{a}" stroke-opacity=".25"/></g>
{leds}
<text x="472" y="322" class="m" font-size="11" letter-spacing="2" fill="{C['dim']}" text-anchor="middle">MY OWN METAL</text>
<g style="animation:bob 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 80%">
<path d="M420 128V170" stroke="{C['paper']}" stroke-opacity=".7"/><path d="M420 130l20 7l-20 7z" fill="{e}"/>
<rect x="400" y="160" width="26" height="18" fill="{a}" fill-opacity=".25" stroke="{a}"/><rect x="428" y="160" width="26" height="18" fill="{m}" fill-opacity=".2" stroke="{m}"/><rect x="456" y="160" width="26" height="18" fill="{v}" fill-opacity=".2" stroke="{v}"/>
<rect x="414" y="142" width="26" height="18" fill="{s}" fill-opacity=".2" stroke="{s}"/>
<path d="M382 178H512L496 198H396Z" fill="{C['panel2']}" stroke="{a}"/>
</g></g>"""
    css = ("@keyframes sway{to{transform:translateX(60px)}}"
           "@keyframes bob{0%,100%{transform:translateY(0) rotate(-2.5deg)}50%{transform:translateY(4px) rotate(2.5deg)}}"
           "@keyframes drift{0%{transform:translateX(-60px)}100%{transform:translateX(260px)}}")
    module_card("skiff", "02", "CLOUD PLATFORM", "Skiff", "a cloud on my own metal.", "◐ DEV PREVIEW", a,
                [("plane", "go control plane"), ("runs", "containers · pg · s3"), ("sdk", "cli · mcp · console")],
                "GO · LINUX · S3 · MCP", art, css)

    # LITE-CLAW — chat → gateway → model, with a tool loop
    loop = "M470 176C470 228 346 226 350 262C354 292 560 292 558 262C556 228 470 228 470 176"
    art = f"""
<path d="M372 118H430M510 118H520" stroke="{v}" stroke-opacity=".45" stroke-dasharray="4 4" style="animation:dash 1.2s linear infinite"/>
<path d="{loop}" stroke="{v}" stroke-opacity=".35" stroke-dasharray="3 5"/>
<rect x="312" y="96" width="62" height="40" rx="12" fill="{C['panel2']}" stroke="{m}" stroke-opacity=".8"/><path d="M322 136l-6 10l16-10" fill="{C['panel2']}" stroke="{m}" stroke-opacity=".8" stroke-linejoin="round"/>
{''.join(f'<circle cx="{331 + k * 12}" cy="116" r="3" fill="{m}" style="animation:twinkle 1.2s {k * .2}s infinite"/>' for k in range(3))}
<text x="343" y="166" class="m" font-size="11" fill="{C['dim']}" text-anchor="middle">CHAT</text>
<circle cx="470" cy="128" r="40" fill="{v}" fill-opacity=".08" stroke="{v}" stroke-opacity=".8"/>
<circle cx="470" cy="128" r="48" stroke="{v}" stroke-opacity=".25" stroke-dasharray="2 6" style="animation:spin 18s linear infinite;transform-box:fill-box;transform-origin:center"/>
<path d="M452 112c10 4 14 14 12 26M466 106c8 8 9 20 4 30M482 110c5 9 2 20-6 28" stroke="{v}" stroke-width="3.5" stroke-linecap="round"/>
<text x="470" y="194" class="m" font-size="11" fill="{C['dim']}" text-anchor="middle">GATEWAY</text>
<rect x="522" y="98" width="58" height="40" rx="7" fill="{C['panel2']}" stroke="{e}" stroke-opacity=".8"/>
<text x="551" y="123" class="m" font-size="13" font-weight="700" fill="{e}" text-anchor="middle">LLM</text>
<text x="551" y="160" class="m" font-size="11" fill="{C['dim']}" text-anchor="middle">MODEL</text>
{''.join(f'<rect x="{x - 26}" y="250" width="52" height="26" rx="5" fill="{C["ink"]}" stroke="{v}" stroke-opacity=".6"/><text x="{x}" y="268" class="m" font-size="12" fill="{C["muted"]}" text-anchor="middle">{t}</text>' for x, t in ((350, "fs"), (454, "shell"), (556, "mem")))}
<text x="454" y="312" class="f" font-size="14" fill="{C['dim']}" text-anchor="middle">the tool-calling loop</text>
<circle r="4" fill="{m}"><animateMotion dur="2.4s" repeatCount="indefinite" path="M374 118H430"/></circle>
<circle r="4" fill="{e}"><animateMotion dur="2.4s" begin="1.2s" repeatCount="indefinite" path="M520 118H510"/></circle>
<circle r="4.5" fill="{v}"><animateMotion dur="5s" repeatCount="indefinite" path="{loop}"/></circle>"""
    css = "@keyframes spin{to{transform:rotate(360deg)}}"
    module_card("lite-claw", "03", "AGENT GATEWAY", "lite-claw", "a useful agent, small runtime.", "◌ MVP", v,
                [("link", "whatsapp ↔ models"), ("llm", "ollama · openai-compat"), ("tools", "fs · shell · memory")],
                "GO · LLM TOOL USE · MESSAGING", art, css)

    # IAPI — an index line that draws itself, with a plane riding it
    pts = [(318, 236), (348, 222), (378, 228), (408, 196), (438, 206), (468, 168), (498, 182), (528, 140), (558, 152), (578, 120)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    grid = "".join(f'<path d="M318 {y}H580" stroke="{C["line"]}" stroke-dasharray="2 4"/>' for y in (110, 150, 190, 230, 270))
    art = f"""
{grid}
<path d="M318 210H580" stroke="{s}" stroke-opacity=".45" stroke-dasharray="6 4"/>
<text x="578" y="204" class="m" font-size="11" fill="{s}" fill-opacity=".8" text-anchor="end">BASE = 100</text>
<path d="{d} L578 270 L318 270Z" fill="{s}" fill-opacity=".06"/>
<path d="{d}" stroke="{s}" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="420" style="animation:draw 6s ease-in-out infinite"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{C["ink"]}" stroke="{s}"/>' for x, y in pts[1:-1:2])}
<g><path d="M-9 0L7 0M-2-7L3 0L-2 7M-8-3L-6 0L-8 3" stroke="{C['paper']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<animateMotion dur="6s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;.75;1" calcMode="linear" path="{d}"/></g>
<rect x="330" y="78" width="78" height="22" rx="4" fill="{C['panel2']}" stroke="{s}" stroke-opacity=".5"/><text x="369" y="94" class="m" font-size="11" fill="{C['muted']}" text-anchor="middle">CCU → DEL</text>
<rect x="416" y="78" width="78" height="22" rx="4" fill="{C['panel2']}" stroke="{s}" stroke-opacity=".5"/><text x="455" y="94" class="m" font-size="11" fill="{C['muted']}" text-anchor="middle">BOM → BLR</text>
<text x="318" y="296" class="m" font-size="11" fill="{C['dim']}">route: jevons</text>
<text x="580" y="296" class="m" font-size="11" fill="{C['dim']}" text-anchor="end">all-india: laspeyres</text>
<text x="449" y="318" class="f" font-size="12" fill="{C['dim']}" text-anchor="middle">illustrative curve</text>"""
    css = "@keyframes draw{0%{stroke-dashoffset:420}75%,100%{stroke-dashoffset:0}}"
    module_card("iapi", "04", "PRICE INDEX", "IAPI", "what flying costs, as an index.", "◆ SIH PROTOTYPE", s,
                [("math", "jevons · laspeyres"), ("eng", "go api + py adapters"), ("ui", "next.js audit desk")],
                "GO · PYTHON · POSTGRES · NEXT.JS", art, css)


# ─────────────────────────────────────────────────────────────── side quests
def side_quests():
    items = [
        ("hand2mart", "01", "Hand2Mart", "a marketplace with an agent inside.", "GO AGENTS · NEXT.JS", C["ember"]),
        ("connecto", "02", "Connecto", "feeds, stories, real-time chat.", "NEXT.JS · TS · FIREBASE", C["violet"]),
        ("nutriscan", "03", "NutriScan", "point a phone at food, get macros.", "SWIFTUI · GEMINI", C["mint"]),
        ("nsec", "04", "NSEC Election", "an EVM-inspired ballot, for real.", "NEXT.JS · SUPABASE", C["amber"]),
    ]
    for name, n, title, line, tags, col in items:
        if name == "hand2mart":
            icon = f"""<g style="animation:roll 1.6s ease-in-out infinite">
<path d="M48 96h8l10-16h34l14 16h12v14H48z" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>
<path d="M70 82v14M84 82v14" stroke="{col}" stroke-opacity=".6"/>
<circle cx="66" cy="112" r="7" fill="{C['ink']}" stroke="{col}" stroke-width="2"/><circle cx="112" cy="112" r="7" fill="{C['ink']}" stroke="{col}" stroke-width="2"/></g>
<path d="M26 92h14M20 102h18M28 112h10" stroke="{col}" stroke-opacity=".5" stroke-linecap="round" style="animation:twinkle .9s infinite"/>"""
            css = "@keyframes roll{0%,100%{transform:translateX(0)}50%{transform:translateX(5px)}}"
        elif name == "connecto":
            nodes = [(60, 64), (118, 74), (88, 118), (44, 120), (128, 124)]
            edges = [(0, 1), (0, 2), (1, 2), (2, 3), (2, 4), (1, 4)]
            icon = "".join(f'<path d="M{nodes[a_][0]} {nodes[a_][1]}L{nodes[b][0]} {nodes[b][1]}" stroke="{col}" stroke-opacity=".5" stroke-dasharray="3 3" style="animation:dash {1 + k * .2:.1f}s linear infinite"/>' for k, (a_, b) in enumerate(edges))
            icon += "".join(f'<circle cx="{x}" cy="{y}" r="{9 if k == 2 else 6}" fill="{C["ink"]}" stroke="{col}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="2.5" fill="{col}" class="pulse" style="animation-delay:{-k * .4}s"/>' for k, (x, y) in enumerate(nodes))
            css = ""
        elif name == "nutriscan":
            icon = f"""<path d="M42 58h-12v12M130 58h12v12M42 142h-12v-12M130 142h12v-12" stroke="{col}" stroke-width="2.5" stroke-linecap="round"/>
<path d="M86 82c-6-10-26-8-26 14c0 22 16 34 26 30c10 4 26-8 26-30c0-22-20-24-26-14z" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="2"/>
<path d="M86 82c0-8 4-14 10-16" stroke="{col}" stroke-width="2" stroke-linecap="round"/>
<rect x="34" y="64" width="104" height="2.5" fill="{col}" style="animation:scanline 2.2s ease-in-out infinite"/>"""
            css = "@keyframes scanline{0%,100%{transform:translateY(0);opacity:.2}50%{transform:translateY(72px);opacity:1}}"
        else:
            icon = f"""<rect x="36" y="56" width="100" height="88" rx="8" fill="{C['panel2']}" stroke="{col}" stroke-width="2"/>
{''.join(f'<rect x="48" y="{68 + k * 24}" width="50" height="14" rx="3" stroke="{col}" stroke-opacity=".5"/><circle cx="114" cy="{75 + k * 24}" r="7" fill="{C["ink"]}" stroke="{col}" stroke-width="1.5"/>' for k in range(3))}
<circle cx="114" cy="99" r="4" fill="{C['red']}" style="animation:twinkle 1.4s infinite"/>"""
            css = ""
        body = f"""
<rect x=".5" y=".5" width="599" height="199" rx="14" fill="{C['panel']}" stroke="{col}" stroke-opacity=".25"/>
<rect x="16" y="16" width="156" height="168" rx="10" fill="url(#dots)" stroke="{C['line']}"/>
<g transform="translate(8 0)">{icon}</g>
<text x="576" y="40" class="m" font-size="12" letter-spacing="2" fill="{C['dim']}" text-anchor="end">QUEST {n}</text>
<text x="196" y="88" class="s" font-size="38" font-weight="800" letter-spacing="-1.4" fill="{C['paper']}">{esc(title)}</text>
<text x="198" y="124" class="f" font-size="20" fill="{C['muted']}">{esc(line)}</text>
<text x="198" y="164" class="m" font-size="13" letter-spacing="1.5" fill="{col}">{esc(tags)}</text>"""
        svg(f"quest-{name}.svg", 600, 200, title, f"{line} Built with {tags.lower()}.", body, css)


# ────────────────────────────────────────────────────────────── field notes
def field_notes():
    W, H = 1280, 444
    stages = [("SOURCES", "filings · feeds · web", C["muted"]), ("INGEST", "adapters · schedules", C["sky"]),
              ("MATCH", "entity resolution", C["violet"]), ("VALIDATE", "rules · provenance", C["amber"]),
              ("EXPORT", "csv · parquet · api", C["mint"])]
    boxes = ""
    for i, (t, sub, col) in enumerate(stages):
        x = 64 + i * 238
        boxes += f"""<rect x="{x}" y="116" width="200" height="78" rx="10" fill="{C['panel']}" stroke="{col}" stroke-opacity=".6"/>
<text x="{x + 18}" y="148" class="m" font-size="15" font-weight="700" letter-spacing="2" fill="{col}">{t}</text>
<text x="{x + 18}" y="174" class="m" font-size="13" fill="{C['dim']}">{esc(sub)}</text>
<text x="{x + 186}" y="140" class="m" font-size="11" fill="{C['dim']}" text-anchor="end">0{i + 1}</text>"""
    packets = "".join(
        f'<rect x="56" y="151" width="10" height="10" rx="2" fill="{(C["sky"], C["mint"], C["amber"], C["violet"])[k % 4]}" style="animation:flow 9s {-k * 1.5}s linear infinite"/>'
        for k in range(6))
    panels = ""
    for i, (t, val) in enumerate((("API RESPONSE", "GET /entities/:id"), ("STORED ROW", "SELECT … AS OF t"), ("DEPLOYED SERVICE", "ecs · /healthz 200"))):
        x = 64 + i * 340
        panels += f"""<rect x="{x}" y="262" width="300" height="96" rx="10" fill="{C['panel']}" stroke="{C['line']}"/>
<text x="{x + 18}" y="290" class="m" font-size="12" letter-spacing="2" fill="{C['dim']}">{t}</text>
<text x="{x + 18}" y="316" class="m" font-size="14" fill="{C['muted']}">{esc(val)}</text>
<text x="{x + 18}" y="340" class="m" font-size="14" fill="{C['paper']}">checksum <tspan fill="{C['mint']}">7f3a·9c1e</tspan></text>
<circle cx="{x + 274}" cy="288" r="5" fill="{C['mint']}" class="pulse" style="animation-delay:{-i * .3}s"/>"""
        if i < 2:
            panels += f'<text x="{x + 320}" y="322" class="f" font-size="30" fill="{C["dim"]}" text-anchor="middle">=</text>'
    body = f"""
<rect width="{W}" height="{H}" rx="20" fill="{C['ink']}"/>
<rect x="32" y="96" width="1216" height="122" fill="url(#dots)"/>
<rect x="32.5" y="32.5" width="1215" height="365" rx="6" stroke="{C['line']}"/>
{crop_marks(32, 32, 1248, 398)}
<text x="64" y="68" class="m" font-size="13" letter-spacing="2" fill="{C['muted']}">FIG. 2 <tspan fill="{C['dim']}">— FINANCIAL DATA PRODUCTS, END TO END</tspan></text>
<text x="1216" y="70" class="f" font-size="24" fill="{C['mint']}" text-anchor="end">make the layers agree.</text>
<path d="M64 155H1216" stroke="{C['line']}" stroke-width="2"/>
<path d="M64 155H1216" stroke="{C['mint']}" stroke-opacity=".35" stroke-dasharray="4 8" style="animation:dash 1.5s linear infinite"/>
{packets}
{boxes}
<path d="M164 194V232H1116V194M640 232V252" stroke="{C['line']}" stroke-dasharray="3 4"/>
{panels}
<g transform="translate(1160 312) rotate(-14)" style="animation:stamp 5s ease-out infinite">
<circle r="50" stroke="{C['ember']}" stroke-width="3"/><circle r="43" stroke="{C['ember']}" stroke-opacity=".5"/>
<text y="-6" class="m" font-size="14" font-weight="700" letter-spacing="2" fill="{C['ember']}" text-anchor="middle">SAME</text>
<text y="13" class="m" font-size="14" font-weight="700" letter-spacing="2" fill="{C['ember']}" text-anchor="middle">STORY</text>
<text y="31" class="m" font-size="11" fill="{C['ember']}" text-anchor="middle">✓ ✓ ✓</text></g>
<text x="64" y="428" class="m" font-size="12" letter-spacing="1.5" fill="{C['dim']}">INFRA ▸ TERRAFORM · AWS ECS · GITHUB ACTIONS · OIDC · HTTPS · HEALTH CHECKS</text>
<text x="1216" y="428" class="m" font-size="12" letter-spacing="1.5" fill="{C['dim']}" text-anchor="end">POINT-IN-TIME · REPRODUCIBLE · AUDITABLE</text>"""
    css = ("@keyframes flow{0%{transform:translateX(0);opacity:0}5%{opacity:1}95%{opacity:1}100%{transform:translateX(1160px);opacity:0}}"
           "@keyframes stamp{0%{transform:translate(1160px,312px) rotate(-14deg) scale(1.6);opacity:0}"
           "8%{transform:translate(1160px,312px) rotate(-14deg) scale(1);opacity:1}"
           "85%{opacity:1}100%{transform:translate(1160px,312px) rotate(-14deg) scale(1);opacity:0}}")
    svg("field-notes.svg", W, H, "Field notes — make the layers agree",
        "Pipeline: sources, ingest, entity matching, validation, export to CSV, Parquet and APIs. "
        "The API response, stored row and deployed service carry the same checksum — they tell the same story. "
        "Infrastructure: Terraform, AWS ECS, GitHub Actions, OIDC, HTTPS, health checks.", body, css)


# ─────────────────────────────────────────────────────────────────── pinout
def pinout():
    W, H = 1280, 680
    X0, Y0, X1, Y1 = 440, 200, 840, 480
    groups = {
        "left": (["GO", "PYTHON", "TYPESCRIPT", "SQL", "SWIFT"], C["mint"], "LANGUAGES"),
        "bottom": (["NEXT.JS", "REACT", "FIREBASE", "OLLAMA", "MCP", "AGENTS"], C["violet"], "SURFACES + AI"),
        "right": (["LINUX", "GH ACTIONS", "DOCKER", "TERRAFORM", "AWS"], C["amber"], "INFRASTRUCTURE"),
        "top": (["PANDAS", "S3", "POSTGRES", "NODE.JS", "FASTAPI"], C["sky"], "BACKENDS + DATA"),
    }
    out, pin = [], 1
    k = 0

    def sig(path, col, delay):
        return (f'<path d="{path}" stroke="{col}" stroke-width="2" stroke-dasharray="10 90" '
                f'style="animation:sig 3s {delay:.2f}s linear infinite"/>')

    names, col, _ = groups["left"]
    for i, n in enumerate(names):
        y = 232 + i * 54
        hot = n == "GO"
        out.append(f'<rect x="384" y="{y - 6}" width="56" height="12" rx="2" fill="{col if hot else C["panel2"]}" fill-opacity="{.9 if hot else 1}" stroke="{col}" stroke-opacity=".7"/>'
                   f'<path d="M250 {y}H384" stroke="{col}" stroke-opacity=".3"/>{sig(f"M250 {y}H384", col, -k * .37)}'
                   f'<text x="236" y="{y + 6}" class="m" font-size="17" font-weight="{800 if hot else 500}" fill="{C["paper"] if hot else C["muted"]}" text-anchor="end">{n}</text>'
                   f'<text x="452" y="{y + 4}" class="m" font-size="10" fill="{C["dim"]}">{pin:02d}</text>')
        pin += 1; k += 1
    names, col, _ = groups["bottom"]
    for i, n in enumerate(names):
        x = 480 + i * 64
        out.append(f'<rect x="{x - 6}" y="480" width="12" height="56" rx="2" fill="{C["panel2"]}" stroke="{col}" stroke-opacity=".7"/>'
                   f'<path d="M{x} 536V560" stroke="{col}" stroke-opacity=".3"/>'
                   f'<text transform="translate({x + 6} 572) rotate(90)" class="m" font-size="15" fill="{C["muted"]}">{n}</text>'
                   f'{sig(f"M{x} 560V480", col, -k * .37)}'
                   f'<text x="{x}" y="470" class="m" font-size="10" fill="{C["dim"]}" text-anchor="middle">{pin:02d}</text>')
        pin += 1; k += 1
    names, col, _ = groups["right"]
    for i, n in enumerate(names):
        y = 448 - i * 54
        out.append(f'<rect x="840" y="{y - 6}" width="56" height="12" rx="2" fill="{C["panel2"]}" stroke="{col}" stroke-opacity=".7"/>'
                   f'<path d="M896 {y}H1030" stroke="{col}" stroke-opacity=".3"/>{sig(f"M1030 {y}H896", col, -k * .37)}'
                   f'<text x="1044" y="{y + 6}" class="m" font-size="17" fill="{C["muted"]}">{n}</text>'
                   f'<text x="828" y="{y + 4}" class="m" font-size="10" fill="{C["dim"]}" text-anchor="end">{pin:02d}</text>')
        pin += 1; k += 1
    names, col, _ = groups["top"]
    for i, n in enumerate(names):
        x = 800 - i * 80
        out.append(f'<rect x="{x - 6}" y="144" width="12" height="56" rx="2" fill="{C["panel2"]}" stroke="{col}" stroke-opacity=".7"/>'
                   f'<path d="M{x} 120V144" stroke="{col}" stroke-opacity=".3"/>'
                   f'<text transform="translate({x + 6} 108) rotate(-90)" class="m" font-size="15" fill="{C["muted"]}">{n}</text>'
                   f'{sig(f"M{x} 120V200", col, -k * .37)}'
                   f'<text x="{x}" y="218" class="m" font-size="10" fill="{C["dim"]}" text-anchor="middle">{pin:02d}</text>')
        pin += 1; k += 1

    legend = "".join(
        f'<rect x="64" y="{540 + i * 24}" width="12" height="12" rx="2" fill="{col}" fill-opacity=".85"/>'
        f'<text x="86" y="{551 + i * 24}" class="m" font-size="13" letter-spacing="1.5" fill="{C["muted"]}">{label}</text>'
        for i, (_, col, label) in enumerate(groups.values()))
    body = f"""
<rect width="{W}" height="{H}" rx="20" fill="{C['ink']}"/>
<rect x="32" y="32" width="1216" height="616" fill="url(#dots)"/>
<rect x="32.5" y="32.5" width="1215" height="615" rx="6" stroke="{C['line']}"/>
{crop_marks(32, 32, 1248, 648)}
<text x="64" y="72" class="m" font-size="13" letter-spacing="2" fill="{C['muted']}">FIG. 3 <tspan fill="{C['dim']}">— PIN CONFIGURATION (TOP VIEW)</tspan></text>
<text x="64" y="104" class="f" font-size="26" fill="{C['violet']}">tools of the trade.</text>
<text x="1216" y="72" class="m" font-size="12" letter-spacing="1.5" fill="{C['dim']}" text-anchor="end">TYPICAL VALUES · SUBJECT TO CHANGE</text>
{legend}
<text x="1216" y="622" class="f" font-size="16" fill="{C['dim']}" text-anchor="end">pin 01 is load-bearing.</text>
{''.join(out)}
<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" rx="14" fill="#0D131A" stroke="{C['line']}" stroke-width="2"/>
<rect x="{X0 + 14}" y="{Y0 + 14}" width="{X1 - X0 - 28}" height="{Y1 - Y0 - 28}" rx="8" stroke="{C['paper']}" stroke-opacity=".06"/>
<circle cx="{X0 + 34}" cy="{Y0 + 34}" r="9" fill="{C['ink']}" stroke="{C['line']}"/><circle cx="{X0 + 34}" cy="{Y0 + 34}" r="3.5" fill="{C['mint']}" class="pulse"/>
<text x="640" y="334" class="s" font-size="62" font-weight="800" letter-spacing="-2" fill="{C['paper']}" text-anchor="middle">AGNI<tspan fill="{C['ember']}">-26</tspan></text>
<text x="640" y="370" class="m" font-size="14" letter-spacing="3" fill="{C['muted']}" text-anchor="middle">GO-NATIVE SYSTEMS UNIT</text>
<text x="640" y="420" class="m" font-size="11" letter-spacing="2" fill="{C['dim']}" text-anchor="middle">TRIBENI · IN · LOT 2026.12</text>
<rect x="452" y="232" width="376" height="2" fill="{C['ember']}" fill-opacity=".5" style="animation:shimmer 5s ease-in-out infinite"/>
"""
    css = ("@keyframes sig{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}"
           "@keyframes shimmer{0%,100%{transform:translateY(0);opacity:0}10%{opacity:.8}90%{opacity:.8}50%{transform:translateY(220px)}}")
    desc = "Tools of the trade drawn as an IC pinout. " + " ".join(
        f"{label.title()}: {', '.join(n)}." for n, _, label in groups.values())
    svg("pinout.svg", W, H, "Pinout — tools of the trade", desc, body, css)


# ─────────────────────────────────────────────────────────────────── footer
def footer():
    W, H = 1280, 330
    total = 6.0
    lines = [
        (f'<tspan fill="{C["ember"]}">$</tspan> ping agnibha', .2),
        (f'<tspan fill="{C["dim"]}">PING agnibha (UTC+05:30): 56 data bytes</tspan>', 1.2),
        (f'64 bytes: seq=0 topic=<tspan fill="{C["mint"]}">storage-engines</tspan>   <tspan fill="{C["dim"]}">ok</tspan>', 2.0),
        (f'64 bytes: seq=1 topic=<tspan fill="{C["amber"]}">developer-tools</tspan>   <tspan fill="{C["dim"]}">ok</tspan>', 2.6),
        (f'64 bytes: seq=2 topic=<tspan fill="{C["violet"]}">useful-ai-systems</tspan> <tspan fill="{C["dim"]}">ok</tspan>', 3.2),
        (f'<tspan fill="{C["dim"]}">--- 3 sent, 3 received, 0% loss. say hello. ---</tspan>', 4.0),
    ]
    term = "".join(
        f'<text x="88" y="{114 + i * 28}" class="m" font-size="16" fill="{C["paper"]}">{s}{appear(t, total)}</text>'
        for i, (s, t) in enumerate(lines))
    embers = "".join(
        f'<circle cx="{930 + (k * 61) % 230}" cy="{196 + (k * 17) % 30}" r="{1.5 + (k % 3) * .8}" fill="{(C["ember"], C["amber"], C["red"])[k % 3]}" '
        f'style="animation:rise {3.4 + (k % 5) * .5}s {-(k * .47):.2f}s ease-out infinite"/>' for k in range(14))
    body = f"""
<rect width="{W}" height="{H}" rx="20" fill="{C['ink']}"/>
<radialGradient id="fire" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1040 230) scale(320 200)"><stop stop-color="{C['ember']}" stop-opacity=".22"/><stop offset="1" stop-color="{C['ember']}" stop-opacity="0"/></radialGradient>
<rect width="{W}" height="{H}" rx="20" fill="url(#fire)"/>
<linearGradient id="eof" x1="0" y1="110" x2="0" y2="240" gradientUnits="userSpaceOnUse"><stop stop-color="{C['amber']}"/><stop offset="1" stop-color="{C['ember']}"/></linearGradient>
<rect x="32.5" y="32.5" width="1215" height="265" rx="6" stroke="{C['line']}"/>
{crop_marks(32, 32, 1248, 298)}
<rect x="64" y="64" width="660" height="210" rx="10" fill="{C['panel']}" stroke="{C['line']}"/>
<circle cx="84" cy="82" r="4.5" fill="{C['red']}" fill-opacity=".8"/><circle cx="100" cy="82" r="4.5" fill="{C['amber']}" fill-opacity=".8"/><circle cx="116" cy="82" r="4.5" fill="{C['mint']}" fill-opacity=".8"/>
{term}
{embers}
<text x="1040" y="226" class="s" font-size="150" font-weight="900" letter-spacing="-6" fill="url(#eof)" text-anchor="middle">EOF</text>
<text x="1040" y="264" class="f" font-size="19" fill="{C['muted']}" text-anchor="middle">thanks for scrolling all the way down.</text>
<text x="1216" y="88" class="m" font-size="11" letter-spacing="2" fill="{C['dim']}" text-anchor="end">HAND-DRAWN SVG · NO TRACKERS · NO STAT CARDS</text>"""
    svg("footer.svg", W, H, "EOF — say hello",
        "A terminal pings Agnibha on three topics — storage engines, developer tools and useful AI systems — "
        "and all three replies come back. End of file.", body)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    print(f"forging → {OUT}")
    header(); dividers(); modules(); side_quests(); field_notes(); pinout(); footer()
