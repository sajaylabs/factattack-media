"""Fact Attack HOW DOES IT WORK? Reel builder (Thu 2026-12-10): How GPS finds you — real NASA imagery
(the Canva AI image tool was erroring again, so the object was chosen to suit NASA photos).

Steps: satellites broadcast position + atomic time · phone only listens, travel time x light speed = distance ·
Einstein: satellite clocks gain ~38 us/day, ~10 km/day drift if unfixed (the "step 3 is wild") · 4 satellites -> blue dot.
Images in $IMG (all NASA): iss073e0685684.jpg (New Delhi at night from ISS, 2025), PIA24105.jpg (satellite-over-Earth
illustration), iss040e062704.jpg (Earth limb at night from ISS), S81-38291.jpg (NASA artist concept of a satellite in orbit above Earth).
Run: cd tools && IMG=... OUT=... python3 howitworks.py ; then DUR="1.5,5,5,5,5,2.5" python3 reel.py $OUT/reel_how out.mp4 music.wav
Reusable: step(i, n, title, body, bg, overlay) — STEP n in orange + yellow title + card, with an SVG/HTML overlay
(glow(), beam(), ring(), pin(), chip() helpers draw glowing brand-colour arrows/labels over the photo).
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
PREFIX = os.environ.get("PREFIX", "reel_how")
im = lambda n: os.path.join(IMG, n)
CY = "#33E1FF"  # signal cyan (reads well on night photos)

DEFS = f'''<defs><filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{Y}"/></marker></defs>'''


def svg(body):
    return f'<svg class="abs" style="position:absolute;top:0;left:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}{body}</svg>'


def sat(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})" filter="url(#g)">
<rect x="-46" y="-9" width="32" height="18" fill="{CY}" opacity=".9"/><rect x="14" y="-9" width="32" height="18" fill="{CY}" opacity=".9"/>
<rect x="-12" y="-14" width="24" height="28" rx="4" fill="#fff"/></g>'''


def beam(x1, y1, x2, y2, col=Y, w=6):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="22 14" stroke-linecap="round" filter="url(#g)" marker-end="url(#ah)"/>'


def ring(x, y, r, col=CY, op=.9, w=6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{op}" filter="url(#g)"/>'


def pin(x, y):
    return f'''<circle cx="{x}" cy="{y}" r="70" fill="#2a7bff" opacity=".35" filter="url(#g)"/>
<circle cx="{x}" cy="{y}" r="30" fill="#fff" filter="url(#g)"/><circle cx="{x}" cy="{y}" r="22" fill="#2a7bff"/>'''


def chip(x, y, text, bg=Y, fg="#000", fs=40, rot=-3):
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);background:{bg};color:{fg};font-weight:900;font-style:italic;
font-size:{fs}px;padding:10px 24px;border-radius:14px;box-shadow:6px 6px 0 {O};white-space:nowrap;">{text}</div>'''


def step(i, n, title, body, bg, overlay="", title_top=380):
    return page(i, bg, overlay + f'''
<div style="position:absolute;left:60px;top:240px;font-weight:900;font-style:italic;font-size:92px;line-height:1;color:{O};text-shadow:5px 5px 0 #000;letter-spacing:-2px;">STEP {n}</div>
<div class="title" style="top:{title_top}px;font-size:96px;">{title}</div><div class="card">{body}</div>''')


TAG = f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">STEP 3 IS WILD</div>'
SATS = [(170, 300), (430, 210), (720, 250), (940, 360)]
PIN = (560, 640)


def cover():
    ov = svg("".join(beam(x, y + 30, PIN[0] + (x - PIN[0]) * .12, PIN[1] - 60, CY, 5) for x, y in SATS)
             + "".join(sat(x, y, .9) for x, y in SATS) + pin(*PIN))
    return page(1, photo_bg(im("iss073e0685684.jpg"), pos="40% 70%", darken=0.0, zoom=1.0), ov + f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(4,1,10,.6) 72%,rgba(4,1,10,.8) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:770px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;">
 <div style="font-size:112px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;white-space:nowrap;">How does GPS</div>
 <div style="font-size:150px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;">actually</div>
 <div style="font-size:140px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;">find you?</div></div>
{TAG}""")


def cta():
    return page(6, photo_bg(im("iss073e0685684.jpg"), pos="40% 70%", darken=0.5), f"""
<div style="position:absolute;left:60px;right:60px;top:290px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Used it</div>
 <div style="font-size:170px;color:{O};text-shadow:8px 8px 0 #000;">daily.</div>
 <div style="font-size:140px;color:{Y};text-shadow:6px 6px 0 {P};">No idea?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who uses it<br>every day and has no idea 👀</div></div>
""")


S1 = svg(ring(800, 800, 80) + ring(800, 800, 150, op=.6) + ring(800, 800, 220, op=.35)) + chip(70, 640, "📍 WHERE + 🕒 WHEN", fs=44)
S2 = svg(beam(300, 250, 520, 700, Y) + beam(800, 230, 560, 700, Y) + pin(540, 730)) + chip(700, 560, "⏱ ~0.07 s trip")
S3 = chip(220, 760, "⏰ +38 µs / DAY", bg=O, fg="#fff", fs=72)
S4 = svg("".join(beam(x, y, 560 + (x - 560) * .15, 820, CY, 5) for x, y in [(150, 380), (420, 330), (720, 350), (960, 420)])
         + "".join(sat(x, y, .8) for x, y in [(150, 380), (420, 330), (720, 350), (960, 420)]) + pin(560, 860))

slides = [
    (cover()),
    step(2, 1, "Satellites<br>shout the time",
         "About <b>31 GPS satellites</b>, 20,200 km up, nonstop beam out <b>where they are</b> + the <b>exact time</b> from onboard atomic clocks.",
         photo_bg(im("PIA24105.jpg"), pos="30% center", darken=0.05, zoom=1.0), S1, title_top=360),
    step(3, 2, "Your phone<br>only listens",
         "It never talks back. It times each signal's trip, then<span class='big'>× SPEED OF LIGHT</span>= its distance to that satellite.",
         photo_bg(im("iss040e062704.jpg"), pos="center", darken=0.05), S2, title_top=360),
    step(4, 3, "Einstein fixes<br>the clocks",
         "Up there, clocks tick about <b>38 microseconds a day</b> faster. Unfixed, your location would drift<span class='big'>~10 KM EVERY DAY</span>",
         photo_bg(im("S81-38291.jpg"), pos="center 60%", darken=0.1, zoom=1.05), S3, title_top=360),
    step(5, 4, "4 satellites =<br>your blue dot",
         "3 distances pin your spot, a 4th fixes clock errors. Boom: <b>you on the map</b>, within a few metres.",
         photo_bg(im("iss073e0685684.jpg"), pos="55% 75%", darken=0.1, zoom=1.25), S4, title_top=360),
    cta(),
]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/{PREFIX}_{i}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
