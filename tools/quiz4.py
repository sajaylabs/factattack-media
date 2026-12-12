"""Fact Attack QUIZ Reel, vol 4 (Sat 2026-12-12): Human body quiz (hook: babies have MORE bones than you?!).

Canva AI images (generate-image worked twice, then kept erroring; create-design hit "quota_exceeded"), so the two
generated images were placed into a copy of an existing full-bleed Canva design via edit-design-v2 update_fill
and exported as jpg. Extra slides use crops of those two images.
Images in $IMG: cover.jpg (newborn feet in adult hands), heart.jpg (anatomical heart model),
hands.jpg / glow.jpg (crops of cover.jpg), heart_top.jpg / heart_mid.jpg (crops of heart.jpg).
Run: cd tools && IMG=... OUT=... python3 quiz4.py ; then DUR="1.5,5,5,5,5,5,3" REVEAL=2.8 python3 reel.py $OUT/reel_quiz out.mp4 music.wav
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
    return page(1, photo_bg(im("cover.jpg"), pos="center 40%", darken=0.0), f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 38%,rgba(4,1,10,.6) 66%,rgba(4,1,10,.85) 100%)"></div>
<div style="position:absolute;left:56px;right:56px;top:640px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;">
 <div style="font-size:118px;color:#fff;text-shadow:6px 6px 0 {P},0 0 30px #000;white-space:nowrap;">Babies have</div>
 <div style="font-size:136px;color:{Y};text-shadow:7px 7px 0 {P},0 0 30px #000;white-space:nowrap;">MORE bones</div>
 <div style="font-size:140px;color:{O};text-shadow:6px 6px 0 #000,0 0 30px #000;white-space:nowrap;">than you?!</div></div>
{TAG}""")


def cta():
    return page(7, photo_bg(im("cover.jpg"), pos="center 40%", darken=0.5), f"""
<div style="position:absolute;left:60px;right:60px;top:320px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">What did</div>
 <div style="font-size:170px;color:{O};text-shadow:8px 8px 0 #000;">you</div>
 <div style="font-size:170px;color:{Y};text-shadow:6px 6px 0 {P};">score?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:48px;padding:18px 36px;border-radius:12px;box-shadow:10px 10px 0 {O};white-space:nowrap;">COMMENT YOUR SCORE 👇</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">Send this to the friend who<br>thinks they know their body 👀</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">Save it. Share it.</div></div>
""")


QS = [
    (photo_bg(im("hands.jpg"), pos="center", darken=0.15), "Tiny<br>bone",
     f"Your {YB('SMALLEST')} bone is found in your…",
     ["Little toe", "Ear", "Nose", "Finger"], 1, "YOUR EAR 👂 The stapes!"),
    (photo_bg(im("heart_top.jpg"), pos="center", darken=0.1), "Heart<br>size",
     f"Your {YB('heart')} is roughly the size of your…",
     ["Thumb", "Fist", "Head", "Foot"], 1, "YOUR FIST ✊"),
    (photo_bg(im("heart_mid.jpg"), pos="center", darken=0.1), "Non-stop",
     f"About how many times does your heart beat in {YB('ONE DAY')}?",
     ["1,000", "10,000", "100,000", "10 lakh"], 2, "~1 LAKH TIMES ❤️ Every day!"),
    (photo_bg(im("glow.jpg"), pos="center", darken=0.15), "Baby<br>knees",
     f"At birth, a baby's {YB('kneecaps')} are made of…",
     ["Bone", "Cartilage", "Muscle", "Nothing"], 1, "CARTILAGE 🦵 Bone comes later"),
    (photo_bg(im("cover.jpg"), pos="center 40%", darken=0.15), "Bone<br>count",
     f"Adults have 206 bones. A {YB('NEWBORN')} has about…",
     ["100", "206", "300", "500"], 2, "~300! They fuse as you grow 🦴"),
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
