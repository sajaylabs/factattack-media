"""Fact Attack QUIZ Reel, vol 3 (Wed 2026-12-09): Planet Earth quiz, real NASA imagery
(the Canva AI image tool was erroring all day, so every slide uses NASA Image Library photos).

Images in $IMG: cover.jpg (GSFC_20171208_Archive_e000911 Thurston Island peaks, Antarctica),
plankton.jpg (GSFC_20171208_Archive_e001418 N. Atlantic phytoplankton bloom), sahara.jpg (sts054-152-189 Murzuk Sand Sea),
andes.jpg (iss058e000188 Andes from ISS), earth.jpg (GSFC_20171208_Archive_e002130 Blue Marble East),
antarctica.jpg (GSFC_20171208_Archive_e001267 Antarctica mosaic).
Run: cd tools && IMG=... OUT=... python3 quiz3.py ; then DUR="1.5,5,5,5,5,5,3" REVEAL=2.8 python3 reel.py $OUT/reel_quiz out.mp4 music.wav
Reusable: photo quiz = qpage(i, photo_bg(path), n, title, question, opts, correct_idx, reveal_or_None) from quiz.py.
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, P, O, Y, W, H
from quiz import qpage
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
PREFIX = os.environ.get("PREFIX", "reel_quiz")
im = lambda n: os.path.join(IMG, n)
YB = "<b style='color:#ECDC05'>{}</b>".format

TAG = (f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;'
       f'font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">CAN YOU GET 5/5?</div>')


def cover():
    return page(1, photo_bg(im("cover.jpg"), pos="center 55%", darken=0.0), f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(4,1,10,.55) 68%,rgba(4,1,10,.8) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:610px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;">
 <div style="font-size:112px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;white-space:nowrap;">Earth's biggest</div>
 <div style="font-size:150px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;">desert</div>
 <div style="font-size:150px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;">is ICE?!</div></div>
{TAG}""")


def cta():
    return page(7, photo_bg(im("cover.jpg"), pos="center 55%", darken=0.5), f"""
<div style="position:absolute;left:60px;right:60px;top:320px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">What did</div>
 <div style="font-size:170px;color:{O};text-shadow:8px 8px 0 #000;">you</div>
 <div style="font-size:170px;color:{Y};text-shadow:6px 6px 0 {P};">score?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:48px;padding:18px 36px;border-radius:12px;box-shadow:10px 10px 0 {O};white-space:nowrap;">COMMENT YOUR SCORE 👇</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who<br>thinks they know geography 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">Save it. Share it.</div></div>
""")


QS = [
    (photo_bg(im("plankton.jpg"), pos="center 40%", darken=0.1), "Breathe<br>in",
     f"Where does about {YB('HALF')} of Earth's oxygen come from?",
     ["Amazon", "Ocean plankton", "Indian forests", "Grasslands"], 1, "OCEAN PLANKTON 🌊"),
    (photo_bg(im("sahara.jpg"), pos="center 35%", darken=0.1), "Sahara<br>flashback",
     f"About 8,000 years ago, the {YB('Sahara')} was…",
     ["An ice sheet", "Green + lakes", "Under the sea", "Same desert"], 1, "GREEN! Lakes + grassland 🌿"),
    (photo_bg(im("andes.jpg"), pos="25% center", darken=0.1), "Closest<br>to space",
     f"Which peak is the {YB('FARTHEST')} from Earth's centre?",
     ["Everest", "K2", "Chimborazo", "Kilimanjaro"], 2, "CHIMBORAZO 🏔️ Earth bulges!"),
    (photo_bg(im("earth.jpg"), pos="center 40%", darken=0.1), "Spin<br>speed",
     f"How fast is the ground at the {YB('equator')} spinning?",
     ["~100 km/h", "~460 km/h", "~1,670 km/h", "Not at all"], 2, "~1,670 KM/H 🌍 Right now!"),
    (photo_bg(im("antarctica.jpg"), pos="center", darken=0.15), "Biggest<br>desert",
     f"What is the {YB('LARGEST')} desert on Earth?",
     ["Sahara", "Gobi", "Antarctica", "Arabian"], 2, "ANTARCTICA 🧊 Super dry!"),
]


def build():
    s = {"1": cover()}
    for k, (bg, title, q, opts, c, rv) in enumerate(QS):
        i = k + 2
        s[f"{i}"] = qpage(i, bg, k + 1, title, q, opts, c, None)
        s[f"{i}b"] = qpage(i, bg, k + 1, title, q, opts, c, rv)
    s["7"] = cta()
    return s


async def main():
    slides = build()
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for key, html in slides.items():
            await pg.set_content(html)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/{PREFIX}_{key}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
