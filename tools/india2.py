"""Fact Attack INDIA FACTS Reel builder (Sun 2026-12-06) — realistic photo backgrounds.

Facts: floating post office (Dal Lake), Great Banyan (Kolkata), Chandrayaan-3 south pole,
Sundarbans mangroves, living root bridges (Meghalaya) = hook.
Backgrounds (in $IMG): cover_bg.jpg (Canva AI root bridge), po_bg.jpg + banyan_bg.jpg (Canva AI),
moon.jpg (NASA PIA00001 Clementine south-pole mosaic, centre crop), sund.jpg (NASA PIA11070 ASTER Ganges delta).
Output: $OUT/reel_india_{1..7}.png  ->  DUR="1.5,5,5,5,5,5,3" python3 reel.py $OUT/reel_india out.mp4 music.wav
Run:  cd tools && IMG=... OUT=... python3 india2.py
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, fact, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa2/img")
OUT = os.environ.get("OUT", "/home/claude/fa2")
im = lambda n: os.path.join(IMG, n)

TAG = f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">WAIT FOR #5</div>'

slides = []
# 1. HOOK COVER
slides.append(page(1, photo_bg(im("cover_bg.jpg"), pos="center 40%", darken=0.15), f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,1,10,.55) 70%,rgba(4,1,10,.75) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:740px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;">India grows</div>
 <div style="font-size:150px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;">bridges</div>
 <div style="font-size:120px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;">from trees?!</div></div>
{TAG}"""))

# 2-6. FACTS
slides.append(fact(2, 1, "Floating<br>post office",
    "On Srinagar's Dal Lake, a post office sits on a <b>houseboat</b>.<span class='big'>IT FLOATS.</span>Believed to be the only one on Earth.",
    photo_bg(im("po_bg.jpg"), pos="center 30%", darken=0.15), title_top=470))
slides.append(fact(3, 2, "One tree.<br>A whole forest.",
    "Kolkata's Great Banyan spreads over about<span class='big'>4.7 ACRES</span>on <b>3,700+</b> aerial roots. Its main trunk was cut out in <b>1925</b>.",
    photo_bg(im("banyan_bg.jpg"), pos="center 30%", darken=0.2), title_top=470))
slides.append(fact(4, 3, "<span style='white-space:nowrap;font-size:96px'>Chandrayaan-3</span>",
    "23 Aug 2023: India became the<span class='big'>FIRST EVER</span>to land a spacecraft near the Moon's <b>south pole</b>.",
    photo_bg(im("moon.jpg"), pos="center", darken=0.15), title_top=520))
slides.append(fact(5, 4, "Sundarbans",
    "India &amp; Bangladesh share the world's<span class='big'>LARGEST MANGROVE FOREST</span>and its Bengal tigers are <b>strong swimmers</b>.",
    photo_bg(im("sund.jpg"), pos="62% center", darken=0.2), title_top=520))
slides.append(fact(6, 5, "Living<br>bridges",
    "In Meghalaya, people <b>GROW</b> bridges from rubber-fig roots. One takes ~<b>20 years</b>, then can last<span class='big'>CENTURIES</span>",
    photo_bg(im("cover_bg.jpg"), pos="70% 48%", darken=0.2, zoom=1.3), title_top=470))

# 7. CTA
slides.append(page(7, photo_bg(im("cover_bg.jpg"), pos="center 40%", darken=0.5), f"""
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">shocked</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">you most?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who<br>thinks they know India 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">Comment your number below 👇</div></div>
"""))


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/reel_india_{i}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
