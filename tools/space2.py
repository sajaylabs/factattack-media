"""Fact Attack — science & space Reel #2 (Friday pillar, 2026-12-04).
Scenes: ISS over a sunrise Earth limb, Olympus Mons vs tiny Everest on Mars, every planet lined up
between Earth and Moon, EVA astronaut helmet with 'smell' trails, diamond rain on Neptune.
Run: REEL=1 python3 space2.py  -> /home/claude/fa/reel_space2_{1..7}.png"""
import asyncio, random, math, os
os.environ["REEL"] = "1"
from render2 import CSS, page, scene, planet_tex, shade, P, O, Y, W, H
from playwright.async_api import async_playwright

EARTH_DEFS = '''<radialGradient id="ocean" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#3fa0ff"/><stop offset=".5" stop-color="#1a4fb0"/><stop offset="1" stop-color="#061840"/></radialGradient>
<filter id="land" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.006" numOctaves="5" seed="31"/>
<feColorMatrix values="0 0 0 0 0.25  0 0 0 0 0.45  0 0 0 0 0.2  0 0 0 4 -2.1"/></filter>
<filter id="cloud" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.014" numOctaves="5" seed="17"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 3 -1.6"/></filter>'''


def iss_silhouette(x, y, s, rot=-8):
    panels = "".join(f'<rect x="{dx}" y="-70" width="58" height="140" fill="#2a2450" stroke="#c9b8ff" stroke-width="3"/>'
                     f'<line x1="{dx}" y1="0" x2="{dx+58}" y2="0" stroke="#c9b8ff" stroke-width="2"/>' for dx in (-330, -265, 207, 272))
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})">
<rect x="-340" y="-8" width="680" height="16" fill="#d9d4ea"/>{panels}
<rect x="-110" y="-26" width="220" height="52" rx="18" fill="#e8e4f4"/><rect x="-110" y="-26" width="220" height="26" rx="12" fill="#fff" opacity=".5"/>
<rect x="-40" y="-90" width="80" height="64" rx="10" fill="#cfc8e2"/><rect x="-24" y="26" width="48" height="70" rx="10" fill="#bdb4d6"/>
<rect x="120" y="-40" width="60" height="80" fill="#fff" opacity=".75"/><rect x="-180" y="-40" width="60" height="80" fill="#fff" opacity=".75"/></g>'''


# ---------- 1. ISS: 16 sunrises a day ----------
def iss():
    cx, cy, r = 540, 1900, 1250
    defs = EARTH_DEFS + f'''<clipPath id="ec"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<radialGradient id="limbglow" cx="{cx}" cy="{cy}" r="{r+90}" gradientUnits="userSpaceOnUse"><stop offset=".93" stop-color="#4ab0ff" stop-opacity="0"/><stop offset=".965" stop-color="#7fd0ff" stop-opacity=".85"/><stop offset="1" stop-color="#7fd0ff" stop-opacity="0"/></radialGradient>
<linearGradient id="night" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".85"/><stop offset=".45" stop-color="#000" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<radialGradient id="sunburst"><stop offset="0" stop-color="#fff"/><stop offset=".15" stop-color="#fff6c0"/><stop offset=".4" stop-color="{O}" stop-opacity=".6"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient>'''
    sx, sy = 860, 668
    body = f'''
<circle cx="{cx}" cy="{cy}" r="{r+90}" fill="url(#limbglow)"/>
<g clip-path="url(#ec)">
 <rect x="0" y="600" width="{W}" height="{H}" fill="url(#ocean)"/>
 <rect x="0" y="600" width="{W}" height="{H}" filter="url(#land)"/>
 <rect x="0" y="600" width="{W}" height="{H}" filter="url(#cloud)" opacity=".85"/>
 <rect x="0" y="600" width="{W}" height="{H}" fill="url(#night)"/>
 {"".join(f'<circle cx="{random.Random(i).uniform(40,420):.0f}" cy="{random.Random(i+99).uniform(760,1100):.0f}" r="2.2" fill="#ffcf70" opacity=".85"/>' for i in range(70))}
