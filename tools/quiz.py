"""Fact Attack quiz Reel builder (Wed/Sat pillar).

Renders cover, 5 question slides (+ a 'b' reveal version of each) and CTA at 1080x1350.
Output: /home/claude/fa/reel_quiz_{i}.png and reel_quiz_{i}b.png (reveal) for i=2..6.
Reusable pieces: limb() tapered-curve generator, grit() texture filter, water/sky scenes.
Run:  cd tools && python3 quiz.py
"""
import asyncio, random, math, os
os.environ["REEL"] = "1"
from render2 import CSS, page, starfield, COMMON_DEFS, P, O, Y, W, H
from playwright.async_api import async_playwright

OUT = os.environ.get("OUT", "/home/claude/fa")


# ---------------- generic helpers ----------------
def grit(id_, freq="0.02", seed=3, strength=1.3, bias=0.85, color="0 0 0"):
    """Texture filter: darkens the shape with fractal-noise blotches (keeps alpha of the source)."""
    r, g, b = color.split()
    return f'''<filter id="{id_}" x="-10%" y="-10%" width="120%" height="120%">
<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="4" seed="{seed}"/>
<feColorMatrix values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {b}  0 0 0 -{strength} {bias}" result="n"/>
<feComposite in="n" in2="SourceGraphic" operator="in" result="d"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="d"/></feMerge></filter>'''


def limb(x, y, ang, length, w0, w1, curl=0.0, wave=0.0, n=48, bulge=0.0):
    """Tapered curved limb as a closed path. ang in degrees, curl = total extra turn (deg), wave = sinus wiggle."""
    pts, a = [], math.radians(ang)
    px, py = x, y
    step = length / n
    for k in range(n + 1):
        t = k / n
        th = a + math.radians(curl) * t ** 2 + math.radians(wave) * math.sin(t * math.pi * 2)
        w = (w0 + (w1 - w0) * t) * (1 + bulge * math.sin(math.pi * t))
        pts.append((px, py, th, w / 2))
        px += step * math.cos(th); py += step * math.sin(th)
    L = [(p[0] - p[3] * math.sin(p[2]), p[1] + p[3] * math.cos(p[2])) for p in pts]
    R = [(p[0] + p[3] * math.sin(p[2]), p[1] - p[3] * math.cos(p[2])) for p in pts]
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in L)
    tip = pts[-1]
    d += f" Q{tip[0] + 1.2 * tip[3] * math.cos(tip[2]):.1f} {tip[1] + 1.2 * tip[3] * math.sin(tip[2]):.1f} {R[-1][0]:.1f} {R[-1][1]:.1f}"
    d += " L" + " L".join(f"{a:.1f} {b:.1f}" for a, b in reversed(R)) + " Z"
    return d, pts


def smooth(pts, closed=True):
    """Catmull-Rom -> cubic Bezier path through points (closed silhouette)."""
    n = len(pts); d = f"M{pts[0][0]} {pts[0][1]}"
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}"
    return d + (" Z" if closed else "")


BEAR = [(0,120),(30,100),(70,88),(112,66),(122,46),(140,48),(148,70),(190,88),(262,60),(400,66),(520,84),(560,118),(578,170),(566,232),(566,318),(572,342),(524,348),(500,336),(494,252),(452,226),(330,228),(278,244),(280,320),(286,342),(236,350),(206,338),(206,250),(172,206),(122,172),(66,152),(24,142),(4,134)]
BEAR_FAR = [(214,240),(250,250),(254,340),(214,344),(206,300)]
HORSE = [(0,150),(8,176),(60,182),(104,166),(150,250),(172,300),(178,440),(176,492),(204,494),(206,330),(260,334),(400,334),(428,340),(446,440),(440,492),(472,494),(476,400),(488,330),(506,250),(488,190),(450,178),(330,192),(230,170),(176,96),(130,40),(116,6),(102,36),(62,60)]


def scene_svg(sky, defs, body, stars=0, seed=1, fade=True):
    st = f'<g opacity=".8">{starfield(seed, stars)}</g>' if stars else ""
    return f'''<svg class="abs" style="top:0;left:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{COMMON_DEFS}<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{sky}</linearGradient>{defs}</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>{st}
{body}
{f'<rect y="{H*0.5:.0f}" width="{W}" height="{H*0.5:.0f}" fill="url(#fadeB)"/>' if fade else ''}
<rect width="{W}" height="{H}" fill="url(#vign)"/></svg>'''


