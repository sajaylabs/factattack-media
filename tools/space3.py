"""Fact Attack SCIENCE & SPACE Reel builder (Mon 2026-12-07) — real NASA imagery.

Facts: Mars blue sunsets, Great Red Spot wider than Earth, Neptune 165-yr year (first lap 2011),
Sun = 99.8% of solar-system mass, HD 189733b sideways glass rain = hook (#5).
Backgrounds (in $IMG, all NASA): blue.jpg (GSFC_20171208_Archive_e001427 HD 189733b illustration),
mars_c.jpg (PIA19400, 640x800 crop around the Sun, contrast 1.25), grs2.jpg (PIA21772), nep.jpg (PIA01492), sun2.jpg (GSFC_20171208_Archive_e000790).
Output: $OUT/reel_space_{1..7}.png -> DUR="1.5,5,5,5,5,5,3" python3 reel.py $OUT/reel_space out.mp4 music.wav
Run:  cd tools && IMG=... OUT=... python3 space3.py
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, fact, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
im = lambda n: os.path.join(IMG, n)

TAG = f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">WAIT FOR #5</div>'

slides = []
# 1. HOOK COVER
slides.append(page(1, photo_bg(im("blue.jpg"), pos="center 30%", darken=0.05, zoom=1.15), f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,1,10,.55) 70%,rgba(4,1,10,.75) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:740px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.9;">
 <div style="font-size:118px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;">This planet</div>
 <div style="font-size:138px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;">rains glass</div>
 <div style="font-size:128px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;">sideways?!</div></div>
{TAG}"""))

# 2-6. FACTS
slides.append(fact(2, 1, "Blue sunsets<br>on Mars",
    "On the Red Planet, sunsets glow<span class='big'>BLUE</span>Fine Martian dust lets blue light through best near the Sun.",
    photo_bg(im("mars_c.jpg"), pos="center", darken=0.0), title_top=470))
slides.append(fact(3, 2, "A storm bigger<br>than Earth",
    "Jupiter's Great Red Spot is one giant storm<span class='big'>WIDER THAN EARTH</span>and it's been raging for <b>150+ years</b>.",
    photo_bg(im("grs2.jpg"), pos="center 40%", darken=0.15), title_top=470))
slides.append(fact(4, 3, "Neptune's<br>looong year",
    "One year on Neptune lasts about<span class='big'>165 EARTH YEARS</span>Found in <b>1846</b>, it finished its first lap only in <b>2011</b>.",
    photo_bg(im("nep.jpg"), pos="center 35%", darken=0.1, zoom=1.1), title_top=470))
slides.append(fact(5, 4, "The Sun is<br>basically it",
    "Our Sun holds about<span class='big'>99.8% OF THE MASS</span>in the whole solar system. The planets? <b>Crumbs.</b>",
    photo_bg(im("sun2.jpg"), pos="center 35%", darken=0.1, zoom=1.1), title_top=470))
slides.append(fact(6, 5, "It rains<br>glass",
    "On planet HD 189733b, glass may rain<span class='big'>SIDEWAYS</span>in winds of about <b>8,700 km/h</b>, 7x the speed of sound.",
    photo_bg(im("blue.jpg"), pos="62% 45%", darken=0.15, zoom=1.5), title_top=470))

# 7. CTA
slides.append(page(7, photo_bg(im("blue.jpg"), pos="center 30%", darken=0.5, zoom=1.15), f"""
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">shocked</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">you most?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who<br>thinks they know space 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">Comment your number below 👇</div></div>
"""))


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, html in enumerate(slides, 1):
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/reel_space_{i}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