</g>
<circle cx="{sx}" cy="{sy}" r="360" fill="url(#sunburst)" opacity=".9"/>
<g stroke="#fff" stroke-linecap="round" opacity=".8" filter="url(#glow8)"><line x1="{sx-420}" y1="{sy}" x2="{sx+420}" y2="{sy}" stroke-width="6"/><line x1="{sx}" y1="{sy-260}" x2="{sx}" y2="{sy+120}" stroke-width="4"/></g>
<circle cx="{sx}" cy="{sy}" r="26" fill="#fff"/>
{iss_silhouette(470, 330, 1.05)}
<g transform="translate(920 470)"><circle r="92" fill="#14062e" stroke="{Y}" stroke-width="9"/>
<text y="18" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="78" fill="{Y}">16x</text></g>
'''
    return scene(41, defs, body, 0.45)


# ---------- 2. OLYMPUS MONS vs Everest ----------
def olympus():
    defs = planet_tex("rock", "0.004 0.02", 12, "0 0 0 0.55 0.45  0 0 0 0.35 0.13  0 0 0 0.2 0.05  0 0 0 0 1", 5) + '''
<linearGradient id="marssky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12030a"/><stop offset=".45" stop-color="#4a1018"/><stop offset=".62" stop-color="#c0602a"/><stop offset=".68" stop-color="#e8a060"/></linearGradient>
<linearGradient id="volsh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>'''
    vol = "M-40 875 C120 850 250 650 390 590 C420 578 450 576 480 570 L600 568 C640 572 670 578 700 590 C820 650 940 840 1120 875 Z"
    body = f'''<rect width="{W}" height="{H}" fill="url(#marssky)" opacity=".92"/>
<circle cx="230" cy="250" r="34" fill="#cfd8ff" opacity=".9"/><circle cx="230" cy="250" r="90" fill="#9fb8ff" opacity=".3" filter="url(#blur30)"/>
<circle cx="510" cy="700" r="420" fill="{O}" opacity=".25" filter="url(#blur60)"/>
<clipPath id="volc"><path d="{vol}"/></clipPath><path d="{vol}" fill="#7a2c14"/><g clip-path="url(#volc)"><rect x="-40" y="560" width="1160" height="320" filter="url(#rock)" opacity=".85"/></g><path d="{vol}" fill="url(#volsh)"/>
<ellipse cx="545" cy="574" rx="80" ry="12" fill="#2a0a06" opacity=".85"/><path d="M390 590 C420 578 450 576 480 570 L600 568 C640 572 670 578 700 590" fill="none" stroke="#ffb070" stroke-width="5" opacity=".6"/><path d="M420 645 Q276.0 800 60 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/><path d="M470 645 Q386.0 800 260 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/><path d="M510 645 Q474.0 800 420 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/><path d="M560 645 Q584.0 800 620 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/><path d="M600 645 Q672.0 800 780 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/><path d="M650 645 Q782.0 800 980 1000" fill="none" stroke="#3a1006" stroke-width="5" opacity=".45"/>
<path d="M-100 870 Q540 830 1180 870 L1180 1350 L-100 1350 Z" fill="#5a1c0c"/><clipPath id="gc"><path d="M-100 870 Q540 830 1180 870 L1180 1350 L-100 1350 Z"/></clipPath><g clip-path="url(#gc)"><rect x="0" y="830" width="1080" height="520" filter="url(#rock)" opacity=".6"/></g>
<!-- tiny Everest for scale -->
<g transform="translate(880 862)"><polygon points="-80,0 0,-118 80,0" fill="#3a3a52" stroke="#e8e8ff" stroke-width="3"/><polygon points="0,-118 -24,-78 -6,-86 6,-72 22,-80" fill="#fff"/></g>
<g font-family="Montserrat" font-weight="900" font-style="italic" text-anchor="middle">
 <rect x="775" y="690" width="210" height="46" rx="23" fill="#14062e" stroke="{Y}" stroke-width="3"/><text x="880" y="723" font-size="26" fill="{Y}">EVEREST</text></g>
<g stroke="{Y}" stroke-width="4" stroke-dasharray="10 10" opacity=".85"><line x1="640" y1="570" x2="1040" y2="570"/><line x1="1040" y1="570" x2="1040" y2="862"/></g>
<g transform="translate(1010 534)"><rect x="-130" y="-34" width="160" height="54" rx="27" fill="{O}"/><text x="-50" y="5" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="34" fill="#fff">~22 KM</text></g>
'''
    return scene(42, defs, body, 0.2)