# ---------------- 1. OCTOPUS: deep sea ----------------
def octopus():
    defs = grit("ogrit", "0.018", 5, 1.6, 0.9) + '''
<radialGradient id="mant" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#ff8a5a"/><stop offset=".5" stop-color="#c8361e"/><stop offset="1" stop-color="#4a0a10"/></radialGradient>
<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bff4ff" stop-opacity=".55"/><stop offset="1" stop-color="#bff4ff" stop-opacity="0"/></linearGradient>
<filter id="caust" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency="0.012 0.02" numOctaves="2" seed="8"/>
<feColorMatrix values="0 0 0 0 .6  0 0 0 0 .95  0 0 0 0 1  0 0 0 -2.4 1.1"/></filter>'''
    sky = '<stop offset="0" stop-color="#0d5a7a"/><stop offset=".3" stop-color="#0b2a55"/><stop offset=".7" stop-color="#14063a"/><stop offset="1" stop-color="#04010a"/>'
    rays = "".join(f'<polygon points="{x},-20 {x+w},-20 {x+w*3+260},{H} {x-120},{H}" fill="url(#ray)" opacity="{o}"/>'
                   for x, w, o in [(120, 60, .35), (380, 40, .25), (560, 90, .3), (860, 50, .22)])
    random.seed(21)
    snow = "".join(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,H):.0f}" r="{random.uniform(1,3.2):.1f}" fill="#cfefff" opacity="{random.uniform(.2,.7):.2f}"/>' for _ in range(140))
    # tentacles fanning out from mantle base, bleeding off the edges
    cx, cy = 720, 420
    arms, suckers = [], []
    specs = [(150, 760, 90, 110, 18), (120, 720, -140, 105, 20), (175, 820, 160, 120, 16), (100, 700, -200, 95, 22),
             (60, 640, -250, 90, 25), (200, 700, 230, 95, 30), (30, 560, -300, 80, 35), (230, 600, 280, 80, 30)]
    for i, (ang, ln, curl, w0, wv) in enumerate(specs):
        sx = cx + 120 * math.cos(math.radians(ang)) * .8
        sy = cy + 180
        d, pts = limb(sx, sy, ang, ln, w0, 10, curl, wv)
        arms.append(d)
        for k in range(6, len(pts) - 3, 3):
            px, py, th, hw = pts[k]
            r = max(4, hw * 0.42)
            ox, oy = px + (hw * .55) * math.sin(th), py - (hw * .55) * math.cos(th)
            suckers.append(f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r:.1f}" fill="#ffc2a8" stroke="#7a1a14" stroke-width="{max(1.5,r*.25):.1f}"/><circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r*.35:.1f}" fill="#7a1a14"/>')
    body = f'''<rect width="{W}" height="{H}" filter="url(#caust)" opacity=".35"/>{rays}
<circle cx="{cx}" cy="{cy}" r="460" fill="#ff5a3a" opacity=".22" filter="url(#blur60)"/>
<g filter="url(#ogrit)">
 {''.join(f'<path d="{d}" fill="url(#mant)"/>' for d in arms)}
 <ellipse cx="{cx+20}" cy="{cy-90}" rx="250" ry="300" fill="url(#mant)" transform="rotate(-22 {cx} {cy})"/>
 <ellipse cx="{cx-40}" cy="{cy+150}" rx="210" ry="120" fill="url(#mant)"/>
</g>
{''.join(suckers)}
<g transform="translate({cx-130} {cy+70})"><ellipse rx="44" ry="34" fill="#f4d27a"/><rect x="-30" y="-8" width="60" height="16" rx="8" fill="#140306"/></g>
<g transform="translate({cx+60} {cy+60})"><ellipse rx="40" ry="31" fill="#f4d27a"/><rect x="-27" y="-7" width="54" height="14" rx="7" fill="#140306"/></g>
<ellipse cx="{cx-60}" cy="{cy-250}" rx="90" ry="40" fill="#fff" opacity=".18" filter="url(#glow8)" transform="rotate(-30 {cx} {cy})"/>
{snow}'''
    return scene_svg(sky, defs, body)


