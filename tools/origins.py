"""Fact Attack — everyday-object name origins Reel (Thursday pillar).
Scenes: card-table sandwich, Genoa harbour with denim sails, ketchup fish-sauce jar port,
Bikini Atoll palms + distant test cloud, Viking longship + glowing rune stone.
Run: REEL=1 python3 origins.py  -> /home/claude/fa/reel_origins_{1..7}.png"""
import asyncio, random, math, os
os.environ["REEL"] = "1"
from render2 import CSS, page, starfield, COMMON_DEFS, P, O, Y, W, H
from playwright.async_api import async_playwright


def earth_scene(seed, sky, defs, body, stars=True, star_n=120):
    st = starfield(seed, star_n) if stars else ""
    return f'''<svg class="abs" style="top:0;left:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{COMMON_DEFS}<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{sky}</linearGradient>{defs}</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<g opacity=".8">{st}</g>
{body}
<rect y="{H*0.5:.0f}" width="{W}" height="{H*0.5:.0f}" fill="url(#fadeB)"/>
<rect width="{W}" height="{H}" fill="url(#vign)"/></svg>'''


def tex(id_, freq, seed, matrix, oct=4):
    return f'''<filter id="{id_}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{oct}" seed="{seed}"/>
<feColorMatrix values="{matrix}"/></filter>'''


DUSK = '<stop offset="0" stop-color="#14062e"/><stop offset=".35" stop-color="#5a1468"/><stop offset=".55" stop-color="#e0502a"/><stop offset=".62" stop-color="#ffb040"/><stop offset=".64" stop-color="#3a1020"/>'
DAWN = '<stop offset="0" stop-color="#0d0524"/><stop offset=".35" stop-color="#3a1260"/><stop offset=".52" stop-color="#c04a5a"/><stop offset=".6" stop-color="#f6a050"/>'
NIGHT = '<stop offset="0" stop-color="#05010f"/><stop offset=".5" stop-color="#1a0638"/><stop offset=".62" stop-color="#3a0a3a"/>'
ARCTIC = '<stop offset="0" stop-color="#020814"/><stop offset=".5" stop-color="#0b1f3a"/><stop offset=".62" stop-color="#2a4a6a"/>'
INDOOR = '<stop offset="0" stop-color="#12040a"/><stop offset=".5" stop-color="#2a0c10"/><stop offset="1" stop-color="#140408"/>'


