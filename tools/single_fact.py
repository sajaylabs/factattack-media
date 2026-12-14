"""single_fact.py — BRIGHT SINGLE-FACT Reel renderer (Fact Attack, from 14 Dec 2026).

Full-screen 1080x1920, 30 fps, 3 beats (hook / why / payoff) over one real-looking photo
that slowly pushes in and drifts. Solid rounded cards with offset shadows, Montserrat Black Italic.

Usage:
  python3 single_fact.py spec.json out_silent.mp4 [--stills stills.png]
spec.json:
{
 "bg": "bg.jpg", "dur": [3,5,2],
 "hook":   [["AN OCTOPUS", 84, "ink"], ["HAS", 84, "ink"], ["3 HEARTS?!", 150, "purple"]],
 "why":    [["2 HEARTS", 115, "purple"], ["PUMP BLOOD TO ITS GILLS", 56, "ink"], ["+", 70, "orange"], ...],
 "source": "Sources: Smithsonian, PBS Nature",
 "payoff": [["AND ITS BLOOD", 70, "white"], ["IS BLUE", 170, "yellow"]],
 "pill":   "Send this to someone who won't believe it"
}
"""
import json, sys, subprocess, math, os, glob
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

W, H, FPS = 1080, 1920, 30
C = dict(purple=(132, 17, 214), orange=(246, 49, 4), yellow=(236, 220, 5), ink=(20, 20, 43), white=(255, 255, 255))

def _font_path(italic=True):
    pats = ["/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat-Italic[wght].ttf"] if italic else \
           ["/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"]
    pats += glob.glob(os.path.join(os.path.dirname(__file__), "fonts", "Montserrat-Italic*.ttf" if italic else "Montserrat*.ttf"))
    for p in pats:
        if os.path.exists(p):
            return p
    raise SystemExit("Montserrat font not found (download it into tools/fonts/ from the Google Fonts repo)")

_cache = {}
def font(size, weight="Black", italic=True):
    key = (size, weight, italic)
    if key not in _cache:
        f = ImageFont.truetype(_font_path(italic), size)
        try:
            f.set_variation_by_name(f"{weight} Italic" if italic else weight)
        except Exception:
            try:
                f.set_variation_by_axes([900 if weight == "Black" else 700 if weight == "Bold" else 600])
            except Exception:
                pass
        _cache[key] = f
    return _cache[key]

def card(lines, fill, shadow, pad=56, radius=46, maxw=W - 120, gap=10, off=22):
    """lines: [[text, size, colour], ...] -> RGBA image of the card incl. offset shadow."""
    scale = 1.0
    while True:
        rows = []
        for t, s, col in lines:
            f = font(max(20, int(s * scale)))
            bb = f.getbbox(t)
            rows.append((t, f, C[col] if isinstance(col, str) else col, bb))
        tw = max(bb[2] - bb[0] for *_, bb in rows)
        if tw + 2 * pad + off <= maxw or scale < 0.4:
            break
        scale *= 0.95
    th = sum(bb[3] - bb[1] for *_, bb in rows) + gap * (len(rows) - 1)
    cw, ch = tw + 2 * pad, th + 2 * pad
    im = Image.new("RGBA", (cw + off, ch + off), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([off, off, off + cw, off + ch], radius, fill=C[shadow] + (255,))
    d.rounded_rectangle([0, 0, cw, ch], radius, fill=C[fill] + (255,))
    y = pad
    for t, f, col, bb in rows:
        w = bb[2] - bb[0]
        d.text(((cw - w) / 2 - bb[0], y - bb[1]), t, font=f, fill=col)
        y += bb[3] - bb[1] + gap
    return im

def pill(text, size, fg, bg, pad=(30, 16)):
    f = font(size); bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + 2 * pad[0], bb[3] - bb[1] + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=C[bg] + (255,))
    d.text((pad[0] - bb[0], pad[1] - bb[1]), text, font=f, fill=C[fg]); return im

def logo():
    f = font(46); a, b = "FACT ", "ATTACK"
    wa = f.getlength(a); wb = f.getlength(b); bb = f.getbbox("FACTATTACK")
    h = bb[3] - bb[1] + 32; w = int(wa + wb + 56)
    top = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(255, 255, 255, 245))
    d.text((28, 16 - bb[1]), a, font=f, fill=C["purple"]); d.text((28 + wa, 16 - bb[1]), b, font=f, fill=C["orange"])
    handle = pill("@factattack_in", 28, "ink", "white", (22, 10))
    im = Image.new("RGBA", (max(w, handle.width), h + 12 + handle.height), (0, 0, 0, 0))
    im.alpha_composite(top, (0, 0)); im.alpha_composite(handle, (6, h + 12)); return im

def num_pill(n):
    """Top-right series pill: 'FACT' in ink, '#N' in purple (A6, from 14 Dec 2026)."""
    f = font(40); a, b = "FACT ", f"#{n}"
    wa = f.getlength(a); wb = f.getlength(b); bb = f.getbbox("FACT#0123456789")
    h = bb[3] - bb[1] + 32; w = int(wa + wb + 56)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(255, 255, 255, 245))
    d.text((28, 16 - bb[1]), a, font=f, fill=C["ink"]); d.text((28 + wa, 16 - bb[1]), b, font=f, fill=C["purple"])
    return im