# ---------------- 2. BANANAS: jungle at dusk ----------------
def bananas():
    defs = grit("bgrit", "0.03 0.006", 7, 1.1, 0.75) + grit("lgrit", "0.004 0.05", 2, 1.4, 0.9) + '''
<linearGradient id="ban" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6a00"/><stop offset=".35" stop-color="#ffe14a"/><stop offset=".6" stop-color="#f2c400"/><stop offset="1" stop-color="#7a5200"/></linearGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7a2a"/><stop offset="1" stop-color="#0b2a10"/></linearGradient>'''
    sky = '<stop offset="0" stop-color="#14062e"/><stop offset=".35" stop-color="#4a1468"/><stop offset=".6" stop-color="#d0503a"/><stop offset=".72" stop-color="#ffb050"/><stop offset=".8" stop-color="#1a0a14"/>'

    def leaf(x, y, ang, ln, wd, col="url(#leaf)", op=1):
        d, pts = limb(x, y, ang, ln, wd * .35, 6, 25, 0, bulge=1.6)
        mid = "M" + " L".join(f"{p[0]:.0f} {p[1]:.0f}" for p in pts)
        slits = "".join(f'<path d="M{p[0]:.0f} {p[1]:.0f} L{p[0]+p[3]*1.1*math.sin(p[2]):.0f} {p[1]-p[3]*1.1*math.cos(p[2]):.0f}" stroke="#05140a" stroke-width="3"/>' for p in pts[8:-6:7])
        return f'<g opacity="{op}"><path d="{d}" fill="{col}" filter="url(#lgrit)"/><path d="{mid}" stroke="#9ad07a" stroke-width="5" fill="none" opacity=".6"/>{slits}</g>'
    leaves = leaf(-80, 380, -35, 900, 320, op=.55) + leaf(1160, 180, 200, 900, 300, op=.6) + leaf(1100, 900, 215, 800, 260) + leaf(-60, 820, -20, 760, 260)
    # banana bunch hanging from top-right: tiers of upward-curving fingers
    stalk = '<path d="M800 -40 C790 120 780 260 770 420 L795 420 C805 260 815 120 830 -40Z" fill="#3a5a10"/>'
    fingers = []
    for tier in range(4):
        ty = 200 + tier * 80
        for j in (-3, 3, -2, 2, -1, 1):
            ang = -90 + j * 26 + random.Random(tier * 10 + j).uniform(-4, 4)
            x0 = 785 + j * 10
            d, pts = limb(x0, ty, ang, 270 - tier * 12, 30, 20, 50 if j < 0 else -50, 0, bulge=0.9)
            tip = pts[-1]
            fingers.append((tier, f'<path d="{d}" fill="url(#ban)" stroke="#5a3a00" stroke-width="3" filter="url(#bgrit)"/>'
                                  f'<circle cx="{tip[0]:.0f}" cy="{tip[1]:.0f}" r="9" fill="#2a1a06"/>'))
    bunch = "".join(f for _, f in sorted(fingers, key=lambda z: -z[0]))
    body = f'''<circle cx="540" cy="860" r="260" fill="#ffd27a" opacity=".9" filter="url(#blur30)"/>
<circle cx="540" cy="860" r="500" fill="#ff7a30" opacity=".35" filter="url(#blur60)"/>
<path d="M0 900 Q200 820 380 880 T760 860 T1080 870 L1080 1350 L0 1350Z" fill="#0d0a14"/>
{leaves}
<circle cx="790" cy="420" r="360" fill="{Y}" opacity=".18" filter="url(#blur60)"/>
{stalk}{bunch}
<path d="M790 420 C800 520 810 600 820 700" stroke="#3a2a10" stroke-width="16" fill="none"/>
<path d="M820 690 C870 740 880 830 820 880 C770 830 770 740 820 690Z" fill="#6a1a3a" stroke="#3a0a1a" stroke-width="4"/>'''
    return scene_svg(sky, defs, body, stars=60, seed=31)