# ---------- 3. All planets between Earth and Moon ----------
def lineup():
    defs = EARTH_DEFS + shade("psh", "30%", "30%") + '''<clipPath id="ec2"><circle cx="-170" cy="700" r="280"/></clipPath>
<filter id="mtex2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="4" seed="9"/>
<feColorMatrix values="0 0 0 0.45 0.42  0 0 0 0.45 0.4  0 0 0 0.45 0.46  0 0 0 0 1"/></filter><clipPath id="mc2"><circle cx="1000" cy="700" r="50"/></clipPath>
<filter id="band" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.001 0.05" numOctaves="3" seed="5"/>
<feColorMatrix values="0 0 0 0.5 0.55  0 0 0 0.45 0.35  0 0 0 0.35 0.2  0 0 0 0 1"/></filter>'''
    # Earth top-left bleeding off, Moon bottom-right, planets along the diagonal (sizes ~ to scale with each other)
    planets = [("#c9a27a", 66, True), ("#d9c08a", 56, "ring"), ("#8fe0e8", 24, False), ("#3a6aff", 23, False),
               ("#ffcf8a", 9, False), ("#d0603a", 5, False), ("#b0a8a0", 4, False)]
    x0, y0, x1, y1 = 120, 700, 945, 700
    total = sum(2 * r for _, r, _ in planets) + 22 * 6
    scale = math.hypot(x1 - x0, y1 - y0) / total
    ang = math.atan2(y1 - y0, x1 - x0)
    out, d = [], 0
    for col, r, kind in planets:
        rr = r * scale
        d += rr
        px, py = x0 + d * math.cos(ang), y0 + d * math.sin(ang)
        if kind == "ring":
            out.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{rr*1.7:.0f}" ry="{rr*.4:.0f}" fill="none" stroke="#f1dfb8" stroke-width="{rr*.22:.0f}" opacity=".85" transform="rotate(-20 {px:.0f} {py:.0f})"/>')
        out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr+14:.0f}" fill="{col}" opacity=".35" filter="url(#glow8)"/>')
        out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.0f}" fill="{col}"/>')
        if kind is True:
            out.append(f'<g opacity=".55">{"".join(f"<ellipse cx=\"{px:.0f}\" cy=\"{py-rr+k*rr/3.5:.0f}\" rx=\"{rr*math.sqrt(max(0,1-((k*rr/3.5-rr)/rr)**2)):.0f}\" ry=\"{rr*.07:.0f}\" fill=\"#8a5a3a\"/>" for k in range(1,7))}</g>')
            out.append(f'<ellipse cx="{px-rr*.3:.0f}" cy="{py+rr*.3:.0f}" rx="{rr*.22:.0f}" ry="{rr*.12:.0f}" fill="#c0402a"/>')
        out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.0f}" fill="url(#psh)"/>')
        d += rr + 22 * scale
    body = f'''
<circle cx="-170" cy="700" r="360" fill="#4aa8ff" opacity=".35" filter="url(#blur60)"/>
<g clip-path="url(#ec2)"><rect x="-460" y="410" width="600" height="600" fill="url(#ocean)"/><rect x="-460" y="410" width="600" height="600" filter="url(#land)"/><rect x="-460" y="410" width="600" height="600" filter="url(#cloud)" opacity=".8"/></g>
<circle cx="-170" cy="700" r="280" fill="url(#psh)" opacity=".6"/>
<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{Y}" stroke-width="3" stroke-dasharray="8 12" opacity=".6"/>
{"".join(out)}
<circle cx="1000" cy="700" r="100" fill="#ffe2b0" opacity=".25" filter="url(#blur30)"/>
<g clip-path="url(#mc2)"><rect x="940" y="640" width="120" height="120" filter="url(#mtex2)"/></g><circle cx="1000" cy="700" r="50" fill="url(#psh)"/>
<g font-family="Montserrat" font-weight="900" font-style="italic" font-size="30" text-anchor="middle"><text x="1000" y="790" fill="#ddd">MOON</text></g>
'''
    return scene(43, defs, body, 0.5)


# ---------- 4. Space smell: EVA helmet ----------
def smell():
    defs = EARTH_DEFS + '''<radialGradient id="visor" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffd27a"/><stop offset=".35" stop-color="#c0602a"/><stop offset=".7" stop-color="#3a1030"/><stop offset="1" stop-color="#0a0210"/></radialGradient>
<radialGradient id="shell" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#c9c4d8"/><stop offset="1" stop-color="#4a4460"/></radialGradient>
<clipPath id="vc"><ellipse cx="680" cy="660" rx="240" ry="205"/></clipPath>
<filter id="wisp" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="60"/><feGaussianBlur stdDeviation="5"/></filter>'''
    body = f'''
<circle cx="680" cy="660" r="520" fill="{P}" opacity=".35" filter="url(#blur60)"/>
<circle cx="680" cy="680" r="380" fill="url(#shell)"/>
<rect x="380" y="1010" width="600" height="400" rx="120" fill="#bdb6cf"/><rect x="380" y="1010" width="600" height="80" rx="30" fill="#8a84a0"/>
<ellipse cx="680" cy="660" rx="280" ry="245" fill="#2a2440"/>
<ellipse cx="680" cy="660" rx="240" ry="205" fill="url(#visor)"/>
<g clip-path="url(#vc)" opacity=".7"><circle cx="580" cy="860" r="260" fill="url(#ocean)"/><circle cx="580" cy="860" r="260" filter="url(#cloud)" opacity=".7"/>
<ellipse cx="580" cy="540" rx="120" ry="40" fill="#fff" opacity=".45" transform="rotate(-20 620 440)"/></g>
<rect x="305" y="580" width="40" height="120" rx="10" fill="#8a84a0"/><circle cx="325" cy="610" r="10" fill="{O}"/>
<g fill="none" stroke-linecap="round" filter="url(#wisp)">
 <path d="M820 330 C860 260 800 220 860 160" stroke="{O}" stroke-width="26" opacity=".7"/>
 <path d="M900 380 C980 320 920 260 1000 200" stroke="{Y}" stroke-width="18" opacity=".6"/>
 <path d="M740 300 C700 240 760 200 720 130" stroke="#ff8a6a" stroke-width="20" opacity=".55"/></g>
<g transform="translate(900 200) rotate(-12)"><ellipse rx="110" ry="70" fill="#7a2418"/><ellipse rx="110" ry="70" fill="none" stroke="#e8b88a" stroke-width="8"/>
{"".join(f'<line x1="{-70+k*35}" y1="-55" x2="{-110+k*35}" y2="50" stroke="#2a0a06" stroke-width="10" stroke-linecap="round"/>' for k in range(5))}
<ellipse cx="-30" cy="-25" rx="40" ry="14" fill="#fff" opacity=".2"/></g>
'''
    return scene(44, defs, body, 0.4)


# ---------- 5. Diamond rain on Neptune ----------
def diamond(x, y, s, a):
    return f'''<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})" opacity="{a:.2f}"><polygon points="0,-30 22,-12 0,34 -22,-12" fill="#e8f7ff"/>
<polygon points="0,-30 22,-12 0,-6 -22,-12" fill="#fff"/><polygon points="0,-6 22,-12 0,34" fill="#9fd8ff"/>
<line x1="0" y1="-30" x2="0" y2="-110" stroke="#bfe8ff" stroke-width="4" opacity=".5"/></g>'''


def neptune():
    cx, cy, r = 560, 420, 560
    defs = planet_tex("ntex", "0.0012 0.02", 6, "0 0 0 0.15 0.08  0 0 0 0.35 0.25  0 0 0 0.5 0.6  0 0 0 0 1", 5) + shade("nsh", "35%", "70%") + \
        f'<clipPath id="nc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    rnd = random.Random(7)
    ds = "".join(diamond(rnd.uniform(40, 1040), rnd.uniform(560, 1250), rnd.uniform(.5, 1.6), rnd.uniform(.55, 1)) for _ in range(26))
    sparkle = "".join(f'<circle cx="{rnd.uniform(40,1040):.0f}" cy="{rnd.uniform(560,1250):.0f}" r="6" fill="#fff" filter="url(#glow8)"/>' for _ in range(16))
    body = f'''
<circle cx="{cx}" cy="{cy}" r="{r+80}" fill="#2a6aff" opacity=".4" filter="url(#blur60)"/>
<g clip-path="url(#nc)"><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#2a58d8"/><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" filter="url(#ntex)"/>
<ellipse cx="{cx+200}" cy="{cy+40}" rx="110" ry="45" fill="#0a1a5a" opacity=".55" filter="url(#glow8)"/><ellipse cx="{cx+230}" cy="{cy+5}" rx="70" ry="9" fill="#e8f4ff" opacity=".45" filter="url(#glow8)"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#nsh)"/>
{ds}{sparkle}
'''
    return scene(45, defs, body, 0.35)


def fact(i, n, title, body, bg, num_top=230, title_top=520):
    return page(i, bg, f'<div class="num" style="top:{num_top}px">{n}.</div><div class="title" style="top:{title_top}px">{title}</div><div class="card">{body}</div>')


I = iss()
N = neptune()
slides = [
page(1, I, f"""<div style="position:absolute;left:60px;right:60px;top:760px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:136px;color:#fff;text-shadow:6px 6px 0 {P};">Space</span><br>
 <span style="font-size:136px;color:#fff;text-shadow:6px 6px 0 {P};">facts that</span><br>
 <span style="font-size:110px;color:{Y};text-shadow:6px 6px 0 {P};">sound fake</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">...but they're <span style="color:{Y}">100% real</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">WAIT FOR #5</div>"""),
fact(2, 1, "16 sunrises<br>a day", "The ISS circles Earth about every <b>90 minutes</b>.<br>So astronauts on board see about<span class='big'>16 SUNRISES A DAY</span>", I, num_top=470, title_top=720),
fact(3, 2, "Olympus<br>Mons", "Mars has a volcano about <b>22 km</b> tall.<br>That's roughly<span class='big'>2.5x EVEREST</span>The biggest volcano in the solar system.", olympus(), num_top=170, title_top=330),
fact(4, 3, "Mind the<br>gap", "At the Moon's average distance, you could line up <b>every other planet</b> in the solar system<span class='big'>BETWEEN EARTH &amp; MOON</span>…with a little room to spare.", lineup(), num_top=170, title_top=390),
fact(5, 4, "Space<br>smell", "Astronauts say that after a spacewalk, their suits smell like<span class='big'>SEARED STEAK</span>…or hot metal and <b>welding fumes</b>.", smell(), num_top=170, title_top=420),
fact(6, 5, "Diamond<br>rain", "Deep inside <b>Neptune and Uranus</b>, crushing pressure could squeeze carbon into diamonds.<br>Scientists think it could literally<span class='big'>RAIN DIAMONDS</span>", N, num_top=170, title_top=420),
page(7, N, f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.55)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know space 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};">Comment your number below 👇</div></div>"""),
]


async def main():
    os.makedirs("/home/claude/fa", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/fa/reel_space2_{i}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
