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

NIGHT = '<stop offset="0" stop-color="#05010f"/><stop offset=".45" stop-color="#1a0638"/><stop offset=".62" stop-color="#4a1060"/><stop offset=".7" stop-color="#a0306a"/><stop offset=".78" stop-color="#2a0a2a"/>'
DUSK = '<stop offset="0" stop-color="#14062e"/><stop offset=".35" stop-color="#5a1468"/><stop offset=".55" stop-color="#e0502a"/><stop offset=".64" stop-color="#ffb040"/><stop offset=".66" stop-color="#3a1020"/>'
ARCTIC = '<stop offset="0" stop-color="#020814"/><stop offset=".5" stop-color="#0b1f3a"/><stop offset=".64" stop-color="#2a4a6a"/>'
DAWN = '<stop offset="0" stop-color="#0d0524"/><stop offset=".4" stop-color="#3a1260"/><stop offset=".58" stop-color="#c04a5a"/><stop offset=".66" stop-color="#f6a050"/>'

SAND_TEX = '''<filter id="sand" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.03" numOctaves="4" seed="3"/>
<feColorMatrix values="0 0 0 0.6 0.35  0 0 0 0.45 0.15  0 0 0 0.3 0.08  0 0 0 0 1"/></filter>'''

def moon_disc(cx, cy, r, idp="m"):
    return f'''<defs><filter id="{idp}tex" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="4" seed="9"/>
<feColorMatrix values="0 0 0 0.45 0.42  0 0 0 0.45 0.4  0 0 0 0.45 0.46  0 0 0 0 1"/></filter>
<clipPath id="{idp}c"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<radialGradient id="{idp}sh" cx="35%" cy="30%" r="80%"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs>
<circle cx="{cx}" cy="{cy}" r="{r*1.5}" fill="#ffe2b0" opacity=".25" filter="url(#blur60)"/>
<g clip-path="url(#{idp}c)"><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" filter="url(#{idp}tex)"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{idp}sh)"/>'''

# 1. Cleopatra: pyramids under a giant moon
def cleo():
    body = f'''{moon_disc(760, 360, 260)}
<path d="M0 830 Q300 790 600 820 T1080 800 L1080 1350 L0 1350 Z" fill="#5a2a1a"/>
<path d="M0 830 Q300 790 600 820 T1080 800 L1080 1350 L0 1350 Z" filter="url(#sand)" opacity=".7"/>
<polygon points="330,540 90,840 570,840" fill="#2a1020"/><polygon points="330,540 570,840 400,840" fill="#14060f"/>
<polygon points="700,620 540,830 860,830" fill="#3a1428"/><polygon points="700,620 860,830 760,830" fill="#1a0814"/>
<polygon points="930,700 850,820 1010,820" fill="#3a1428"/><polygon points="930,700 1010,820 960,820" fill="#1a0814"/>
<g transform="translate(860 230) scale(.9)" fill="#1a1a22"><polygon points="0,0 40,0 50,30 -10,30"/><rect x="-6" y="30" width="52" height="14"/><line x1="-6" y1="44" x2="-26" y2="70" stroke="#1a1a22" stroke-width="5"/><line x1="46" y1="44" x2="66" y2="70" stroke="#1a1a22" stroke-width="5"/></g>'''
    return earth_scene(11, NIGHT, SAND_TEX, body)