# ---------------- 3. FLAMINGOS: sunset lagoon ----------------
def flamingo(x, y, s, flip=False, leg_up=True):
    sx = -s if flip else s
    neck, _ = limb(40, -40, -80, 230, 22, 15, -230, 18)
    return f'''<g transform="translate({x} {y}) scale({sx} {s})">
<path d="{neck}" fill="url(#pink)"/>
<ellipse cx="0" cy="0" rx="95" ry="58" fill="url(#pink)" transform="rotate(-12)"/>
<path d="M-80 -10 C-130 -20 -150 10 -165 30 C-120 30 -90 20 -70 15Z" fill="#e0507a"/>
<path d="M10 -30 C-20 -10 -40 20 -60 30" stroke="#ff9ab8" stroke-width="10" fill="none" opacity=".7"/>
<ellipse cx="88" cy="-232" rx="24" ry="20" fill="#ff8aa8"/>
<path d="M104 -236 C130 -232 138 -214 130 -190 C122 -205 112 -212 98 -220Z" fill="#fff2e0"/>
<path d="M128 -205 C134 -195 132 -186 126 -180 C122 -190 120 -196 118 -202Z" fill="#14060a"/>
<circle cx="90" cy="-238" r="4" fill="#14060a"/>
<path d="M0 50 L6 260" stroke="#e86a8a" stroke-width="8"/>
{('<path d="M-12 48 L-30 140 L10 120" stroke="#e86a8a" stroke-width="8" fill="none"/>' if leg_up else '<path d="M-14 50 L-26 260" stroke="#e86a8a" stroke-width="8"/>')}</g>'''


def flamingos():
    defs = grit("fgrit", "0.04", 4, .9, .5) + f'''
<linearGradient id="pink" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb3c8"/><stop offset=".6" stop-color="#ff5c8a"/><stop offset="1" stop-color="#c02a5a"/></linearGradient>
<linearGradient id="lag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a5a"/><stop offset=".25" stop-color="#7a2a6a"/><stop offset="1" stop-color="#0a0214"/></linearGradient>
<filter id="ripples" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.002 0.07" numOctaves="3" seed="9"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 .75  0 0 0 0 .8  0 0 0 2.4 -1.3"/></filter>
<linearGradient id="rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="rfm"><rect x="0" y="780" width="{W}" height="520" fill="url(#rf)"/></mask>
<filter id="rb"><feGaussianBlur stdDeviation="3 8"/></filter>'''
    sky = '<stop offset="0" stop-color="#1a0638"/><stop offset=".3" stop-color="#6a1a6a"/><stop offset=".5" stop-color="#e0503a"/><stop offset=".58" stop-color="#ffc060"/>'
    birds = (flamingo(230, 620, .75, leg_up=False) + flamingo(420, 650, .6, flip=True, leg_up=False) +
             flamingo(110, 690, .5, leg_up=False) + flamingo(760, 520, 1.6))
    hills = '<path d="M0 760 Q160 700 320 740 T640 720 T1080 750 L1080 790 L0 790Z" fill="#2a0a2a"/>'
    whole = f'<g filter="url(#fgrit)">{birds}</g>'
    body = f'''<circle cx="430" cy="740" r="190" fill="#ffe0a0"/><circle cx="430" cy="740" r="460" fill="#ff7040" opacity=".45" filter="url(#blur60)"/>
{hills}
<rect x="0" y="785" width="{W}" height="{H-785}" fill="url(#lag)"/>
<rect x="0" y="785" width="{W}" height="{H-785}" filter="url(#ripples)" opacity=".45"/>
<g mask="url(#rfm)"><g transform="translate(0 {2*785+30}) scale(1 -1)" filter="url(#rb)" opacity=".75">{whole}</g></g>
<rect x="0" y="780" width="{W}" height="10" fill="#ffd0a0" opacity=".6" filter="url(#glow8)"/>
{whole}'''
    return scene_svg(sky, defs, body, stars=40, seed=41)


