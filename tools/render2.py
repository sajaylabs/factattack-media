import asyncio, random, math, os
REEL = os.environ.get("REEL") == "1"
from playwright.async_api import async_playwright

P, O, Y = "#8411D6", "#F63104", "#ECDC05"
W, H, TOTAL = 1080, 1350, 7

def starfield(seed, n=220):
    random.seed(seed)
    s = []
    for _ in range(n):
        x, y = random.uniform(0, W), random.uniform(0, H)
        r = random.choice([0.6, 0.8, 1, 1, 1.3, 1.8, 2.4])
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.25,.95):.2f}"/>')
    for _ in range(6):
        x, y = random.uniform(0, W), random.uniform(0, H * .6)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#fff" filter="url(#glow8)" opacity=".8"/><circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#fff"/>')
    return "".join(s)

COMMON_DEFS = f'''
<filter id="glow8" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="blur60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="nebula" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.0025" numOctaves="5" seed="7"/>
  <feColorMatrix values="0 0 0 0 0.52  0 0 0 0 0.07  0 0 0 0 0.84  0 0 0 1.6 -0.75"/></filter>
<filter id="nebula2" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.003" numOctaves="5" seed="21"/>
  <feColorMatrix values="0 0 0 0 0.96  0 0 0 0 0.19  0 0 0 0 0.02  0 0 0 1.4 -0.8"/></filter>
<linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05010a" stop-opacity="0"/><stop offset="1" stop-color="#05010a" stop-opacity="0.95"/></linearGradient>
<radialGradient id="vign" cx="50%" cy="45%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.75"/></radialGradient>
'''

def scene(seed, defs, body, neb_opacity=0.55):
    return f'''<svg class="abs" style="top:0;left:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{COMMON_DEFS}{defs}</defs>
<rect width="{W}" height="{H}" fill="#04010a"/>
<rect width="{W}" height="{H}" filter="url(#nebula)" opacity="{neb_opacity}"/>
<rect width="{W}" height="{H}" filter="url(#nebula2)" opacity="{neb_opacity*0.45}"/>
{starfield(seed)}
{body}
<rect y="{H*0.5:.0f}" width="{W}" height="{H*0.5:.0f}" fill="url(#fadeB)"/>
<rect width="{W}" height="{H}" fill="url(#vign)"/>
</svg>'''

def planet_tex(id_, freq, seed, matrix, oct=4):
    return f'''<filter id="{id_}" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{oct}" seed="{seed}"/>
<feColorMatrix values="{matrix}"/></filter>'''

def shade(id_, cx="30%", cy="28%"):
    return f'''<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="85%"><stop offset="0" stop-color="#fff" stop-opacity="0.25"/>
<stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="0.8" stop-color="#000" stop-opacity="0.7"/><stop offset="1" stop-color="#000" stop-opacity="0.95"/></radialGradient>'''

# ---------- VENUS: huge planet bleeding off top-right ----------
def venus():
    cx, cy, r = 760, 420, 430
    defs = planet_tex("vtex", "0.0016 0.012", 3, "0 0 0 0.55 0.45  0 0 0 0.45 0.22  0 0 0 0.2 0.02  0 0 0 0 1", 5) + shade("vsh") + \
        f'<clipPath id="vclip"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>' + \
        f'<radialGradient id="vatm"><stop offset="0.82" stop-color="#ffb347" stop-opacity="0.0"/><stop offset="0.9" stop-color="#ffb347" stop-opacity="0.55"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>'
    body = f'''
<circle cx="{cx}" cy="{cy}" r="{r+60}" fill="#ff8a2a" opacity=".35" filter="url(#blur60)"/>
<g clip-path="url(#vclip)" transform="rotate(-18 {cx} {cy})">
 <rect x="{cx-r-50}" y="{cy-r-50}" width="{2*r+100}" height="{2*r+100}" fill="#e9a04a"/>
 <rect x="{cx-r-50}" y="{cy-r-50}" width="{2*r+100}" height="{2*r+100}" filter="url(#vtex)"/>
</g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#vsh)"/>
<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="url(#vatm)"/>

'''
    return scene(2, defs, body)