# ---------- 1. SANDWICH: candlelit 1700s card table, giant sandwich ----------
def sandwich():
    defs = tex("wall", "0.004 0.02", 5, "0 0 0 0 0.52  0 0 0 0 0.07  0 0 0 0 0.84  0 0 0 1.2 -0.55") + \
        tex("felt", "0.02 0.05", 8, "0 0 0 0.2 0.05  0 0 0 0.35 0.22  0 0 0 0.2 0.1  0 0 0 0 1") + \
        tex("crust", "0.03", 4, "0 0 0 0.45 0.6  0 0 0 0.35 0.33  0 0 0 0.2 0.08  0 0 0 0 1", 3) + \
        tex("meat", "0.05 0.02", 2, "0 0 0 0.35 0.55  0 0 0 0.25 0.2  0 0 0 0.2 0.18  0 0 0 0 1", 3) + \
        '''<radialGradient id="candle"><stop offset="0" stop-color="#ffd27a" stop-opacity=".9"/><stop offset=".4" stop-color="#ff7a1a" stop-opacity=".35"/><stop offset="1" stop-color="#ff5a00" stop-opacity="0"/></radialGradient>
<linearGradient id="breadsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
<linearGradient id="sideL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset=".4" stop-color="#000" stop-opacity="0"/></linearGradient>'''
    bread_top = "M-360 -40 C-360 -170 -220 -230 0 -230 C220 -230 360 -170 360 -40 L360 0 L-360 0 Z"
    lettuce = "M-380 10 " + " ".join(f"Q{-380+i*38+19} {40 if i%2 else -10} {-380+(i+1)*38} 15" for i in range(20)) + " L380 45 L-380 45 Z"
    cheese = "M-370 60 L370 60 L370 85 " + " ".join(f"L{340-i*70} {85 + (60 if i%2==0 else 0)} L{310-i*70} 85" for i in range(10)) + " L-370 85 Z"
    sw = f'''<g transform="translate(760 500) rotate(-8)">
<ellipse cx="0" cy="250" rx="420" ry="40" fill="#000" opacity=".55" filter="url(#blur30)"/>
<rect x="-360" y="150" width="720" height="90" rx="30" fill="#c98a3a"/><rect x="-360" y="150" width="720" height="90" rx="30" filter="url(#crust)" opacity=".8"/>
<rect x="-360" y="150" width="720" height="90" rx="30" fill="url(#breadsh)"/>
<rect x="-375" y="95" width="750" height="62" rx="18" fill="#a8413a"/><rect x="-375" y="95" width="750" height="62" rx="18" filter="url(#meat)" opacity=".8"/>
{"".join(f'<ellipse cx="{-300+i*120}" cy="92" rx="62" ry="18" fill="#e0322a" stroke="#ff8a6a" stroke-width="4"/>' for i in range(6))}
<path d="{cheese}" fill="{Y}" opacity=".95"/>
<path d="{lettuce}" fill="#4fbf3a" stroke="#2a7a1e" stroke-width="4"/>
<path d="{bread_top}" fill="#d9963f"/><path d="{bread_top}" filter="url(#crust)" opacity=".85"/><path d="{bread_top}" fill="url(#breadsh)"/>
<rect x="-360" y="-240" width="720" height="250" fill="url(#sideL)" opacity=".7"/>
{"".join(f'<ellipse cx="{-200+i*85}" cy="{-150 + (i%2)*25}" rx="9" ry="5" fill="#fff3c8" opacity=".85"/>' for i in range(6))}
</g>'''

    def card(x, y, r, s, sym, col):
        return f'''<g transform="translate({x} {y}) rotate({r}) scale({s} {s*0.62})"><rect x="-70" y="-100" width="140" height="200" rx="12" fill="#f4ecd8" stroke="#2a1a10" stroke-width="3"/>
<text x="-48" y="-55" font-family="serif" font-weight="700" font-size="44" fill="{col}">{sym}</text><text x="0" y="40" text-anchor="middle" font-family="serif" font-size="110" fill="{col}">{sym[-1]}</text></g>'''
    body = f'''
<rect width="{W}" height="{H}" filter="url(#wall)" opacity=".5"/>
<circle cx="190" cy="300" r="520" fill="url(#candle)"/>
<rect x="160" y="280" width="60" height="230" rx="6" fill="#efe4c4"/><rect x="160" y="280" width="18" height="230" fill="#fff" opacity=".4"/>
<path d="M190 280 C170 240 182 200 190 170 C198 200 212 240 190 280Z" fill="#ffcc4a" filter="url(#glow8)"/><path d="M190 278 C180 255 186 232 190 214 C195 232 200 255 190 278Z" fill="#fff"/>
<path d="M0 640 L1080 610 L1080 1350 L0 1350 Z" fill="#1a3a22"/><path d="M0 640 L1080 610 L1080 1350 L0 1350 Z" filter="url(#felt)" opacity=".9"/>
<path d="M0 640 L1080 610" stroke="#6a3a1a" stroke-width="22"/><path d="M0 632 L1080 602" stroke="#e0a060" stroke-width="3" opacity=".6"/>
<ellipse cx="260" cy="660" rx="360" ry="70" fill="#ffb050" opacity=".25" filter="url(#blur30)"/>
{card(130, 760, -18, 1.1, "A♠", "#111")}{card(300, 790, 12, 1.1, "K♥", "#c0141a")}{card(80, 930, 25, 1.2, "Q♦", "#c0141a")}
{"".join(f'<ellipse cx="{430+i*6}" cy="{720-i*9}" rx="44" ry="14" fill="#e8b830" stroke="#8a5a10" stroke-width="3"/>' for i in range(7))}
{sw}'''
    return earth_scene(21, INDOOR, defs, body, stars=False)


