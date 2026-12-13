"""Fact Attack WORLD HISTORY 5-fact Reel (Sun 2026-12-13): 5 famous landmarks with history twists.
Hook: "The Statue of Liberty was BROWN?!" — all backgrounds are real Wikimedia Commons photos (no Canva AI).
Images in $IMG (Commons 1920px thumbs):
  lib3.jpg  I lift my lamp beside the golden door (Unsplash) — Zoltan Kovacs, CC0
  eif1.jpg  Eiffel Tower blue skies (Unsplash) — Pedro Gandra, CC0
  pis1.jpg  Torre di Pisa, pisa, italy (Unsplash) — davide ragusa, CC0
  mp1.jpg   80 - Machu Picchu - Juin 2009 - edit — Martin St-Amant (S23678), CC BY-SA 3.0
  ben1.jpg  Big Ben, London, United Kingdom (Unsplash ntg5aR7g7kQ) — Samuel Zeller, CC0
  lib1.jpg  Lady Liberty under a blue sky (cropped) — Mcj1800, CC BY-SA 4.0
Run: cd tools && IMG=... OUT=... python3 history_landmarks.py ; then DUR="1.5,5,5,5,5,5,3" python3 reel.py $OUT/reel_hist out.mp4 music.wav
Commons downloads: send a User-Agent WITH contact info (a URL), else upload.wikimedia.org answers 429 "robot policy".
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, fact, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

# (same as shock.py, copied because importing shock.py renders its Saturn slides)
SHADE = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,1,10,.55) 68%,rgba(4,1,10,.8) 100%)"></div>'
HEAD = "position:absolute;left:56px;right:56px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;"


def lines_html(lines):
    cols = ["#fff", Y, O]
    sh = [f"6px 6px 0 {P}", f"7px 7px 0 {P}", "7px 7px 0 #000"]
    return "".join(f'<div style="font-size:{fs}px;color:{cols[k % 3]};text-shadow:{sh[k % 3]},0 0 30px #000;white-space:nowrap;">{t}</div>'
                   for k, (t, fs) in enumerate(lines))

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
PREFIX = os.environ.get("PREFIX", "reel_hist")
im = lambda n: os.path.join(IMG, n)


def cover(bg, lines, tag, top=780):
    return page(1, bg, SHADE + f'<div style="{HEAD}top:{top}px;">{lines_html(lines)}</div>'
                + f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">{tag}</div>')


def cta(bg, send, prompt):
    return page(7, bg, f"""<div style="position:absolute;inset:0;background:rgba(4,1,10,.35)"></div>
<div style="position:absolute;left:60px;right:60px;top:330px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-3px;line-height:.9;">
 <div style="font-size:120px;color:#fff;text-shadow:6px 6px 0 {P};">Which one</div>
 <div style="font-size:180px;color:{O};text-shadow:8px 8px 0 #000;">broke</div>
 <div style="font-size:130px;color:{Y};text-shadow:6px 6px 0 {P};">your brain?</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:58px;padding:18px 44px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:44px;font-weight:700;font-size:40px;text-shadow:0 2px 10px #000;">{send}</div>
 <div style="margin-top:14px;font-weight:800;font-size:34px;color:{Y};text-shadow:0 2px 10px #000;">{prompt}</div></div>""")


LIB = lambda d=0.05: photo_bg(im("lib3.jpg"), pos="74% 0%", darken=d, size="auto 100%")
slides = [
    cover(LIB(), [("The Statue of", 112), ("Liberty was", 124), ("BROWN?!", 190)], "WAIT FOR #5", top=800),
    fact(2, 1, "Eiffel<br>Tower", "Built in <b>1889</b> with only a <b>20-year permit</b>. Its job as a giant <b>radio antenna</b> saved it."
         "<span class='big'>IT WAS MEANT TO BE TEMPORARY</span>",
         photo_bg(im("eif1.jpg"), pos="center 20%", darken=0.05), num_top=200, title_top=440),
    fact(3, 2, "Leaning<br>Tower", "It started leaning in <b>1178</b>, after just 2 floors. They kept building anyway."
         "<span class='big'>FINISHED 199 YEARS LATER</span>",
         photo_bg(im("pis1.jpg"), pos="center", darken=0.05), num_top=200, title_top=440),
    fact(4, 3, "Machu<br>Picchu", "Built around <b>1450</b> for Inca ruler Pachacuti, while Gutenberg's <b>printing press</b> was taking off in Europe."
         "<span class='big'>SAME ERA. WILD.</span>",
         photo_bg(im("mp1.jpg"), pos="40% center", darken=0.05), num_top=200, title_top=440),
    fact(5, 4, "Big Ben", "<b>Big Ben</b> is the giant <b>bell</b> inside. The tower itself is <b>Elizabeth Tower</b> (renamed in 2012)."
         "<span class='big'>BIG BEN = THE BELL</span>",
         photo_bg(im("ben1.jpg"), pos="center 15%", darken=0.05), num_top=200, title_top=470),
    fact(6, 5, "Lady<br>Liberty", "Unveiled in <b>1886</b> shiny <b>copper-brown</b>, like a new coin. Air and rain slowly coated it green."
         "<span class='big'>FULLY GREEN BY ~1920</span>",
         photo_bg(im("lib1.jpg"), pos="center 25%", darken=0.05), num_top=200, title_top=440),
    cta(LIB(0.3), "Send this to the friend who<br>thinks they know history 👀", "Comment your number below 👇"),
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
