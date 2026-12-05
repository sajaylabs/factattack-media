"""Fact Attack quiz Reel builder, vol 2 (Sat 2026-12-05): animal & food quiz.

Scenes: shark (deep sea), wombat (outback dusk), honey (Egyptian tomb), sea otters (moonlit kelp sea),
koala (eucalyptus sunrise + giant fingerprint). Reuses qpage/grit/limb/smooth/scene_svg from quiz.py.
Output: $OUT/reel_quiz_{i}.png and reel_quiz_{i}b.png (reveal) — feed to reel.py with prefix $OUT/reel_quiz.
Run:  cd tools && python3 quiz2.py
"""
import asyncio, random, math, os
os.environ["REEL"] = "1"
from render2 import page, P, O, Y, W, H
from quiz import grit, limb, smooth, scene_svg, qpage
from playwright.async_api import async_playwright

OUT = os.environ.get("OUT", "/home/claude/fa")


def iso_cube(x, y, s, top="#a0703a", left="#6a4420", right="#4a2c12"):
    h = s * .5
    return (f'<polygon points="{x},{y-h} {x+s},{y} {x},{y+h} {x-s},{y}" fill="{top}"/>'
            f'<polygon points="{x-s},{y} {x},{y+h} {x},{y+h+s*1.1} {x-s},{y+s*1.1}" fill="{left}"/>'
            f'<polygon points="{x+s},{y} {x},{y+h} {x},{y+h+s*1.1} {x+s},{y+s*1.1}" fill="{right}"/>')


# ---------------- 1. SHARK: deep blue, god rays ----------------
SHARK = [(0,100),(40,74),(160,48),(300,40),(370,36),(440,-95),(470,-88),(500,32),(650,52),(780,82),(860,100),(960,-30),(995,-24),
         (925,112),(985,215),(955,220),(860,128),(760,142),(620,165),(500,172),(420,300),(385,292),(390,176),(250,170),(120,155),(40,132)]


def shark():
    defs = grit("sgrit", "0.025", 9, 1.0, .55, "0.05 0.1 0.2") + '''
<linearGradient id="shk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a7894"/><stop offset=".55" stop-color="#3a5672"/><stop offset=".62" stop-color="#d8e4ee"/><stop offset="1" stop-color="#9fb4c6"/></linearGradient>
<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bff4ff" stop-opacity=".5"/><stop offset="1" stop-color="#bff4ff" stop-opacity="0"/></linearGradient>
<filter id="caust" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency="0.01 0.018" numOctaves="2" seed="4"/>
<feColorMatrix values="0 0 0 0 .6  0 0 0 0 .95  0 0 0 0 1  0 0 0 -2.4 1.1"/></filter>'''
    sky = '<stop offset="0" stop-color="#1a8ab0"/><stop offset=".25" stop-color="#0b4a7a"/><stop offset=".65" stop-color="#0a1a44"/><stop offset="1" stop-color="#03020c"/>'
    rays = "".join(f'<polygon points="{x},-20 {x+w},-20 {x+w*3+220},{H} {x-140},{H}" fill="url(#ray)" opacity="{o}"/>'
                   for x, w, o in [(80, 70, .3), (330, 40, .22), (600, 100, .3), (900, 60, .2)])
    random.seed(5)
    snow = "".join(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,H):.0f}" r="{random.uniform(1,3.4):.1f}" fill="#d6f4ff" opacity="{random.uniform(.2,.7):.2f}"/>' for _ in range(150))
    fish = "".join(f'<path d="M{x} {y} q14 -8 28 0 q-14 8 -28 0z M{x+28} {y} l10 -6 v12z" fill="#0b2a4a" opacity=".7"/>'
                   for x, y in [(120, 230), (170, 260), (95, 280), (150, 300), (210, 240), (60, 250), (240, 290)])
    sh = smooth(SHARK)
    body = f'''<rect width="{W}" height="{H}" filter="url(#caust)" opacity=".3"/>{rays}{fish}
<circle cx="720" cy="430" r="460" fill="#4ac0ff" opacity=".18" filter="url(#blur60)"/>
<g transform="translate(330 290) scale(1.3) rotate(-6)">
 <g filter="url(#sgrit)"><path d="{sh}" fill="url(#shk)"/></g>
 <path d="M30 118 Q120 132 210 126" stroke="#1a2a3a" stroke-width="5" fill="none"/>
 {''.join(f'<path d="M{x} 92 q8 22 0 46" stroke="#2a3e54" stroke-width="5" fill="none"/>' for x in (215, 238, 261, 284, 307))}
 <circle cx="92" cy="86" r="11" fill="#05080e"/><circle cx="95" cy="83" r="3.5" fill="#fff"/>
 <path d="M180 52 C320 40 520 40 760 80" stroke="#cfe6ff" stroke-width="6" fill="none" opacity=".5" filter="url(#glow8)"/>
 <path d="M40 132 C200 165 420 178 760 145" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>
</g>{snow}'''
    return scene_svg(sky, defs, body)