# ---------------- 4. POLAR BEAR: arctic night, aurora ----------------
def polarbear():
    defs = grit("pgrit", "0.03", 11, 1.0, 0.55, "0.2 0.3 0.45") + '''
<linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#e3ecf5"/><stop offset="1" stop-color="#8aa0be"/></linearGradient>
<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3dffb0" stop-opacity="0"/><stop offset=".4" stop-color="#3dffb0" stop-opacity=".6"/><stop offset=".75" stop-color="#a060ff" stop-opacity=".55"/><stop offset="1" stop-color="#a060ff" stop-opacity="0"/></linearGradient>
<filter id="ice" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.008 0.03" numOctaves="4" seed="6"/>
<feColorMatrix values="0 0 0 0.25 0.7  0 0 0 0.25 0.8  0 0 0 0.25 0.92  0 0 0 0 1"/></filter>
<linearGradient id="sea3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2a4a"/><stop offset="1" stop-color="#020614"/></linearGradient>'''
    sky = '<stop offset="0" stop-color="#020814"/><stop offset=".45" stop-color="#0b1f3a"/><stop offset=".6" stop-color="#1f4466"/>'
    # bear walking left, rear bleeding off the right edge
    bear = f'''<g transform="translate(480 250) scale(1.45)">
<g filter="url(#pgrit)"><path d="{smooth([(x+40,y) for x,y in BEAR_FAR])}" fill="#9fb2c8"/><path d="{smooth([(x+300,y) for x,y in BEAR_FAR])}" fill="#9fb2c8"/>
<path d="{smooth(BEAR)}" fill="url(#fur)"/></g>
<path d="M150 70 C230 50 330 50 420 62" stroke="#fff" stroke-width="6" fill="none" opacity=".7" filter="url(#glow8)"/>
<ellipse cx="10" cy="118" rx="13" ry="10" fill="#0a0a10"/>
<circle cx="78" cy="98" r="6" fill="#0a0a10"/><circle cx="80" cy="96" r="2" fill="#fff"/>
<path d="M12 140 Q40 150 66 146" stroke="#3a4050" stroke-width="4" fill="none"/>
<circle cx="132" cy="58" r="7" fill="#7a8aa0"/></g>'''
    bx, by = 560, 640
    body = f'''<path d="M-50 220 C200 90 420 330 650 190 S1000 140 1150 240 L1150 400 C900 280 700 500 420 360 S100 360 -50 450 Z" fill="url(#aur)" filter="url(#blur30)"/>
<path d="M-50 360 C250 280 500 460 760 340 S1050 310 1150 380 L1150 450 C900 400 650 540 420 450 S100 450 -50 500 Z" fill="url(#aur)" opacity=".7" filter="url(#blur30)"/>
<rect x="0" y="760" width="{W}" height="{H-760}" fill="url(#sea3)"/>
<path d="M-20 900 L160 860 L1100 870 L1100 1350 L-20 1350Z" fill="#cfd9e6"/>
<path d="M-20 900 L160 860 L1100 870 L1100 1350 L-20 1350Z" filter="url(#ice)"/>
<path d="M60 790 L200 770 L320 800 L180 815Z M760 780 L960 770 L1000 795 L800 805Z" fill="#9fb6d0" opacity=".8"/>
<ellipse cx="700" cy="935" rx="520" ry="40" fill="#203048" opacity=".45" filter="url(#glow8)"/>
<circle cx="{bx}" cy="{by}" r="420" fill="#bfe8ff" opacity=".12" filter="url(#blur60)"/>
{bear}'''
    return scene_svg(sky, defs, body, stars=150, seed=51)