# ---------- NEUTRON STAR / PULSAR ----------
def neutron():
    cx, cy = 700, 430
    defs = f'''<linearGradient id="bm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfe8ff" stop-opacity="0"/><stop offset=".5" stop-color="#e8f7ff" stop-opacity=".85"/><stop offset="1" stop-color="#bfe8ff" stop-opacity="0"/></linearGradient>
<radialGradient id="core"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#e6f6ff"/><stop offset=".5" stop-color="#7cc8ff" stop-opacity=".6"/><stop offset="1" stop-color="{P}" stop-opacity="0"/></radialGradient>'''
    body = f'''
<g transform="rotate(-35 {cx} {cy})">
 <polygon points="{cx},{cy} {cx-60},{cy-1100} {cx+60},{cy-1100}" fill="url(#bm)" filter="url(#glow8)" opacity=".9"/>
 <polygon points="{cx},{cy} {cx-60},{cy+1100} {cx+60},{cy+1100}" fill="url(#bm)" filter="url(#glow8)" opacity=".9"/>
 <polygon points="{cx},{cy} {cx-18},{cy-1100} {cx+18},{cy-1100}" fill="#fff" opacity=".5"/>
 <polygon points="{cx},{cy} {cx-18},{cy+1100} {cx+18},{cy+1100}" fill="#fff" opacity=".5"/>
</g>
<g fill="none" filter="url(#glow8)">
 <ellipse cx="{cx}" cy="{cy}" rx="380" ry="95" stroke="{P}" stroke-width="22" opacity=".8" transform="rotate(-18 {cx} {cy})"/>
 <ellipse cx="{cx}" cy="{cy}" rx="290" ry="70" stroke="#c05bff" stroke-width="12" opacity=".8" transform="rotate(-18 {cx} {cy})"/>
 <ellipse cx="{cx}" cy="{cy}" rx="200" ry="48" stroke="#9fd8ff" stroke-width="8" opacity=".9" transform="rotate(-18 {cx} {cy})"/>
</g>
<circle cx="{cx}" cy="{cy}" r="330" fill="#6fb8ff" opacity=".35" filter="url(#blur60)"/>
<circle cx="{cx}" cy="{cy}" r="200" fill="url(#core)"/>
<circle cx="{cx}" cy="{cy}" r="55" fill="#fff" filter="url(#glow8)"/>
<circle cx="{cx}" cy="{cy}" r="42" fill="#fff"/>
'''
    return scene(3, defs, body, 0.75)

# ---------- SATURN floating above an ocean ----------
def saturn():
    cx, cy, r = 640, 470, 230
    defs = planet_tex("stex", "0.0008 0.03", 9, "0 0 0 0.35 0.62  0 0 0 0.3 0.45  0 0 0 0.25 0.22  0 0 0 0 1", 4) + shade("ssh", "35%", "25%") + \
        f'''<clipPath id="sclip"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<clipPath id="ringback"><rect x="0" y="0" width="{W}" height="{cy}"/></clipPath>
<clipPath id="ringfront"><rect x="0" y="{cy}" width="{W}" height="{H}"/></clipPath>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b0b3a"/><stop offset=".25" stop-color="#2a0f55"/><stop offset="1" stop-color="#05010a"/></linearGradient>
<filter id="waves" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.002 0.06" numOctaves="3" seed="4"/>
<feColorMatrix values="0 0 0 0 0.75  0 0 0 0 0.55  0 0 0 0 1  0 0 0 2.2 -1.2"/></filter>
<linearGradient id="reflfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="reflm"><rect x="0" y="760" width="{W}" height="400" fill="url(#reflfade)"/></mask>
<filter id="rblur"><feGaussianBlur stdDeviation="3 9"/></filter>'''
    def rings(clip):
        return f'''<g clip-path="url(#{clip})" transform="rotate(-12 {cx} {cy})" fill="none">
<ellipse cx="{cx}" cy="{cy}" rx="{r*2.15:.0f}" ry="{r*0.42:.0f}" stroke="#d9c39a" stroke-width="22" opacity=".55"/>
<ellipse cx="{cx}" cy="{cy}" rx="{r*1.9:.0f}" ry="{r*0.37:.0f}" stroke="#f1dfb8" stroke-width="34" opacity=".85"/>
<ellipse cx="{cx}" cy="{cy}" rx="{r*1.68:.0f}" ry="{r*0.33:.0f}" stroke="#b89766" stroke-width="16" opacity=".8"/>
<ellipse cx="{cx}" cy="{cy}" rx="{r*1.5:.0f}" ry="{r*0.29:.0f}" stroke="#e8d3a8" stroke-width="10" opacity=".6"/></g>'''
    planet = f'''<g clip-path="url(#sclip)" transform="rotate(-12 {cx} {cy})">
<rect x="{cx-r-40}" y="{cy-r-40}" width="{2*r+80}" height="{2*r+80}" fill="#d9b277"/>
<rect x="{cx-r-40}" y="{cy-r-40}" width="{2*r+80}" height="{2*r+80}" filter="url(#stex)"/>
<ellipse cx="{cx}" cy="{cy+55}" rx="{r+30}" ry="22" fill="#000" opacity=".35"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ssh)"/>'''
    whole = f'{rings("ringback")}{planet}{rings("ringfront")}'
    body = f'''
<circle cx="{cx}" cy="{cy}" r="{r+120}" fill="#ffcf80" opacity=".18" filter="url(#blur60)"/>
<rect x="0" y="760" width="{W}" height="{H-760}" fill="url(#sea)"/>
<rect x="0" y="760" width="{W}" height="{H-760}" filter="url(#waves)" opacity=".5"/>
<g mask="url(#reflm)"><g transform="translate(0 {2*760}) scale(1 -1)" filter="url(#rblur)" opacity=".8">{whole}</g></g>
<rect x="0" y="752" width="{W}" height="14" fill="#c9a7ff" opacity=".5" filter="url(#glow8)"/>
{whole}
'''
    return scene(4, defs, body, 0.5)