# ---------------- 2. WOMBAT: outback dusk, cube poop ----------------
WOMBAT = [(0,180),(12,140),(50,105),(100,80),(130,66),(140,36),(165,26),(176,64),(250,48),(400,38),(530,66),(600,138),(612,230),(594,300),
          (586,352),(522,356),(512,322),(380,334),(226,330),(214,366),(150,366),(150,322),(92,282),(40,244),(10,216)]


def wombat():
    defs = grit("wgrit", "0.035", 21, 1.2, .7, "0.15 0.08 0.04") + '''
<linearGradient id="wfur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a52"/><stop offset=".5" stop-color="#4e3626"/><stop offset="1" stop-color="#1e140c"/></linearGradient>
<filter id="dirt" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.015 0.06" numOctaves="4" seed="12"/>
<feColorMatrix values="0 0 0 0.35 0.45  0 0 0 0.2 0.14  0 0 0 0.1 0.05  0 0 0 0 1"/></filter>'''
    sky = '<stop offset="0" stop-color="#1a0638"/><stop offset=".3" stop-color="#5a1a5a"/><stop offset=".52" stop-color="#e0603a"/><stop offset=".6" stop-color="#ffc060"/>'
    # gum tree silhouettes + rocks
    tree = lambda x, s: (f'<g transform="translate({x} 700) scale({s})" fill="#1a0814"><path d="M-8 0 L-4 -220 Q-40 -300 -90 -320 M-4 -220 Q30 -320 80 -340" stroke="#1a0814" stroke-width="14" fill="none"/>'
                         f'<ellipse cx="-90" cy="-340" rx="90" ry="40"/><ellipse cx="80" cy="-360" rx="110" ry="46"/><ellipse cx="0" cy="-290" rx="70" ry="34"/><rect x="-12" y="-220" width="16" height="220"/></g>')
    cubes = (iso_cube(1010, 650, 36) + iso_cube(930, 690, 40) + iso_cube(840, 700, 34) + iso_cube(1000, 718, 30))
    body = f'''<circle cx="300" cy="760" r="170" fill="#ffe0a0"/><circle cx="300" cy="760" r="480" fill="#ff7040" opacity=".4" filter="url(#blur60)"/>
{tree(110, .8)}{tree(1000, 1.1)}
<path d="M0 700 Q300 670 600 690 T1080 680 L1080 1350 L0 1350Z" fill="#7a3418"/>
<path d="M0 700 Q300 670 600 690 T1080 680 L1080 1350 L0 1350Z" filter="url(#dirt)" opacity=".9"/>
<ellipse cx="760" cy="732" rx="460" ry="40" fill="#1a0a06" opacity=".55" filter="url(#glow8)"/>
<circle cx="720" cy="560" r="420" fill="#ffb070" opacity=".18" filter="url(#blur60)"/>
<g transform="translate(380 250) scale(1.3)">
 <g filter="url(#wgrit)"><path d="{smooth(WOMBAT)}" fill="url(#wfur)"/></g>
 <path d="M140 36 L165 26 L170 62Z" fill="#4a3020"/>
 <ellipse cx="14" cy="172" rx="20" ry="16" fill="#1a100a"/>
 <circle cx="78" cy="128" r="8" fill="#0a0604"/><circle cx="80" cy="126" r="2.5" fill="#fff"/>
 <path d="M160 52 C300 34 450 34 570 92" stroke="#ffb070" stroke-width="10" fill="none" opacity=".7" filter="url(#glow8)"/>
</g>
<circle cx="930" cy="700" r="150" fill="{Y}" opacity=".3" filter="url(#blur30)"/>
{cubes}'''
    return scene_svg(sky, defs, body, stars=50, seed=71)