# ---------------- 5. UNICORN: Scottish highlands, castle, moon ----------------
def unicorn():
    defs = grit("ugrit", "0.025", 13, .8, .45, "0.3 0.2 0.5") + '''
<linearGradient id="uni" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#e6e0ff"/><stop offset="1" stop-color="#9a8ad0"/></linearGradient>
<linearGradient id="horn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe680"/><stop offset=".5" stop-color="#fff6c0"/><stop offset="1" stop-color="#c89a20"/></linearGradient>
<linearGradient id="mane" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c05bff"/><stop offset="1" stop-color="#ff5ab0"/></linearGradient>
<filter id="mist" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.012" numOctaves="4" seed="17"/>
<feColorMatrix values="0 0 0 0 .8  0 0 0 0 .75  0 0 0 0 1  0 0 0 1.6 -.7"/></filter>
<filter id="heath" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.05" numOctaves="4" seed="3"/>
<feColorMatrix values="0 0 0 0.3 0.12  0 0 0 0.2 0.04  0 0 0 0.35 0.14  0 0 0 0 1"/></filter>'''
    ux, uy = 700, 560
    sky = '<stop offset="0" stop-color="#05021a"/><stop offset=".45" stop-color="#1e0a4a"/><stop offset=".62" stop-color="#4a1a6a"/>'
    # castle on crag (left)
    castle = '''<g fill="#0c0418"><path d="M-20 700 L60 560 L150 520 L260 600 L330 700Z"/>
<rect x="70" y="380" width="70" height="180"/><rect x="140" y="430" width="90" height="120"/><rect x="200" y="340" width="50" height="200"/>
<polygon points="200,340 225,280 250,340"/><polygon points="70,380 105,320 140,380"/>
<g>''' + "".join(f'<rect x="{70+i*14}" y="370" width="8" height="12"/>' for i in range(5)) + '''</g></g>
<g fill="#ffc860">''' + "".join(f'<rect x="{x}" y="{y}" width="9" height="15" opacity=".9"/>' for x, y in [(95, 420), (165, 460), (215, 380), (190, 480)]) + "</g>"
    # unicorn standing, facing left, rear bleeding off the right edge
    uni = f'''<g transform="translate(560 190) scale(1.05)">
<path d="{smooth([(300+x*.9,y) for x,y in [(470,190),(560,230),(600,330),(580,430),(540,470),(560,380),(530,280),(490,230)]])}" fill="url(#mane)"/>
<path d="{smooth([(x+40,y) for x,y in [(180,330),(205,330),(210,492),(186,494)]])}" fill="#9a8ad0"/>
<path d="{smooth([(x+40,y) for x,y in [(430,334),(470,330),(480,494),(452,494)]])}" fill="#9a8ad0"/>
<g filter="url(#ugrit)"><path d="{smooth(HORSE)}" fill="url(#uni)"/></g>
<path d="{smooth([(118,20),(150,40),(190,90),(236,150),(262,176),(210,190),(170,150),(130,90),(104,50)])}" fill="url(#mane)"/>
<polygon points="84,50 108,40 30,-130" fill="url(#horn)" filter="url(#glow8)" opacity=".8"/>
<polygon points="84,50 108,40 30,-130" fill="url(#horn)"/>
<path d="M60 0 L96 20 M50 -30 L86 -6 M42 -62 L72 -40" stroke="#c89a20" stroke-width="4"/>
<circle cx="60" cy="92" r="8" fill="#14062e"/><circle cx="62" cy="90" r="2.5" fill="#fff"/>
<ellipse cx="14" cy="160" rx="7" ry="5" fill="#5a4a7a"/>
<path d="M150 80 C200 140 300 180 440 190" stroke="#fff" stroke-width="6" fill="none" opacity=".6" filter="url(#glow8)"/></g>'''
    body = f'''<circle cx="900" cy="230" r="135" fill="#fff4d6"/><circle cx="900" cy="230" r="330" fill="#d0b0ff" opacity=".35" filter="url(#blur60)"/>
<circle cx="860" cy="200" r="28" fill="#e6dcc0" opacity=".6"/><circle cx="940" cy="270" r="18" fill="#e6dcc0" opacity=".6"/>
<path d="M0 640 L180 520 L340 600 L520 470 L700 590 L880 500 L1080 600 L1080 900 L0 900Z" fill="#1a0a34"/>
{castle}
<rect width="{W}" height="{H}" filter="url(#mist)" opacity=".35"/>
<path d="M0 860 Q300 780 620 820 T1080 800 L1080 1350 L0 1350Z" fill="#3a1440"/>
<path d="M0 860 Q300 780 620 820 T1080 800 L1080 1350 L0 1350Z" filter="url(#heath)"/>
<circle cx="820" cy="420" r="380" fill="#c9b0ff" opacity=".28" filter="url(#blur60)"/>
{uni}'''
    return scene_svg(sky, defs, body, stars=180, seed=61)