# 2. Mammoth on Arctic island with aurora
MAMMOTH = "M330 120 C330 60 280 30 230 40 C190 30 150 40 120 70 C90 60 60 80 55 120 C50 160 40 200 30 240 C25 262 38 272 48 260 C58 230 66 200 76 175 C80 200 85 230 88 282 L116 282 L119 212 C160 222 222 222 260 212 L262 282 L290 282 L292 202 C304 216 309 250 311 282 L338 282 L336 192 C347 170 346 140 330 120 Z"
def mammoth():
    defs = '''<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3dffb0" stop-opacity="0"/><stop offset=".4" stop-color="#3dffb0" stop-opacity=".55"/><stop offset=".7" stop-color="#a060ff" stop-opacity=".5"/><stop offset="1" stop-color="#a060ff" stop-opacity="0"/></linearGradient>
<filter id="snow" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.01 0.04" numOctaves="4" seed="6"/>
<feColorMatrix values="0 0 0 0.25 0.72  0 0 0 0.25 0.78  0 0 0 0.25 0.88  0 0 0 0 1"/></filter>'''
    random.seed(4)
    flakes = "".join(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,H*.8):.0f}" r="{random.uniform(1.5,4):.1f}" fill="#fff" opacity="{random.uniform(.4,.9):.2f}"/>' for _ in range(90))
    body = f'''
<path d="M-50 260 C200 120 420 380 650 220 S1000 160 1150 260 L1150 420 C900 300 700 520 420 380 S100 380 -50 470 Z" fill="url(#aur)" filter="url(#blur30)"/>
<path d="M-50 380 C250 300 500 480 760 360 S1050 330 1150 400 L1150 470 C900 420 650 560 420 470 S100 470 -50 520 Z" fill="url(#aur)" opacity=".7" filter="url(#blur30)"/>
<path d="M0 760 L120 640 L230 720 L380 600 L520 740 L1080 730 L1080 1350 L0 1350Z" fill="#5a6f88"/>
<path d="M0 820 Q540 760 1080 810 L1080 1350 L0 1350 Z" fill="#cfd9e6"/>
<path d="M0 820 Q540 760 1080 810 L1080 1350 L0 1350 Z" filter="url(#snow)"/>
<g transform="translate(980 545) scale(-1.55 1.55)"><path d="{MAMMOTH}" fill="#2e1a0e" stroke="#c98a4a" stroke-width="4" stroke-opacity=".7"/><path d="M60 150 C45 190 40 225 32 245" fill="none" stroke="#1a0d06" stroke-width="14" stroke-linecap="round"/>
<path d="M78 150 C40 172 18 150 26 118" fill="none" stroke="#efe6cf" stroke-width="11" stroke-linecap="round"/>
<path d="M120 70 C100 120 110 200 118 212 M330 120 C320 160 330 190 336 192" fill="none" stroke="#5a3520" stroke-width="10" opacity=".7"/></g>
<ellipse cx="740" cy="990" rx="300" ry="30" fill="#000" opacity=".25" filter="url(#glow8)"/>
{flakes}'''
    return earth_scene(12, ARCTIC, defs, body, star_n=160)

# 3. Oxford spires at dawn
def oxford():
    random.seed(8)
    sky = []
    x = -20
    while x < 1100:
        w = random.randint(60, 140); h = random.randint(80, 220)
        sky.append(f'<rect x="{x}" y="{900-h}" width="{w}" height="{h+500}"/>')
        if random.random() < .55:
            sh = random.randint(120, 300)
            sky.append(f'<polygon points="{x+w/2-18},{900-h} {x+w/2},{900-h-sh} {x+w/2+18},{900-h}"/>')
            for dx in (6, w-14):
                sky.append(f'<polygon points="{x+dx},{900-h} {x+dx+4},{900-h-40} {x+dx+8},{900-h}"/>')
        x += w + random.randint(-10, 20)
    dome = '<ellipse cx="560" cy="640" rx="120" ry="110"/><rect x="430" y="640" width="260" height="400"/><rect x="552" y="500" width="16" height="60"/><circle cx="560" cy="530" r="22"/>'
    win = "".join(f'<rect x="{random.randint(0,1060)}" y="{random.randint(760,980)}" width="8" height="14" fill="#ffcf70" opacity=".8"/>' for _ in range(45))
    body = f'''<circle cx="560" cy="800" r="320" fill="#ffb060" opacity=".5" filter="url(#blur60)"/>
<g fill="#1a0a24">{"".join(sky)}{dome}</g>{win}
<g transform="translate(860 380)"><circle r="95" fill="#14062e" stroke="{Y}" stroke-width="8"/>
<text y="-10" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="46" fill="{Y}">1096</text>
<text y="40" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" fill="#fff">OXFORD</text></g>
<g transform="translate(690 230)"><circle r="70" fill="#14062e" stroke="{O}" stroke-width="7"/>
<text y="-4" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="34" fill="{O}">1325</text>
<text y="30" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="18" fill="#fff">AZTECS</text></g>'''
    return earth_scene(13, DAWN, "", body, star_n=80)