# ---------------- 3. HONEY: torch-lit Egyptian tomb ----------------
def honey():
    defs = grit("jgrit", "0.03", 14, 1.0, .6, "0.2 0.08 0.02") + '''
<filter id="sandst" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves="5" seed="8"/>
<feColorMatrix values="0 0 0 0.45 0.38  0 0 0 0.32 0.22  0 0 0 0.18 0.08  0 0 0 0 1"/></filter>
<radialGradient id="torch" cx="25%" cy="30%" r="80%"><stop offset="0" stop-color="#ffb040" stop-opacity=".55"/><stop offset=".5" stop-color="#7a2a08" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
<radialGradient id="jar" cx="35%" cy="35%" r="75%"><stop offset="0" stop-color="#e08a4a"/><stop offset=".55" stop-color="#9a4a1e"/><stop offset="1" stop-color="#3a1206"/></radialGradient>
<linearGradient id="hon" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe07a"/><stop offset=".45" stop-color="#f0a010"/><stop offset="1" stop-color="#9a4a00"/></linearGradient>'''
    sky = '<stop offset="0" stop-color="#2a1206"/><stop offset="1" stop-color="#0a0402"/>'
    # wall carvings: generic geometric bands (no real inscriptions)
    band = ""
    for row, y in enumerate((300, 480)):
        band += f'<rect x="0" y="{y-70}" width="{W}" height="6" fill="#3a1a08" opacity=".7"/>'
        for k in range(9):
            x = 40 + k * 120 + (row % 2) * 60
            g = (k + row) % 4
            if g == 0: band += f'<circle cx="{x}" cy="{y-20}" r="22" fill="none" stroke="#3a1a08" stroke-width="7"/><circle cx="{x}" cy="{y-20}" r="6" fill="#3a1a08"/>'
            elif g == 1: band += f'<path d="M{x-30} {y-10} l15 -20 l15 20 l15 -20 l15 20" stroke="#3a1a08" stroke-width="7" fill="none"/>'
            elif g == 2: band += f'<ellipse cx="{x}" cy="{y-40}" rx="14" ry="18" fill="none" stroke="#3a1a08" stroke-width="7"/><path d="M{x} {y-22} v40 M{x-18} {y-6} h36" stroke="#3a1a08" stroke-width="7"/>'
            else: band += f'<path d="M{x-25} {y} L{x} {y-50} L{x+25} {y}Z" fill="none" stroke="#3a1a08" stroke-width="7"/>'
    jx, jy = 760, 560
    drips = "".join(f'<path d="M{jx+dx} {jy-300} C{jx+dx-6} {jy-220} {jx+dx+6} {jy-160+ln} {jx+dx} {jy-120+ln} a14 14 0 1 1 1 0" fill="url(#hon)"/>'
                    for dx, ln in [(-150, 40), (-90, 140), (-20, 70), (60, 180), (130, 30)])
    body = f'''<rect width="{W}" height="{H}" filter="url(#sandst)"/>
<g opacity=".75">{band}</g>
<rect width="{W}" height="{H}" fill="url(#torch)"/>
<g transform="translate(150 140)"><rect x="-10" y="0" width="20" height="120" fill="#2a1206"/>
 <path d="M0 -70 C30 -30 26 0 0 10 C-26 0 -30 -30 0 -70Z" fill="#ffb020"/><path d="M0 -40 C14 -18 12 0 0 6 C-12 0 -14 -18 0 -40Z" fill="#fff4b0"/>
 <circle r="140" cy="-20" fill="#ffa030" opacity=".45" filter="url(#blur30)"/></g>
<rect x="0" y="870" width="{W}" height="{H-870}" fill="#1a0a04"/>
<circle cx="{jx}" cy="{jy}" r="420" fill="#ffb040" opacity=".22" filter="url(#blur60)"/>
<ellipse cx="{jx}" cy="{jy+330}" rx="300" ry="36" fill="#000" opacity=".6" filter="url(#glow8)"/>
<g filter="url(#jgrit)">
 <path d="M{jx-120} {jy-300} C{jx-130} {jy-250} {jx-300} {jy-200} {jx-300} {jy+20} C{jx-300} {jy+220} {jx-180} {jy+330} {jx} {jy+330}
  C{jx+180} {jy+330} {jx+300} {jy+220} {jx+300} {jy+20} C{jx+300} {jy-200} {jx+130} {jy-250} {jx+120} {jy-300}Z" fill="url(#jar)"/>
</g>
<ellipse cx="{jx}" cy="{jy-300}" rx="160" ry="34" fill="#5a2208"/>
<ellipse cx="{jx}" cy="{jy-300}" rx="128" ry="24" fill="url(#hon)"/>
{drips}
<path d="M{jx-250} {jy-40} C{jx-250} {jy-140} {jx-180} {jy-200} {jx-120} {jy-220}" stroke="#ffd09a" stroke-width="14" fill="none" opacity=".45" filter="url(#glow8)"/>
{''.join(f'<path d="M{jx-280+k*18} {jy+40+k*3} h{560-k*36}" stroke="#3a1206" stroke-width="5" opacity=".5"/>' for k in (0, 2))}
<g transform="translate({jx+150} {jy-420}) rotate(30)"><rect x="-8" y="0" width="16" height="200" rx="8" fill="#7a4a1a"/>
 {''.join(f'<ellipse cx="0" cy="{200+k*16}" rx="{30-k*2}" ry="7" fill="#c07a2a"/>' for k in range(4))}
 <path d="M0 260 C-6 300 6 330 0 360 a10 10 0 1 1 1 0" fill="url(#hon)"/></g>'''
    return scene_svg(sky, defs, body)