def outlined(text, size):
    f = font(size, "SemiBold", italic=False); bb = f.getbbox(text)
    im = Image.new("RGBA", (bb[2] - bb[0] + 12, bb[3] - bb[1] + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((6 - bb[0], 6 - bb[1]), text, font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(20, 20, 43))
    return im

def prep_bg(path):
    im = Image.open(path).convert("RGB")
    im = ImageEnhance.Brightness(im).enhance(1.05); im = ImageEnhance.Color(im).enhance(1.10)
    base_w, base_h = int(W * 1.16), int(H * 1.16)          # room for push-in + drift
    s = max(base_w / im.width, base_h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x0, y0 = (im.width - base_w) // 2, (im.height - base_h) // 2
    return np.array(im.crop((x0, y0, x0 + base_w, y0 + base_h)))

def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def pop(t, dur=0.35):
    if t <= 0: return 0.6
    if t >= dur: return 1.0
    p = t / dur
    return 0.6 + 0.45 * ease_out(p / 0.7) if p < 0.7 else 1.05 - 0.05 * ease_out((p - 0.7) / 0.3)

def place(frame, im, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.01: return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        a = np.array(im); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); im = Image.fromarray(a)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def render(spec, out, stills=None):
    d1, d2, d3 = spec.get("dur", [3, 5, 2]); T = d1 + d2 + d3
    base = prep_bg(spec["bg"]); bh, bw = base.shape[:2]
    fade = np.zeros((H, 1, 1), np.float32); fade[:200, 0, 0] = np.linspace(0.55, 0, 200)
    hook = card(spec["hook"], "yellow", "purple")
    why = card(spec["why"], "white", "orange")
    pay = card(spec["payoff"], "orange", "purple")
    pl = pill(spec.get("pill", "Send this to someone who won't believe it"), 40, "ink", "white", (34, 18))
    fol = pill(spec.get("follow", "FOLLOW FOR A NEW FACT DAILY \u00b7 7 PM"), 34, "white", "purple", (30, 16))
    npill = num_pill(spec["num"]) if spec.get("num") else None
    lg = logo(); src = outlined(spec.get("source", ""), 34) if spec.get("source") else None
    CY = int(H * spec.get("cy", 0.55))   # card centre; raise it (e.g. 0.42) when the subject sits low in the photo

    def frame_at(t):
        z = 1.0 + 0.10 * t / T
        dx = 22 * math.sin(2 * math.pi * t / T); dy = 14 * math.cos(2 * math.pi * t / T)
        s = z * W / (bw / 1.16)                       # bg pixels -> frame pixels
        M = np.float32([[s, 0, W / 2 - s * (bw / 2 + dx)], [0, s, H / 2 - s * (bh / 2 + dy)]])
        bg = cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        bg = (bg * (1 - fade) + 255 * fade).astype(np.uint8)
        fr = Image.fromarray(bg).convert("RGBA")
        fr.alpha_composite(lg, (60, 60))
        if npill:                                     # FACT #N, level with the logo pill, whole Reel
            ltop = font(46).getbbox("FACTATTACK"); lh = ltop[3] - ltop[1] + 32
            fr.alpha_composite(npill, (W - 60 - npill.width, 60 + (lh - npill.height) // 2))
        if t < d1:                                    # HOOK
            out_p = ease_out((t - (d1 - 0.3)) / 0.3) if t > d1 - 0.3 else 0
            place(fr, hook, W / 2, CY - 420 * out_p, pop(t), 1 - out_p)
        elif t < d1 + d2:                             # WHY
            tt = t - d1; in_p = ease_out(tt / 0.3)
            out_p = ease_out((tt - (d2 - 0.25)) / 0.25) if tt > d2 - 0.25 else 0
            place(fr, why, W / 2, CY + 260 * (1 - in_p) - 420 * out_p, 1.0, in_p * (1 - out_p))
            if src: place(fr, src, W / 2, H - 250, 1.0, in_p * (1 - out_p))
        else:                                         # PAYOFF
            tt = t - d1 - d2; sc = pop(tt)
            place(fr, pay, W / 2, CY - 40, sc, min(1, tt / 0.12))
            py = CY - 40 + pay.height * sc / 2 + 70
            place(fr, pl, W / 2, py, 1.0, ease_out((tt - 0.2) / 0.3))
            place(fr, fol, W / 2, py + pl.height / 2 + 24 + fol.height / 2, 1.0, ease_out((tt - 0.35) / 0.3))
        return fr.convert("RGB")

    if stills:
        ts = [0.1, 0.5, 2.5, 3.4, 6.0, 8.6, 9.8]
        ims = [frame_at(min(t, T - 0.01)).resize((270, 480)) for t in ts]
        sheet = Image.new("RGB", (270 * len(ims), 480), "white")
        for i, im in enumerate(ims): sheet.paste(im, (270 * i, 0))
        sheet.save(stills); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(round(T * FPS))):
        p.stdin.write(frame_at(i / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    stills = sys.argv[sys.argv.index("--stills") + 1] if "--stills" in sys.argv else None
    render(spec, sys.argv[2], stills)
