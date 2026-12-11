"""Fact Attack ONE-FACT SHOCK Reel builder (Fri 2026-12-11): Saturn's rings are only ~10 m thick — real NASA imagery.
(Canva generate-image was erroring again, so a space fact was chosen to suit NASA photos.)

3 slides, built to loop: (1) hook shock line, (2) why/how in big type, (3) payoff + send line, ending on the
edge-on "vanishing" ring that leads back into the full ringed Saturn of slide 1.
Images in $IMG (all NASA/JPL): PIA06193.jpg (Cassini global Saturn portrait, 2004), PIA11640.jpg (Cassini: rings edge-on
as a thin line across Saturn, 2009 equinox).
Run: cd tools && IMG=... OUT=... python3 shock.py ; then DUR="2.5,8,3" python3 reel.py $OUT/reel_shock out.mp4 music.wav
Reusable: shock_cover(bg, lines, tag), explain(i, title, body, bg), payoff(i, bg, lines, send) — any one-fact shock.
"""
import asyncio, os
os.environ["REEL"] = "1"
from render2 import page, P, O, Y, W, H
from photos import photo_bg
from playwright.async_api import async_playwright

IMG = os.environ.get("IMG", "/home/claude/fa/img")
OUT = os.environ.get("OUT", "/home/claude/fa")
PREFIX = os.environ.get("PREFIX", "reel_shock")
im = lambda n: os.path.join(IMG, n)
SHADE = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(4,1,10,.55) 68%,rgba(4,1,10,.8) 100%)"></div>'
HEAD = "position:absolute;left:56px;right:56px;transform:rotate(-3deg);font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-4px;line-height:.92;"


def pill(text):
    return f'<div style="position:absolute;right:60px;bottom:70px;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:40px;padding:12px 30px;border-radius:50px;box-shadow:6px 6px 0 {O};">{text}</div>'


def lines_html(lines):
    cols = ["#fff", Y, O]
    sh = [f"6px 6px 0 {P}", f"7px 7px 0 {P}", "7px 7px 0 #000"]
    return "".join(f'<div style="font-size:{fs}px;color:{cols[k % 3]};text-shadow:{sh[k % 3]},0 0 30px #000;white-space:nowrap;">{t}</div>'
                   for k, (t, fs) in enumerate(lines))


def shock_cover(bg, lines, tag, top=760):
    return page(1, bg, SHADE + f'<div style="{HEAD}top:{top}px;">{lines_html(lines)}</div>' + pill(tag))


def explain(i, title, body, bg, title_top=300):
    return page(i, bg, f'''<div class="title" style="top:{title_top}px;font-size:100px;">{title}</div>
<div class="card" style="font-size:44px;line-height:1.25;">{body}</div>''')


def payoff(i, bg, lines, send, top=300):
    return page(i, bg, f'''<div style="{HEAD}top:{top}px;">{lines_html(lines)}</div>
<div style="position:absolute;left:60px;right:60px;bottom:110px;text-align:center;">
 <div style="display:inline-block;background:{Y};color:#000;font-weight:900;font-style:italic;font-size:54px;padding:16px 40px;border-radius:12px;box-shadow:10px 10px 0 {O};">SAVE IT. SHARE IT.</div>
 <div style="margin-top:40px;font-weight:700;font-size:38px;text-shadow:0 2px 10px #000;">{send}</div></div>''')


SAT = photo_bg(im("PIA06193.jpg"), pos="50% 22%", darken=0.0, size="175% auto")
slides = [
    shock_cover(SAT, [("Saturn's rings", 108), ("are only", 130), ("10 m thick?!", 150)], "NASA SAYS SO 🪐"),
    explain(2, "282,000 km<br>long. 10 m tall.",
            "The rings stretch up to <b>282,000 km</b> from Saturn, but the main rings are usually only about <b>10 metres</b> tall."
            "<span class='big'>FOR THEIR SIZE: THINNER THAN PAPER</span>",
            photo_bg(im("PIA06193.jpg"), pos="12% 42%", darken=0.05, size="300% auto")),
    payoff(3, photo_bg(im("PIA11640.jpg"), pos="center 30%", darken=0.1, size="cover"),
           [("Edge-on,", 104), ("they almost", 116), ("vanish 👀", 140)],
           "Earth saw it in March 2025.<br>Send this to someone who won't believe it 👀", top=590),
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