# 4. Emu War: outback sunset, emus running
def emu(x, y, s, flip=False):
    sx = -s if flip else s
    return f'''<g transform="translate({x} {y}) scale({sx} {s})" fill="#140608" stroke="#140608" stroke-linecap="round">
<path d="M-70 0 C-75 -45 -20 -60 30 -45 C60 -35 75 -10 60 15 C40 40 -40 45 -70 0 Z"/>
<path d="M-75 -5 L-95 10 M-70 10 L-92 28" stroke-width="6" fill="none"/>
<path d="M45 -35 C60 -80 55 -120 75 -150" stroke-width="14" fill="none"/>
<ellipse cx="82" cy="-156" rx="16" ry="11"/><path d="M95 -156 L118 -152" stroke-width="5"/>
<path d="M-5 30 L-25 85 L-45 118 M-45 118 L-60 120" stroke-width="8" fill="none"/>
<path d="M15 30 L40 80 L72 100 M72 100 L86 96" stroke-width="8" fill="none"/></g>'''
def emuwar():
    body = f'''<circle cx="620" cy="760" r="210" fill="#ffd27a"/><circle cx="620" cy="760" r="420" fill="#ff7a30" opacity=".45" filter="url(#blur60)"/>
<path d="M0 800 L1080 800 L1080 1350 L0 1350 Z" fill="#7a2a10"/>
<path d="M0 800 L1080 800 L1080 1350 L0 1350 Z" filter="url(#sand)" opacity=".8"/>
<rect x="0" y="790" width="1080" height="30" fill="#ffb060" opacity=".5" filter="url(#glow8)"/>
<ellipse cx="400" cy="880" rx="420" ry="60" fill="#c0703a" opacity=".55" filter="url(#blur30)"/>
{emu(720, 760, 1.6)}{emu(470, 800, 1.25)}{emu(900, 830, 1.1)}{emu(260, 780, .9)}{emu(1010, 740, .7)}
<g transform="translate(120 940) rotate(-12)" fill="#0d0405"><rect x="0" y="0" width="190" height="16"/><rect x="40" y="-18" width="70" height="34" rx="6"/><rect x="60" y="16" width="10" height="50"/><rect x="120" y="16" width="10" height="50" transform="rotate(25 125 16)"/></g>'''
    return earth_scene(14, DUSK, SAND_TEX, body, star_n=60)