# ---------- 2. JEANS: Genoa harbour at dusk, ship with denim sails ----------
def jeans():
    defs = tex("sea2", "0.002 0.05", 4, "0 0 0 0 0.95  0 0 0 0 0.6  0 0 0 0 0.4  0 0 0 2.2 -1.2", 3) + \
        tex("fade", "0.012", 6, "0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.6 -0.75", 4) + \
        '''<pattern id="twill" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="9" height="9" fill="#2f5aa8"/><rect width="4" height="9" fill="#1b3670"/></pattern>
<linearGradient id="seaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a2040"/><stop offset=".3" stop-color="#2a0a30"/><stop offset="1" stop-color="#05010a"/></linearGradient>
<linearGradient id="sailsh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>
<radialGradient id="sunG"><stop offset="0" stop-color="#fff1b0"/><stop offset=".3" stop-color="#ffb040" stop-opacity=".8"/><stop offset="1" stop-color="#ff5020" stop-opacity="0"/></radialGradient>'''
    hx = 0
    houses = ""
    random.seed(3)
    while hx < 560:
        w = random.randint(34, 70); h = random.randint(60, 160); y = 820 - h - (560 - hx) * 0.35
        houses += f'<rect x="{hx}" y="{y:.0f}" width="{w}" height="{h+300}" fill="#1e0a1c"/>'
        for wy in range(int(y) + 18, int(y) + h - 10, 34):
            if random.random() < .5: houses += f'<rect x="{hx+10}" y="{wy}" width="9" height="13" fill="#ffc060" opacity=".85"/>'
        hx += w + 4

    def sail(d):
        return f'<path d="{d}" fill="url(#twill)"/><path d="{d}" filter="url(#fade)" opacity=".28"/><path d="{d}" fill="url(#sailsh)"/><path d="{d}" fill="none" stroke="#e89a2a" stroke-width="5" stroke-dasharray="14 9"/>'
    ship = f'''<g transform="translate(560 140)">
<line x1="250" y1="0" x2="250" y2="700" stroke="#2a1208" stroke-width="16"/><line x1="520" y1="60" x2="520" y2="700" stroke="#2a1208" stroke-width="14"/>
{sail("M120 60 Q250 40 380 60 Q410 190 380 300 Q250 280 120 300 Q90 190 120 60Z")}
{sail("M100 330 Q250 305 400 330 Q440 470 400 600 Q250 575 100 600 Q60 470 100 330Z")}
{sail("M420 110 Q520 95 620 110 Q645 230 620 330 Q520 315 420 330 Q395 230 420 110Z")}
{sail("M400 360 Q520 340 640 360 Q670 480 640 590 Q520 570 400 590 Q375 480 400 360Z")}
<path d="M-40 640 L700 640 L640 760 L20 760 Z" fill="#3a1a0c"/><path d="M-40 640 L700 640 L690 665 L-30 665Z" fill="#8a4a1a"/>
{"".join(f'<circle cx="{60+i*80}" cy="700" r="12" fill="#120604"/>' for i in range(8))}
<path d="M250 0 L250 -40 L300 -25 L250 -10" fill="{O}"/></g>'''
    body = f'''
<circle cx="380" cy="770" r="260" fill="url(#sunG)"/>
{houses}
<g transform="translate(440 450)"><rect x="-16" y="0" width="32" height="370" fill="#170814"/><rect x="-26" y="-60" width="52" height="66" fill="#170814"/><rect x="-18" y="-50" width="36" height="34" fill="#fff3b0" filter="url(#glow8)"/>
<polygon points="0,-34 -700,-180 -700,60" fill="#fff3b0" opacity=".12"/></g>
<rect x="0" y="820" width="{W}" height="{H-820}" fill="url(#seaG)"/><rect x="0" y="820" width="{W}" height="{H-820}" filter="url(#sea2)" opacity=".45"/>
<rect x="300" y="822" width="160" height="300" fill="#ffb040" opacity=".25" filter="url(#blur30)"/>
{ship}'''
    return earth_scene(22, DUSK, defs, body, star_n=60)