# ---------------- 4. SEA OTTERS: moonlit kelp sea, holding paws ----------------
def otter(x, y, s, flip=False):
    """Sea otter floating on its back, head at origin, body extending +x (flip mirrors)."""
    sx = -s if flip else s
    tail, _ = limb(330, 10, 8, 230, 54, 14, 10, 0)
    return f'''<g transform="translate({x} {y}) scale({sx} {s})">
<g filter="url(#ofur)">
 <path d="{tail}" fill="#3a2414"/>
 <ellipse cx="190" cy="10" rx="190" ry="86" fill="url(#obody)"/>
 <circle cx="0" cy="-14" r="80" fill="url(#ohead)"/>
</g>
<ellipse cx="130" cy="-30" rx="110" ry="44" fill="#d8bc96" opacity=".75"/>
<path d="M330 -40 C360 -110 400 -130 430 -120 C420 -90 400 -60 360 -30Z" fill="#2a180a"/>
<path d="M300 -50 C320 -120 350 -140 380 -134 C372 -100 356 -70 330 -40Z" fill="#3a2414"/>
<ellipse cx="150" cy="-56" rx="26" ry="18" fill="#3a2414"/><ellipse cx="190" cy="-50" rx="24" ry="17" fill="#3a2414"/>
<circle cx="-26" cy="-30" r="10" fill="#0a0604"/><circle cx="-23" cy="-33" r="3.5" fill="#fff"/>
<circle cx="24" cy="-38" r="10" fill="#0a0604"/><circle cx="27" cy="-41" r="3.5" fill="#fff"/>
<ellipse cx="-4" cy="4" rx="18" ry="12" fill="#1a0e08"/>
<path d="M-16 20 q12 10 24 0" stroke="#1a0e08" stroke-width="4" fill="none"/>
<path d="M-40 6 l-44 -8 M-40 14 l-44 6 M32 6 l44 -8 M32 14 l44 6" stroke="#f0e6d8" stroke-width="2.5" opacity=".8"/>
<circle cx="-56" cy="-78" r="17" fill="#6a4628"/><circle cx="56" cy="-86" r="17" fill="#6a4628"/></g>'''