# 5. Zanzibar: gunboats, palace, smoke, stopwatch
def zanzibar():
    defs = '''<filter id="smoke" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="2"/><feDisplacementMap in="SourceGraphic" scale="80"/><feGaussianBlur stdDeviation="10"/></filter>
<linearGradient id="sea2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1a40"/><stop offset="1" stop-color="#05010a"/></linearGradient>
<filter id="waves2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.003 0.08" numOctaves="3" seed="4"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 .6  0 0 0 0 .4  0 0 0 2.2 -1.3"/></filter>'''
    def ship(x, y, s):
        return f'''<g transform="translate({x} {y}) scale({s})" fill="#0d0408"><path d="M-160 0 L170 0 L140 40 L-140 40 Z"/>
<rect x="-90" y="-40" width="160" height="40"/><rect x="-60" y="-110" width="26" height="70"/><rect x="0" y="-100" width="26" height="60"/>
<rect x="-130" y="-150" width="5" height="150"/><rect x="110" y="-130" width="5" height="130"/><rect x="60" y="-20" width="80" height="8" transform="rotate(-10 60 -20)"/></g>'''
    body = f'''<circle cx="300" cy="720" r="380" fill="{O}" opacity=".45" filter="url(#blur60)"/>
<g opacity=".85"><circle cx="260" cy="560" r="130" fill="#5a4050" filter="url(#smoke)"/><circle cx="330" cy="430" r="160" fill="#4a3040" filter="url(#smoke)"/><circle cx="220" cy="320" r="120" fill="#3a2030" filter="url(#smoke)"/></g>
<g fill="#1a0810"><rect x="130" y="620" width="300" height="150"/><rect x="180" y="540" width="200" height="90"/><rect x="250" y="470" width="60" height="80"/>
{"".join(f'<rect x="{150+i*45}" y="650" width="22" height="34" fill="#ff8a30" opacity=".9"/>' for i in range(6))}</g>
<g fill="#ff7a20" filter="url(#glow8)"><circle cx="250" cy="620" r="30"/><circle cx="360" cy="560" r="22"/></g>
<rect x="0" y="770" width="{W}" height="{H-770}" fill="url(#sea2)"/><rect x="0" y="770" width="{W}" height="{H-770}" filter="url(#waves2)" opacity=".45"/>
{ship(760, 800, 1.3)}{ship(560, 830, .8)}
<g fill="#ffd070" filter="url(#glow8)"><circle cx="650" cy="740" r="14"/></g>
<g transform="translate(820 380)"><circle r="130" fill="#14062e" stroke="{Y}" stroke-width="12"/><rect x="-22" y="-170" width="44" height="34" rx="6" fill="{Y}"/>
<path d="M0 0 L0 -100 A100 100 0 0 1 93 -36 Z" fill="{O}" opacity=".9"/>
<text y="40" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="70" fill="#fff">38</text>
<text y="80" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="{Y}">MINUTES</text></g>'''
    return earth_scene(15, DUSK, defs, body, star_n=50)

def fact(i, n, title, body, bg, num_top=230, title_top=520):
    return page(i, bg, f'<div class="num" style="top:{num_top}px">{n}.</div><div class="title" style="top:{title_top}px">{title}</div><div class="card">{body}</div>')

slides = [
page(1, cleo(), f"""<div style="position:absolute;left:60px;right:60px;top:820px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:130px;color:#fff;text-shadow:6px 6px 0 {P};">History</span><br>
 <span style="font-size:130px;color:#fff;text-shadow:6px 6px 0 {P};">facts that</span><br>
 <span style="font-size:96px;color:{Y};text-shadow:6px 6px 0 {P};">sound made up</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">...but they <span style="color:{Y}">really happened</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">WAIT FOR #5</div>"""),
fact(2, 1, "Cleopatra", "Cleopatra lived <b>closer to the Moon landing</b> than to the building of the Great Pyramid.<br><br>Pyramid → Cleopatra: <b>~2,500 yrs</b><br>Cleopatra → Moon: <b>~2,000 yrs</b>", cleo(), title_top=520),
fact(3, 2, "Mammoths", "Woolly mammoths were <b>still alive</b> on an Arctic island when the <b>Great Pyramid</b> was already built.<span class='big'>~4,000 YEARS AGO</span>", mammoth(), title_top=470),
fact(4, 3, "Oxford", "Teaching at Oxford began by <b>1096</b>.<br>The Aztecs founded their capital Tenochtitlán in <b>1325</b>.<span class='big'>OXFORD IS OLDER</span>", oxford(), num_top=200, title_top=450),
fact(5, 4, "The Emu<br>War", "In <b>1932</b>, Australia sent soldiers with <b>machine guns</b> to fight ~20,000 emus.<span class='big'>THE EMUS WON</span>", emuwar(), num_top=200, title_top=440),
fact(6, 5, "Shortest<br>war ever", "Britain vs Zanzibar, <b>27 Aug 1896</b>.<br>The whole war was over in about<span class='big'>38 MINUTES</span>", zanzibar(), num_top=200, title_top=450),
page(7, cleo(), f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.55)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know history 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};">Comment your number below 👇</div></div>"""),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"/home/claude/fa/reel_history_{i}.png")
        await b.close()
asyncio.run(main())