# ---------- 3. KETCHUP: lantern-lit port, giant fish-sauce jar ----------
FISH = "M0 0 C40 -38 120 -42 170 -8 L215 -40 L205 0 L215 40 L170 8 C120 42 40 38 0 0Z"
def ketchup():
    defs = tex("clay", "0.012 0.04", 11, "0 0 0 0.35 0.42  0 0 0 0.25 0.2  0 0 0 0.2 0.1  0 0 0 0 1", 4) + \
        tex("sea3", "0.002 0.05", 9, "0 0 0 0 0.9  0 0 0 0 0.3  0 0 0 0 0.3  0 0 0 2.2 -1.2", 3) + \
        '''<radialGradient id="jarsh" cx="32%" cy="35%" r="75%"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".45"/><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>
<radialGradient id="lant"><stop offset="0" stop-color="#ffcf6a"/><stop offset=".5" stop-color="#ff3a1a"/><stop offset="1" stop-color="#8a0a0a"/></radialGradient>
<linearGradient id="fishG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a7a9a"/><stop offset=".5" stop-color="#dfe8f0"/><stop offset="1" stop-color="#8aa0b8"/></linearGradient>
<linearGradient id="sauce" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c0141a"/><stop offset="1" stop-color="#5a0608"/></linearGradient>
<linearGradient id="sea3G" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0a2a"/><stop offset="1" stop-color="#05010a"/></linearGradient>
<clipPath id="jarc"><path d="M560 380 C560 340 600 320 640 320 L900 320 C940 320 980 340 980 380 C1180 470 1220 760 1120 1000 L1100 1350 L420 1350 L440 1000 C340 760 380 470 560 380Z"/></clipPath>'''
    jar = "M560 380 C560 340 600 320 640 320 L900 320 C940 320 980 340 980 380 C1180 470 1220 760 1120 1000 L1100 1350 L420 1350 L440 1000 C340 760 380 470 560 380Z"
    lanterns = ""
    for i, x in enumerate(range(-20, 1120, 150)):
        y = 120 + 45 * math.sin(i * 0.9) + 40
        lanterns += f'<circle cx="{x}" cy="{y+40:.0f}" r="70" fill="#ff3a1a" opacity=".35" filter="url(#blur30)"/><ellipse cx="{x}" cy="{y+40:.0f}" rx="38" ry="46" fill="url(#lant)"/><rect x="{x-16}" y="{y-10:.0f}" width="32" height="10" fill="#2a0a06"/><rect x="{x-16}" y="{y+82:.0f}" width="32" height="8" fill="#2a0a06"/>'
    rope = "M-40 140 " + " ".join(f"Q{-40+i*150+75} {200 + 45*math.sin(i*0.9)} {-40+(i+1)*150} {150 + 45*math.sin((i+1)*0.9)}" for i in range(8))
    body = f'''
<path d="M0 760 L80 700 L140 730 L230 660 L330 720 L1080 700 L1080 800 L0 800Z" fill="#14061a"/>
<g transform="translate(60 600) scale(.9)" fill="#100410"><path d="M0 150 L360 150 L320 200 L30 200Z"/><path d="M120 150 L120 -40 L240 -30 L250 150Z" opacity=".9"/>
{"".join(f'<line x1="120" y1="{-30+k*36}" x2="246" y2="{-22+k*36}" stroke="#3a1a2a" stroke-width="4"/>' for k in range(5))}</g>
<rect x="0" y="790" width="{W}" height="{H-790}" fill="url(#sea3G)"/><rect x="0" y="790" width="{W}" height="{H-790}" filter="url(#sea3)" opacity=".5"/>
<path d="{rope}" fill="none" stroke="#2a0a06" stroke-width="4"/>{lanterns}
<path d="{jar}" fill="#8a4a22"/><g clip-path="url(#jarc)"><rect x="300" y="300" width="900" height="1100" filter="url(#clay)" opacity=".85"/>
<path d="M300 520 Q760 470 1200 520" stroke="#2a1006" stroke-width="16" fill="none" opacity=".6"/><path d="M300 560 Q760 510 1200 560" stroke="#e0a060" stroke-width="4" fill="none" opacity=".4"/></g>
<path d="{jar}" fill="url(#jarsh)"/>
<ellipse cx="770" cy="330" rx="240" ry="40" fill="#2a0a06"/><ellipse cx="770" cy="335" rx="215" ry="30" fill="url(#sauce)"/>
<path d="M600 345 C590 420 610 470 598 520 C592 545 625 545 620 520 C612 470 640 420 630 350Z" fill="#a80e14"/>
<path d="M880 350 C890 430 870 520 884 600 C890 630 920 625 912 596 C900 520 915 430 905 350Z" fill="#a80e14"/>
<g transform="translate(660 240) rotate(-58)"><path d="{FISH}" fill="url(#fishG)" stroke="#2a3a4a" stroke-width="4"/><circle cx="35" cy="-6" r="7" fill="#111"/></g>
<g transform="translate(860 270) rotate(-118) scale(1 -1)"><path d="{FISH}" fill="url(#fishG)" stroke="#2a3a4a" stroke-width="4"/><circle cx="35" cy="-6" r="7" fill="#111"/></g>
{"".join(f'<circle cx="{700+i*35}" cy="{200-i*22}" r="{6+i%3*3}" fill="#c0141a" opacity=".9"/>' for i in range(4))}'''
    return earth_scene(23, NIGHT, defs, body, star_n=70)