def otters():
    defs = grit("ofur", "0.04", 31, 1.0, .5, "0.12 0.07 0.03") + '''
<linearGradient id="obody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a07850"/><stop offset=".6" stop-color="#6a4628"/><stop offset="1" stop-color="#2a180a"/></linearGradient>
<radialGradient id="ohead" cx="40%" cy="40%" r="70%"><stop offset="0" stop-color="#f4e6d0"/><stop offset=".6" stop-color="#cdb08a"/><stop offset="1" stop-color="#7a5a38"/></radialGradient>
<linearGradient id="osea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a7a"/><stop offset=".4" stop-color="#14194a"/><stop offset="1" stop-color="#04030e"/></linearGradient>
<filter id="owave" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.003 0.06" numOctaves="3" seed="19"/>
<feColorMatrix values="0 0 0 0 .75  0 0 0 0 .85  0 0 0 0 1  0 0 0 2.6 -1.4"/></filter>
<linearGradient id="kelp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a6a10"/><stop offset="1" stop-color="#1a3006"/></linearGradient>'''
    sky = '<stop offset="0" stop-color="#05031a"/><stop offset=".25" stop-color="#1a1050"/><stop offset=".33" stop-color="#3a2a7a"/>'
    kelp = ""
    for kx, ky, ang in [(40, 560, -10), (1080, 620, 200), (260, 900, -30), (1040, 860, 190), (560, 980, 10), (340, 640, -60)]:
        d, _ = limb(kx, ky, ang, 260, 34, 10, 40, 30, bulge=.6)
        kelp += f'<path d="{d}" fill="url(#kelp)" opacity=".9"/>'
    body = f'''<circle cx="560" cy="110" r="70" fill="#fff4d6"/><circle cx="560" cy="110" r="240" fill="#b0a0ff" opacity=".35" filter="url(#blur60)"/>
<rect x="0" y="230" width="{W}" height="{H-230}" fill="url(#osea)"/>
<rect x="0" y="230" width="{W}" height="{H-230}" filter="url(#owave)" opacity=".5"/>
<path d="M510 230 L610 230 L760 1100 L420 1100Z" fill="#fff4d6" opacity=".12" filter="url(#blur30)"/>
{kelp}
<circle cx="740" cy="360" r="380" fill="#8a7aff" opacity=".18" filter="url(#blur60)"/>
{otter(900, 250, .95, flip=True)}
<path d="M300 300 Q600 286 1080 300 L1080 322 Q600 306 300 322Z" fill="#9fb0ff" opacity=".35"/>
{otter(930, 440, .95, flip=True)}
<path d="M300 490 Q600 476 1080 490 L1080 512 Q600 496 300 512Z" fill="#9fb0ff" opacity=".35"/>
<path d="M770 214 C760 270 762 320 770 352" stroke="#5a3a20" stroke-width="28" stroke-linecap="round" fill="none"/>
<path d="M800 394 C792 370 786 352 784 330" stroke="#6a4628" stroke-width="28" stroke-linecap="round" fill="none"/>
<ellipse cx="777" cy="345" rx="32" ry="26" fill="#3a2414"/>
<circle cx="777" cy="345" r="80" fill="{Y}" opacity=".3" filter="url(#blur30)"/>'''
    return scene_svg(sky, defs, body, stars=140, seed=81)