# ---------- MOON: surface + bootprint + Earthrise ----------
def moon():
    defs = f'''<filter id="regolith" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves="5" seed="12"/>
<feColorMatrix values="0 0 0 0.5 0.32  0 0 0 0.5 0.32  0 0 0 0.5 0.35  0 0 0 0 1"/></filter>
<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
<clipPath id="ground"><path d="M0 560 Q540 470 1080 545 L1080 1350 L0 1350 Z"/></clipPath>
<radialGradient id="crater"><stop offset="0" stop-color="#2a2a30" stop-opacity=".75"/><stop offset=".75" stop-color="#3a3a42" stop-opacity=".5"/><stop offset=".9" stop-color="#d9d9e0" stop-opacity=".45"/><stop offset="1" stop-color="#d9d9e0" stop-opacity="0"/></radialGradient>
<radialGradient id="earth" cx="35%" cy="30%"><stop offset="0" stop-color="#7fd0ff"/><stop offset=".5" stop-color="#2b6cd6"/><stop offset="1" stop-color="#0b2a66"/></radialGradient>
<filter id="clouds" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="4" seed="5"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 2.5 -1.3"/></filter>
<clipPath id="eclip"><circle cx="830" cy="300" r="120"/></clipPath>
<linearGradient id="term" x1="0" y1="0" x2="1" y2="0.3"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset=".85" stop-color="#000" stop-opacity=".9"/></linearGradient>
<filter id="inner" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>'''
    # bootprint in perspective, large in foreground
    bars = "".join(f'<rect x="-120" y="{-260+i*38}" width="240" height="17" rx="3" fill="#1e1e24"/><rect x="-120" y="{-243+i*38}" width="240" height="4" fill="#cfcfd8" opacity=".55"/>' for i in range(14))
    sole = "M-90 -250 Q0 -310 90 -250 L100 -60 Q80 0 80 40 L92 250 Q0 310 -92 250 L-80 40 Q-80 0 -100 -60 Z"
    print_ = f'''<g transform="translate(620 760) rotate(-14) scale(.95 .5)">
<clipPath id="solec"><path d="{sole}"/></clipPath>
<path d="{sole}" fill="#3b3b44" stroke="#18181d" stroke-width="18" filter="url(#inner)"/>
<g clip-path="url(#solec)">{bars}</g>
<path d="{sole}" fill="none" stroke="#e5e5ee" stroke-width="6" opacity=".5" transform="translate(6 10)"/></g>'''
    body = f'''
<circle cx="850" cy="330" r="170" fill="#4aa8ff" opacity=".35" filter="url(#blur30)"/>
<circle cx="830" cy="300" r="120" fill="url(#earth)"/>
<g clip-path="url(#eclip)"><path d="M760 220 q50 10 40 70 q-40 20 -50 60 q60 -10 80 20 q40 -30 35 -100 q-50 -10 -105 -50z" fill="#3c9a4c" opacity=".9"/>
<rect x="700" y="170" width="260" height="260" filter="url(#clouds)" opacity=".85"/></g>
<circle cx="830" cy="300" r="120" fill="url(#term)"/>
<g clip-path="url(#ground)">
 <rect width="{W}" height="{H}" fill="#8f8f98"/>
 <rect width="{W}" height="{H}" filter="url(#regolith)"/>
 <ellipse cx="160" cy="620" rx="120" ry="22" fill="url(#crater)"/>
 <ellipse cx="900" cy="650" rx="90" ry="16" fill="url(#crater)"/>
 <ellipse cx="620" cy="590" rx="50" ry="9" fill="url(#crater)"/>
 <ellipse cx="930" cy="1050" rx="180" ry="50" fill="url(#crater)"/>
 {print_}
 <g transform="translate(-30 280) scale(.6)" opacity=".9">{print_}</g>
 <rect width="{W}" height="{H}" fill="url(#gnd)"/>
</g>
<path d="M0 560 Q540 470 1080 545" fill="none" stroke="#e8e8f0" stroke-width="3" opacity=".6"/>
'''
    return scene(5, defs, body, 0.35)