# ---------- 4. BIKINI: atoll palms, distant test cloud on the horizon ----------
def bikini():
    defs = tex("cloud", "0.012", 14, "0 0 0 0.5 0.75  0 0 0 0.45 0.5  0 0 0 0.35 0.35  0 0 0 0 1", 5) + \
        tex("lag", "0.002 0.04", 7, "0 0 0 0 0.6  0 0 0 0 1  0 0 0 0 0.95  0 0 0 2.0 -1.1", 3) + \
        '''<filter id="puff" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="70"/></filter>
<linearGradient id="lagG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1ab0b0"/><stop offset=".35" stop-color="#0a5a7a"/><stop offset="1" stop-color="#05101a"/></linearGradient>
<radialGradient id="blast"><stop offset="0" stop-color="#fff6d0"/><stop offset=".3" stop-color="#ffb040" stop-opacity=".8"/><stop offset="1" stop-color="#ff4020" stop-opacity="0"/></radialGradient>
<linearGradient id="capsh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0b0" stop-opacity=".5"/><stop offset="1" stop-color="#3a0a20" stop-opacity=".7"/></linearGradient>
<clipPath id="cloudc"><path d="M610 760 C600 600 590 520 640 470 C500 470 430 400 470 330 C500 250 600 210 700 230 C760 170 880 180 920 250 C1020 250 1070 330 1030 400 C1010 460 930 480 820 470 C860 520 850 610 840 760Z"/></clipPath>'''
    cl = "M610 760 C600 600 590 520 640 470 C500 470 430 400 470 330 C500 250 600 210 700 230 C760 170 880 180 920 250 C1020 250 1070 330 1030 400 C1010 460 930 480 820 470 C860 520 850 610 840 760Z"

    def palm(x, y, s, flip=1):
        fr = "".join(f'<path d="M0 0 C{60*math.cos(a)} {60*math.sin(a)-40} {200*math.cos(a)} {200*math.sin(a)-30} {300*math.cos(a)} {300*math.sin(a)+60}" stroke="#06140e" stroke-width="34" fill="none" stroke-linecap="round"/>'
                     for a in [-2.9, -2.4, -1.9, -1.2, -0.7, -0.2, 0.3])
        return f'''<g transform="translate({x} {y}) scale({flip*s} {s})"><path d="M0 0 C30 200 -20 420 40 700 L90 700 C40 420 80 200 30 0Z" fill="#0a1a12"/>
{"".join(f'<path d="M{8+k*0.6} {40+k*60} q20 10 40 0" stroke="#1e3a28" stroke-width="5" fill="none"/>' for k in range(11))}{fr}
<circle cx="10" cy="20" r="18" fill="#1a2a10"/><circle cx="36" cy="14" r="16" fill="#1a2a10"/></g>'''
    body = f'''
<circle cx="730" cy="700" r="420" fill="url(#blast)" opacity=".8"/>
<g filter="url(#puff)"><path d="{cl}" fill="#e8a060"/><g clip-path="url(#cloudc)"><rect x="400" y="150" width="700" height="650" filter="url(#cloud)" opacity=".7"/></g><path d="{cl}" fill="url(#capsh)"/></g>
<ellipse cx="725" cy="760" rx="380" ry="40" fill="#ffd090" opacity=".55" filter="url(#blur30)"/>
<ellipse cx="725" cy="745" rx="460" ry="60" fill="none" stroke="#fff0c0" stroke-width="5" opacity=".5" filter="url(#glow8)"/>
<rect x="0" y="770" width="{W}" height="{H-770}" fill="url(#lagG)"/><rect x="0" y="770" width="{W}" height="{H-770}" filter="url(#lag)" opacity=".35"/>
<rect x="560" y="772" width="330" height="260" fill="#ffc070" opacity=".3" filter="url(#blur30)"/>
<path d="M-20 900 Q200 850 470 905 Q300 960 -20 960Z" fill="#e8c890"/><path d="M-20 900 Q200 850 470 905" stroke="#fff" stroke-width="5" opacity=".7" fill="none"/>
{palm(170, 300, 1.05)}{palm(330, 470, .62, -1)}{palm(1050, 520, .55, -1)}'''
    return earth_scene(24, DAWN, defs, body, star_n=50)