# ---------------- slide layout ----------------
QCSS = f"""
.qwrap {{ position:absolute; left:60px; right:60px; bottom:76px; }}
.banner {{ display:inline-block; margin:0 0 26px 6px; font-weight:900; font-style:italic; font-size:44px; padding:12px 30px;
  border-radius:10px; transform:rotate(-2deg); text-transform:uppercase; letter-spacing:-1px; }}
.banner.q {{ background:rgba(8,3,16,.6); color:{Y}; border:4px solid {Y}; }}
.banner.a {{ background:{O}; color:#fff; box-shadow:8px 8px 0 {P}; }}
.qcard {{ padding:34px 38px 38px; background:rgba(8,3,16,.74); backdrop-filter:blur(6px); border:5px solid {P};
  border-radius:10px; box-shadow:12px 12px 0 {O}; }}
.qtext {{ font-weight:800; font-size:44px; line-height:1.2; margin-bottom:26px; }}
.opts {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; }}
.opt {{ display:flex; align-items:center; gap:16px; padding:14px 18px; border:3px solid rgba(255,255,255,.4); border-radius:12px;
  font-weight:800; font-size:40px; background:rgba(255,255,255,.06); }}
.opt span {{ white-space:nowrap; }}
.opt i {{ flex:none; width:54px; height:54px; border-radius:50%; background:{O}; color:#fff; font-style:italic; font-weight:900;
  font-size:32px; display:flex; align-items:center; justify-content:center; }}
.opt.dim {{ opacity:.28; }}
.opt.ok {{ background:{Y}; color:#000; border-color:{Y}; box-shadow:0 0 34px rgba(236,220,5,.75); transform:scale(1.04); }}
.opt.ok i {{ background:{P}; }}
"""


def qpage(i, bg, n, title, q, opts, correct, reveal, title_top=430, num_top=190, tsize=104):
    cells = ""
    for k, o in enumerate(opts):
        cls = "opt" + ((" ok" if k == correct else " dim") if reveal else "")
        badge = "✓" if (reveal and k == correct) else "ABCD"[k]
        cells += f'<div class="{cls}"><i>{badge}</i><span>{o}</span></div>'
    ban = f'<div class="banner a">{reveal}</div>' if reveal else '<div class="banner q">⏱ Lock your answer…</div>'
    inner = (f'<style>{QCSS}</style><div class="num" style="top:{num_top}px">{n}.</div>'
             f'<div class="title" style="top:{title_top}px;font-size:{tsize}px">{title}</div>'
             f'<div class="qwrap">{ban}<div class="qcard"><div class="qtext">{q}</div><div class="opts">{cells}</div></div></div>')
    return page(i, bg, inner)


QS = [
    (octopus, "Octopus<br>hearts", "How many hearts does an <b style='color:#ECDC05'>octopus</b> have?", ["1", "2", "3", "8"], 2, "3 hearts + BLUE blood 💙"),
    (bananas, "Berry or<br>not?", "Which one is botanically a <b style='color:#ECDC05'>BERRY</b>?", ["Strawberry", "Raspberry", "Banana", "Cherry"], 2, "It's the BANANA 🍌"),
    (flamingos, "Flamingo<br>gang", "A group of <b style='color:#ECDC05'>flamingos</b> is called a…", ["Squad", "Parade", "Blush", "Flamboyance"], 3, "A FLAMBOYANCE 💅"),
    (polarbear, "Polar<br>bear", "What colour is a polar bear's <b style='color:#ECDC05'>SKIN</b>?", ["White", "Pink", "Black", "Grey"], 2, "BLACK! Fur isn't even white"),
    (unicorn, "Scotland", "What is Scotland's official <b style='color:#ECDC05'>national animal</b>?", ["Lion", "Stag", "Golden eagle", "Unicorn"], 3, "THE UNICORN 🦄 Yes, really"),
]


def build():
    bgs = {f.__name__: f() for f, *_ in QS}
    slides = {}
    slides["1"] = page(1, bgs["octopus"], f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,1,10,0) 40%,rgba(4,1,10,.6) 100%)"></div>
<div style="position:absolute;left:60px;right:60px;top:690px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">answers</span><br>
 <span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">that sound</span><br>
 <span style="font-size:124px;color:{Y};text-shadow:6px 6px 0 {P};">made up</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">Can you get <span style="color:{Y}">5/5?</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">WAIT FOR #5</div>""")
    for k, (f, title, q, opts, c, rv) in enumerate(QS):
        i = k + 2
        slides[f"{i}"] = qpage(i, bgs[f.__name__], k + 1, title, q, opts, c, None)
        slides[f"{i}b"] = qpage(i, bgs[f.__name__], k + 1, title, q, opts, c, rv)
    slides["7"] = page(7, bgs["unicorn"], f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.6)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know everything 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};">Comment your score /5 below 👇</div></div>""")
    return slides


async def main():
    slides = build()
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for key, html in slides.items():
            await pg.set_content(html)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{OUT}/reel_quiz_{key}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