# ---------------- 5. KOALA: eucalyptus sunrise + giant fingerprint ----------------
def koala():
    defs = grit("kgrit", "0.05", 41, 1.0, .5, "0.2 0.2 0.25") + grit("bark", "0.01 0.08", 6, 1.4, .8, "0.15 0.1 0.08") + '''
<radialGradient id="kfur" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#e6e6ea"/><stop offset=".55" stop-color="#a6a6b0"/><stop offset="1" stop-color="#4a4a56"/></radialGradient>
<linearGradient id="trunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8dcc8"/><stop offset=".5" stop-color="#b8a690"/><stop offset="1" stop-color="#5a4a3a"/></linearGradient>
<linearGradient id="euc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6aa080"/><stop offset="1" stop-color="#1a3a2a"/></linearGradient>'''
    sky = '<stop offset="0" stop-color="#1a0a40"/><stop offset=".35" stop-color="#6a2a7a"/><stop offset=".6" stop-color="#f0703a"/><stop offset=".72" stop-color="#ffd070"/>'
    # giant fingerprint whorl (behind)
    fp = ""
    for k in range(1, 15):
        rx, ry = 22 * k, 28 * k
        gap = (k * 37) % 360
        circ = 2 * math.pi * math.sqrt((rx * rx + ry * ry) / 2)
        fp += f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="none" stroke="{Y}" stroke-width="7" stroke-dasharray="{circ*.82:.0f} {circ*.18:.0f}" stroke-dashoffset="{gap}" stroke-linecap="round"/>'
    leaves = ""
    for lx, ly, ang, ln in [(-40, 160, -20, 300), (60, 60, 10, 260), (1120, 120, 200, 320), (1080, 300, 170, 280), (-30, 420, -40, 260)]:
        d, _ = limb(lx, ly, ang, ln, 20, 4, 30, 0, bulge=2.2)
        leaves += f'<path d="{d}" fill="url(#euc)" opacity=".95"/>'
    kx, ky = 700, 430
    body = f'''<circle cx="540" cy="900" r="300" fill="#ffe0a0" opacity=".9" filter="url(#blur30)"/>
<circle cx="540" cy="900" r="560" fill="#ff8a40" opacity=".35" filter="url(#blur60)"/>
<g transform="translate(300 470) rotate(-14)" opacity=".28" filter="url(#glow8)">{fp}</g>
<g transform="translate(300 470) rotate(-14)" opacity=".35">{fp}</g>
<path d="M0 980 Q300 900 620 950 T1080 930 L1080 1350 L0 1350Z" fill="#1a0a14"/>
<g filter="url(#bark)"><path d="M820 -40 C800 300 760 700 720 1400 L1000 1400 C990 700 1000 300 1020 -40Z" fill="url(#trunk)"/></g>
{leaves}
<circle cx="{kx}" cy="{ky+60}" r="330" fill="#ffd0a0" opacity=".2" filter="url(#blur60)"/>
<g filter="url(#kgrit)">
 <ellipse cx="{kx+60}" cy="{ky+260}" rx="200" ry="250" fill="url(#kfur)"/>
 <circle cx="{kx-150}" cy="{ky-110}" r="110" fill="url(#kfur)"/><circle cx="{kx+150}" cy="{ky-110}" r="110" fill="url(#kfur)"/>
 <ellipse cx="{kx}" cy="{ky+10}" rx="180" ry="160" fill="url(#kfur)"/>
</g>
<circle cx="{kx-150}" cy="{ky-110}" r="62" fill="#f4eef0"/><circle cx="{kx+150}" cy="{ky-110}" r="62" fill="#f4eef0"/>
<circle cx="{kx-150}" cy="{ky-110}" r="38" fill="#c0b6c0"/><circle cx="{kx+150}" cy="{ky-110}" r="38" fill="#c0b6c0"/>
<path d="M{kx-40} {ky-10} C{kx-56} {ky+70} {kx-40} {ky+120} {kx} {ky+124} C{kx+40} {ky+120} {kx+56} {ky+70} {kx+40} {ky-10} C{kx+20} {ky-30} {kx-20} {ky-30} {kx-40} {ky-10}Z" fill="#1a1418"/>
<ellipse cx="{kx-14}" cy="{ky+20}" rx="10" ry="22" fill="#fff" opacity=".25"/>
<circle cx="{kx-90}" cy="{ky-20}" r="13" fill="#0a0608"/><circle cx="{kx-87}" cy="{ky-23}" r="4" fill="#fff"/>
<circle cx="{kx+90}" cy="{ky-20}" r="13" fill="#0a0608"/><circle cx="{kx+93}" cy="{ky-23}" r="4" fill="#fff"/>
<path d="M{kx-170} {ky+200} C{kx-60} {ky+180} {kx+120} {ky+180} {kx+220} {ky+170}" stroke="#8a8a96" stroke-width="70" stroke-linecap="round" fill="none" filter="url(#kgrit)"/>
{''.join(f'<path d="M{kx+225+k*4} {ky+148+k*18} l26 6" stroke="#1a1418" stroke-width="6" stroke-linecap="round"/>' for k in range(3))}
<path d="M{kx-120} {ky-60} C{kx-60} {ky-120} {kx+40} {ky-130} {kx+120} {ky-90}" stroke="#fff" stroke-width="8" fill="none" opacity=".35" filter="url(#glow8)"/>'''
    return scene_svg(sky, defs, body, stars=40, seed=91)