# ---------- 5. BLUETOOTH: Viking longship + rune stone with glowing H and B runes ----------
HAGALL = "M-14 -150 L14 -150 L14 -38 L80 -104 L100 -84 L34 -18 L34 18 L100 84 L80 104 L14 38 L14 150 L-14 150 L-14 38 L-80 104 L-100 84 L-34 18 L-34 -18 L-100 -84 L-80 -104 L-14 -38 Z"
BJARKAN = "M-50 -150 L-22 -150 L70 -78 L4 0 L70 78 L-22 150 L-50 150 Z M-22 -110 L-22 -12 L34 -76 Z M-22 12 L-22 110 L34 76 Z"
def viking():
    defs = tex("stone", "0.01 0.02", 17, "0 0 0 0.35 0.3  0 0 0 0.35 0.32  0 0 0 0.35 0.38  0 0 0 0 1", 5) + \
        tex("snow2", "0.01 0.04", 6, "0 0 0 0.25 0.6  0 0 0 0.25 0.68  0 0 0 0.25 0.8  0 0 0 0 1") + \
        tex("fj", "0.002 0.05", 3, "0 0 0 0 0.6  0 0 0 0 0.85  0 0 0 0 1  0 0 0 2.2 -1.2", 3) + \
        '''<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3dffb0" stop-opacity="0"/><stop offset=".35" stop-color="#3dffb0" stop-opacity=".55"/><stop offset=".7" stop-color="#4aa8ff" stop-opacity=".55"/><stop offset="1" stop-color="#a060ff" stop-opacity="0"/></linearGradient>
<radialGradient id="stsh" cx="30%" cy="25%" r="85%"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<linearGradient id="fjG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16345a"/><stop offset="1" stop-color="#03060e"/></linearGradient>
<filter id="runeglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<clipPath id="stonec"><path d="M600 260 C640 170 760 130 880 150 C1000 160 1100 220 1120 300 L1120 1000 L560 1000 C540 760 560 420 600 260Z"/></clipPath>'''
    stone = "M600 260 C640 170 760 130 880 150 C1000 160 1100 220 1120 300 L1120 1000 L560 1000 C540 760 560 420 600 260Z"
    runes = f'<g transform="translate(900 330) scale(.85)"><path d="{HAGALL}"/></g><g transform="translate(905 650) scale(.85)"><path d="{BJARKAN}" fill-rule="evenodd"/></g>'
    shield = lambda x, c: f'<circle cx="{x}" cy="0" r="22" fill="{c}" stroke="#2a1a0a" stroke-width="4"/><circle cx="{x}" cy="0" r="6" fill="#ddd"/>'
    ship = f'''<g transform="translate(70 735) scale(.5)">
<line x1="250" y1="-330" x2="250" y2="60" stroke="#1a0c06" stroke-width="12"/>
<path d="M120 -300 L380 -300 L400 -40 L100 -40Z" fill="#b8202a"/>{"".join(f'<rect x="{150+k*60}" y="-300" width="28" height="260" fill="#f0e6d0" opacity=".9" transform="skewX(0)"/>' for k in range(4))}
<path d="M120 -300 L380 -300 L400 -40 L100 -40Z" fill="none" stroke="#2a0a0a" stroke-width="5"/>
<path d="M-30 30 C60 110 420 110 510 30 L540 -60 C560 -110 600 -120 610 -90 C590 -80 575 -50 560 -10 L520 40 C420 130 60 130 -20 50Z" fill="#2a1408"/>
<path d="M-30 30 C-40 -20 -60 -50 -40 -90 C-20 -120 20 -110 10 -80 C-10 -70 -20 -30 -10 20Z" fill="#2a1408"/>
<g transform="translate(0 52)">{"".join(shield(40+k*58, ["#c0302a", Y, "#2a6ad0"][k%3]) for k in range(8))}</g></g>'''
    body = f'''
<path d="M-50 220 C200 90 420 330 650 190 S1000 130 1150 230 L1150 380 C900 270 700 480 420 350 S100 350 -50 430 Z" fill="url(#aur)" filter="url(#blur30)"/>
<path d="M-50 330 C250 260 500 430 760 320 S1050 290 1150 360 L1150 420 C900 380 650 510 420 430 S100 430 -50 470 Z" fill="url(#aur)" opacity=".6" filter="url(#blur30)"/>
<path d="M0 720 L140 560 L260 650 L420 520 L560 690 L680 610 L1080 700 L1080 800 L0 800Z" fill="#1a2a44"/>
<path d="M140 560 L200 630 L170 625 L130 600Z M420 520 L480 590 L440 585 L400 560Z" fill="#cfd9e6" opacity=".8"/>
<rect x="0" y="760" width="{W}" height="{H-760}" fill="url(#fjG)"/><rect x="0" y="760" width="{W}" height="{H-760}" filter="url(#fj)" opacity=".35"/>
{ship}
<ellipse cx="840" cy="990" rx="360" ry="50" fill="#000" opacity=".6" filter="url(#blur30)"/>
<path d="{stone}" fill="#6a6e78"/><g clip-path="url(#stonec)"><rect x="540" y="120" width="600" height="900" filter="url(#stone)" opacity=".9"/>
<path d="M620 300 Q760 240 900 290" stroke="#2a2a30" stroke-width="5" fill="none" opacity=".6"/></g><path d="{stone}" fill="url(#stsh)"/>
<g fill="#4aa8ff" filter="url(#runeglow)" opacity=".95">{runes}</g>
<g fill="#0a1a30" transform="translate(3 4)">{runes}</g>
<g fill="#bfe6ff">{runes}</g>
<path d="M-20 1000 Q540 940 1120 985 L1120 1350 L-20 1350Z" fill="#2a3850"/><path d="M-20 1000 Q540 940 1120 985 L1120 1350 L-20 1350Z" filter="url(#snow2)" opacity=".3"/><path d="M-20 1000 Q540 940 1120 985" stroke="#cfe0f0" stroke-width="4" fill="none" opacity=".5"/>'''
    return earth_scene(25, ARCTIC, defs, body, star_n=140)


