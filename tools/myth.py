"""Fact Attack MYTH OR FACT? Reel builder (Tue 2026-12-08) — real NASA imagery (Canva quota was used up).

Beliefs: 10% brain (MYTH), lightning never strikes twice (MYTH), turtles butt-breathe (FACT),
Columbus proved Earth round (MYTH), Great Wall visible from space (MYTH = hook).
Each belief slide {prefix}_N.png shows the claim + "MYTH OR FACT?"; {prefix}_Nb.png stamps the verdict + truth.
Images in $IMG (all NASA): cover.jpg (iss071e057104 China at night from ISS), brain.jpg (jsc2024e006094 cerebral organoid),
bolt.jpg (iss073e0080280 lightning from ISS), turtle.jpg (KSC-20170504-PH_SWW01_0057 crop), earth.jpg (PIA18033 Blue Marble),
wall.jpg (iss010e18338 Great Wall region from ISS).
Run: cd tools && IMG=... OUT=... python3 myth.py ; then DUR="1.5,5,5,5,5,5,3" REVEAL=2.5 python3 reel.py $OUT/reel_myth out.mp4 music.wav
Reusable: belief(n, claim, verdict, truth, bg) -> (question_html, reveal_html).
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
PREFIX = os.environ.get("PREFIX", "reel_myth")
im = lambda n: os.path.join(IMG, n)
RED, GRN = "#FF2A2A", "#B6FF1F"

TAG = f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">MYTH OR FACT?</div>'


def _claim(n, claim, fade=False):
    op = "opacity:.4;" if fade else ""
    fs = 84 if len(claim) > 32 else 100
    return f'''<div class="num" style="top:220px;{op}">{n}.</div>
<div class="title" style="top:500px;font-size:{fs}px;{op}">&ldquo;{claim}&rdquo;</div>'''


def belief(n, claim, verdict, truth, bg):
    q = page(n + 1, bg, _claim(n, claim) + f'''
<div class="card" style="text-align:center;">
 <div style="font-weight:900;font-style:italic;font-size:92px;line-height:1;letter-spacing:-2px;">
  <span style="color:{RED}">MYTH</span> <span style="color:#fff;font-size:60px">or</span> <span style="color:{GRN}">FACT</span>?</div>
 <div style="margin-top:14px;font-size:36px;color:#ddd;">Lock in your answer&hellip; 🤔</div></div>''')
    col = RED if verdict == "MYTH" else GRN
    icon = "❌" if verdict == "MYTH" else "✅"
    r = page(n + 1, bg, f'<div class="abs" style="inset:0;background:rgba(0,0,0,.35)"></div>' + _claim(n, claim, True) + f'''
<div style="position:absolute;left:0;right:0;top:470px;text-align:center;">
 <div style="display:inline-block;transform:rotate(-8deg);border:16px solid {col};border-radius:26px;padding:6px 44px 14px;background:rgba(0,0,0,.55);
  box-shadow:0 0 60px {col}88, 12px 12px 0 #000;font-weight:900;font-style:italic;font-size:200px;line-height:1;letter-spacing:-6px;color:{col};text-shadow:6px 6px 0 #000;">{verdict} <span style="font-size:150px">{icon}</span></div></div>
<div class="card">{truth}</div>''')
    return q, r


def cover():
    return page(1, photo_bg(im("cover.jpg"), pos="center 60%", darken=0.0, zoom=1.0), f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,1,10,.55) 70%,rgba(4,1,10,.75) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:640px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;">
 <div style="font-size:104px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;white-space:nowrap;">The Great Wall</div>
 <div style="font-size:142px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;">is visible</div>
 <div style="font-size:126px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;">from space?!</div></div>
{TAG}""")


def cta():
    return page(7, photo_bg(im("cover.jpg"), pos="center 60%", darken=0.5), f"""
<div style="position:absolute;left:60px;right:60px;top:320px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">How many</div>
 <div style="font-size:170px;color:{O};text-shadow:8px 8px 0 #000;">did you</div>
 <div style="font-size:150px;color:{Y};text-shadow:6px 6px 0 {P};">believe?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:48px;padding:18px 36px;border-radius:12px;box-shadow:10px 10px 0 {O};white-space:nowrap;">COMMENT YOUR NUMBER 👇</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who<br>still believes #5 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">Save it. Share it.</div></div>
""")


ITEMS = [
    ("Your brain is 90% unused", "MYTH",
     "Brain scans show you use <b>virtually ALL of it</b>, just not every part at the same time.",
     photo_bg(im("brain.jpg"), pos="center", darken=0.2, zoom=1.1)),
    ("Lightning never strikes twice", "MYTH",
     "The Empire State Building gets hit about <b>20+ times a YEAR</b>. Tall spots get struck again and again.",
     photo_bg(im("bolt.jpg"), pos="center 40%", darken=0.0, zoom=1.0)),
    ("Some turtles breathe through their butts", "FACT",
     "Australia's Mary River turtle pulls oxygen from water through its <b>rear end</b>, staying under for up to <b>3 days</b>.",
     photo_bg(im("turtle.jpg"), pos="center top", darken=0.05)),
    ("Columbus proved Earth is round", "MYTH",
     "Ancient Greeks knew it <b>1,700+ years earlier</b>. Eratosthenes even measured Earth's size around 240 BCE.",
     photo_bg(im("earth.jpg"), pos="center 30%", darken=0.1, zoom=1.05)),
    ("You can see the Great Wall from space", "MYTH",
     "From orbit it's <b>too narrow</b> and the same colour as the land. Even China's first astronaut couldn't spot it.",
     photo_bg(im("wall.jpg"), pos="center", darken=0.1)),
]

slides = [(cover(), None)] + [belief(i + 1, *it) for i, it in enumerate(ITEMS)] + [(cta(), None)]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, (html, rev) in enumerate(slides, 1):
            for suf, h in (("", html), ("b", rev)):
                if h is None:
                    continue
                await pg.set_content(h)
                await pg.wait_for_timeout(500)
                await pg.screenshot(path=f"{OUT}/{PREFIX}_{i}{suf}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