# ---------- SUN: huge sun + light streak to tiny Earth ----------
def sun():
    cx, cy, r = 870, 360, 400
    defs = planet_tex("gran", "0.03", 8, "0 0 0 0.3 0.85  0 0 0 0.6 0.35  0 0 0 0.2 0.0  0 0 0 0 1", 3) + \
        f'''<clipPath id="sunc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<radialGradient id="limb"><stop offset=".55" stop-color="#fff6b0" stop-opacity=".55"/><stop offset=".85" stop-color="#ff7a00" stop-opacity="0"/><stop offset="1" stop-color="#7a1500" stop-opacity=".7"/></radialGradient>
<linearGradient id="ray" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{Y}" stop-opacity=".9"/><stop offset="1" stop-color="{Y}" stop-opacity="0.1"/></linearGradient>
<filter id="flare" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency="0.008" numOctaves="3" seed="2"/><feDisplacementMap in="SourceGraphic" scale="90"/><feGaussianBlur stdDeviation="6"/></filter>
<radialGradient id="earth2" cx="35%" cy="30%"><stop offset="0" stop-color="#7fd0ff"/><stop offset=".55" stop-color="#2b6cd6"/><stop offset="1" stop-color="#0b2a66"/></radialGradient>'''
    body = f'''
<circle cx="{cx}" cy="{cy}" r="{r+200}" fill="{O}" opacity=".45" filter="url(#blur60)"/>
<circle cx="{cx}" cy="{cy}" r="{r+70}" fill="#ffb000" opacity=".6" filter="url(#flare)"/>
<g clip-path="url(#sunc)"><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#ff9a00"/>
<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" filter="url(#gran)"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#limb)"/>
<polygon points="{cx-r+60},{cy+120} 150,775 150,795 {cx-r+60},{cy+220}" fill="url(#ray)" filter="url(#glow8)" opacity=".85"/>
<circle cx="150" cy="785" r="60" fill="#4aa8ff" opacity=".4" filter="url(#glow8)"/>
<circle cx="150" cy="785" r="38" fill="url(#earth2)"/>
<path d="M130 770 q14 4 10 22 q-12 6 -14 18 q18 -2 24 8 q12 -10 10 -30 q-16 -4 -30 -18z" fill="#3c9a4c"/>
<g transform="translate(320 830) rotate(-8)"><rect x="-95" y="-38" width="190" height="76" rx="38" fill="{O}"/>
<text x="0" y="15" text-anchor="middle" font-family="Montserrat" font-weight="900" font-style="italic" font-size="42" fill="#fff">8 MIN</text></g>
'''
    return scene(6, defs, body, 0.3)

def cover_scene():
    return saturn().replace('opacity=".5"/>\n<g mask', 'opacity=".5"/>\n<g mask')  # reuse saturn scene

CSS = f"""
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{W}px; height:{H}px; overflow:hidden; background:#04010a; font-family:'Montserrat',sans-serif; color:#fff; position:relative; }}
.abs {{ position:absolute; }}
.logo {{ position:absolute; top:52px; left:60px; font-weight:900; font-style:italic; font-size:46px; line-height:.9;
  color:{Y}; text-transform:uppercase; letter-spacing:-1px; transform:rotate(-4deg); text-shadow:0 4px 14px #000; }}
.logo span {{ color:{O}; }}
.handle {{ position:absolute; top:160px; left:62px; font-weight:700; font-size:26px; color:#eee; text-shadow:0 2px 8px #000; }}
.count {{ position:absolute; top:50px; right:60px; width:140px; height:140px; }}
.count svg {{ position:absolute; inset:0; }}
.count div {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-weight:900; font-style:italic; font-size:42px; color:{Y}; }}
.num {{ position:absolute; left:50px; font-weight:900; font-style:italic; font-size:260px; line-height:1; color:{O};
  text-shadow:0 0 40px rgba(0,0,0,.8), 8px 8px 0 #000; }}
.title {{ position:absolute; left:60px; right:60px; font-weight:900; font-style:italic; font-size:112px; line-height:.92;
  color:{Y}; text-transform:uppercase; letter-spacing:-3px; text-shadow:6px 6px 0 {P}, 0 0 40px rgba(0,0,0,.9); transform:rotate(-2deg); }}
.card {{ position:absolute; left:60px; right:60px; bottom:80px; padding:40px 46px; background:rgba(8,3,16,.72);
  backdrop-filter:blur(6px); border:5px solid {P}; border-radius:10px; box-shadow:12px 12px 0 {O};
  font-weight:700; font-size:43px; line-height:1.28; }}
.card b {{ color:{Y}; font-weight:900; }}
.big {{ font-weight:900; font-style:italic; color:{Y}; font-size:70px; line-height:1.05; display:block; margin:6px 0; }}
"""