def fact(i, n, title, body, bg, num_top=230, title_top=520):
    return page(i, bg, f'<div class="num" style="top:{num_top}px">{n}.</div><div class="title" style="top:{title_top}px">{title}</div><div class="card">{body}</div>')


V = viking()
slides = [
page(1, V, f"""<div style="position:absolute;left:60px;right:60px;top:760px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">Name</span><br>
 <span style="font-size:124px;color:#fff;text-shadow:6px 6px 0 {P};">origins that</span><br>
 <span style="font-size:96px;color:{Y};text-shadow:6px 6px 0 {P};">sound made up</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">...but they're <span style="color:{Y}">100% real</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">WAIT FOR #5</div>"""),
fact(2, 1, "Sandwich", "Named after a real guy: <b>John Montagu, the 4th Earl of Sandwich</b> (1700s).<br>Legend says he wanted meat between bread so he <b>never had to leave his card game</b>.", sandwich(), num_top=200, title_top=450),
fact(3, 2, "Jeans", "<b>“Jean”</b> comes from <b>Genoa</b>, Italy (Gênes in French).<br><b>“Denim”</b> = <b>serge de Nîmes</b>, fabric from Nîmes, France.<span class='big'>2 CITIES, 1 PAIR</span>", jeans(), num_top=200, title_top=450),
fact(4, 3, "Ketchup", "The word likely comes from Hokkien Chinese <b>“kê-tsiap”</b>, which was a<span class='big'>FISH SAUCE</span>Tomato ketchup only showed up in the <b>1800s</b>.", ketchup(), num_top=200, title_top=450),
fact(5, 4, "Bikini", "Named after <b>Bikini Atoll</b> in the Pacific, where the US had just started <b>atomic bomb tests</b>. It launched in Paris days later, <b>July 1946</b>.<span class='big'>NAMED AFTER A BOMB SITE</span>", bikini(), num_top=180, title_top=420),
fact(6, 5, "Bluetooth", "Named after <b>Harald “Bluetooth”</b>, a 10th-century Viking king who united Denmark and Norway.<br>The logo?<span class='big'>HIS INITIALS IN RUNES</span>", V, num_top=180, title_top=420),
page(7, sandwich(), f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.55)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know English 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};">Comment your number below 👇</div></div>"""),
]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/fa/reel_origins_{i}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