QS = [
    (shark, "Shark<br>skeleton", "How many bones does a <b style='color:#ECDC05'>shark</b> have?", ["0", "206", "Over 300", "~1,000"], 0, "ZERO! It's all cartilage 🦈"),
    (wombat, "Weird<br>poop", "Which animal poops in near-perfect <b style='color:#ECDC05'>CUBES</b>?", ["Panda", "Wombat", "Sloth", "Kangaroo"], 1, "The WOMBAT 💩 Cubes!"),
    (honey, "Tomb<br>snack", "Which food was found <b style='color:#ECDC05'>unspoiled</b> in ancient Egyptian tombs?", ["Bread", "Honey", "Dates", "Cheese"], 1, "HONEY 🍯 1000s of yrs old"),
    (otters, "Otter<br>naps", "What do sea otters often do while <b style='color:#ECDC05'>sleeping</b>?", ["Hold hands", "Sing", "Sleepwalk", "Sink"], 0, "HOLD HANDS 🤝 No drifting"),
    (koala, "Crime<br>scene?", "Whose <b style='color:#ECDC05'>fingerprints</b> are almost identical to humans'?", ["Dog", "Koala", "Panda", "Sloth"], 1, "The KOALA 🐨 For real"),
]


def build():
    bgs = {f.__name__: f() for f, *_ in QS}
    slides = {}
    slides["1"] = page(1, bgs["shark"], f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,1,10,0) 40%,rgba(4,1,10,.6) 100%)"></div>
<div style="position:absolute;left:60px;right:60px;top:690px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">answers</span><br>
 <span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">that sound</span><br>
 <span style="font-size:124px;color:{Y};text-shadow:6px 6px 0 {P};">fake</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">Can you get <span style="color:{Y}">5/5?</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">WAIT FOR #5</div>""")
    for k, (f, title, q, opts, c, rv) in enumerate(QS):
        i = k + 2
        slides[f"{i}"] = qpage(i, bgs[f.__name__], k + 1, title, q, opts, c, None)
        slides[f"{i}b"] = qpage(i, bgs[f.__name__], k + 1, title, q, opts, c, rv)
    slides["7"] = page(7, bgs["koala"], f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.6)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know animals 👀</div>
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