def burst(points=12, r1=1, r2=.75):
    return " ".join(f"{50+50*(r1 if i%2==0 else r2)*math.cos(math.pi*i/points):.1f},{50+50*(r1 if i%2==0 else r2)*math.sin(math.pi*i/points):.1f}" for i in range(points*2))

BOLT = '<path d="M60 0 L10 110 L48 110 L22 200 L95 75 L55 75 L85 0 Z"/>'

def page(i, bg, inner):
    return f"""<html><head><style>{CSS}</style></head><body>{bg}{inner}
<div class="logo">Fact<br><span>Attack</span></div>
<svg class="abs" style="top:40px;left:250px" width="40" height="80" viewBox="0 0 100 200" fill="{O}">{BOLT}</svg>
<div class="handle">@factattack_in</div>
{"" if REEL else f'<div class="count"><svg viewBox="0 0 100 100"><polygon points="{burst()}" fill="{P}"/></svg><div>{i}/{TOTAL}</div></div>'}
</body></html>"""

def fact(i, n, title, body, bg, num_top=230, title_top=520):
    return page(i, bg, f'<div class="num" style="top:{num_top}px">{n}.</div><div class="title" style="top:{title_top}px">{title}</div><div class="card">{body}</div>')

slides = []
slides.append(page(1, saturn(), f"""
<div style="position:absolute;left:60px;right:60px;top:760px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.86;text-shadow:0 0 40px #000;">
 <span style="font-size:210px;color:{O};text-shadow:8px 8px 0 #000;">5 </span><span style="font-size:136px;color:#fff;text-shadow:6px 6px 0 {P};">Space</span><br>
 <span style="font-size:136px;color:#fff;text-shadow:6px 6px 0 {P};">facts that</span><br>
 <span style="font-size:110px;color:{Y};text-shadow:6px 6px 0 {P};">sound fake</span></div>
<div style="position:absolute;left:60px;bottom:66px;font-weight:800;font-style:italic;font-size:42px;">...but they're <span style="color:{Y}">100% real</span></div>
<div style="position:absolute;right:60px;bottom:60px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:38px;padding:12px 28px;border-radius:50px;">{"WAIT FOR #5" if REEL else "SWIPE &rarr;"}</div>
"""))
slides.append(fact(2, 1, "Venus", "A day on Venus is <b>LONGER</b> than its year.<br><br>One spin = <b>243</b> Earth days<br>One trip around the Sun = <b>225</b> Earth days", venus(), title_top=560))
slides.append(fact(3, 2, "Neutron<br>stars", "A sugar-cube-sized piece of a neutron star would weigh about<span class='big'>1 BILLION TONS</span>on Earth. As heavy as a mountain.", neutron(), title_top=520))
slides.append(fact(4, 3, "Saturn", "Saturn is <b>less dense than water</b>.<br><br>Find a big enough ocean and it would <b>FLOAT</b>.", saturn(), num_top=200, title_top=470))
slides.append(fact(5, 4, "Moon<br>footprints", "No wind. No rain.<br>The Apollo astronauts' footprints could last for<span class='big'>MILLIONS OF YEARS</span>", moon(), num_top=190, title_top=440))
slides.append(fact(6, 5, "Sunlight", "The sunlight hitting you right now left the Sun about<span class='big'>8 MINUTES AGO</span>You're always seeing <b>the past</b>.", sun(), num_top=760, title_top=520).replace('<div class="num" style="top:760px">5.</div>','<div class="num" style="top:230px">5.</div>'))
slides.append(page(7, neutron().replace('opacity=".9"/>','opacity=".35"/>'), f"""
<div style="position:absolute;inset:0;background:rgba(4,1,10,.45)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;">Send this to the friend who<br>thinks they know everything 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};">Comment your number below 👇</div></div>
"""))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"/home/claude/fa/{'reel_space' if REEL else 'space_facts'}_{i}.png")
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
