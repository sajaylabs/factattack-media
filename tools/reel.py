import subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
import os
DUR = [float(x) for x in os.environ.get("DUR", "2.2,4,4,4,4,4,3").split(",")]
XF = 0.25  # crossfade seconds
prefix = sys.argv[1] if len(sys.argv) > 1 else "space_facts"
out = sys.argv[2] if len(sys.argv) > 2 else "space_facts_reel.mp4"
audio = sys.argv[3] if len(sys.argv) > 3 else None

def prep(i):
    fg = Image.open(f"{prefix}_{i}.png").convert("RGB")
    bg = fg.resize((int(1350 * 1920 / 1350 * 1080 / 1080 * 1.42), 1920))
    bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    return fg, bg

N = len(DUR)  # number of slides = number of durations (7 for 5-fact Reels, fewer for short formats)
slides = [prep(i) for i in range(1, N + 1)]
# optional answer-reveal frames ({prefix}_{i}b.png) swapped in REVEAL seconds into a slide (quiz Reels)
REVEAL = float(os.environ.get("REVEAL", "4.0"))
reveals = {i - 1: Image.open(f"{prefix}_{i}b.png").convert("RGB") for i in range(1, N + 1) if os.path.exists(f"{prefix}_{i}b.png")}
MASK = Image.new("L", (1080, 1350), 255)
from PIL import ImageDraw
_d = ImageDraw.Draw(MASK)
for y in range(45):
    v = int(255 * (y / 45) ** 1.2)
    _d.line([(0, y), (1080, y)], fill=v)
    _d.line([(0, 1349 - y), (1080, 1349 - y)], fill=v)

def frame(idx, t, d):
    fg, bg = slides[idx]
    if idx in reveals and t >= REVEAL:
        a = min(1.0, (t - REVEAL) / 0.15)
        fg = Image.blend(fg, reveals[idx], a) if a < 1 else reveals[idx]
    p = t / d
    z = 1.0 + 0.07 * p  # slow push-in
    fw, fh = int(1080 * z), int(1350 * z)
    big = fg.resize((fw, fh), Image.BILINEAR)
    # crop back to 1080 wide (zoom into centre), keep full height growth up to 1350*z but cap
    cx = (fw - 1080) // 2
    cy = (fh - 1350) // 2
    big = big.crop((cx, cy, cx + 1080, cy + 1350))
    f = bg.copy()
    f.paste(big, (0, 285), MASK)
    # punchy entrance: brief brightness pop in the first 0.15s
    if t < 0.15 and idx > 0:
        f = ImageEnhance.Brightness(f).enhance(1.0 + (0.15 - t) / 0.15 * 0.6)
    return f

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    *(["-i", audio] if audio else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]), "-shortest",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
    "-movflags", "+faststart", out], stdin=subprocess.PIPE)

for idx, d in enumerate(DUR):
    n = int(d * FPS)
    for k in range(n):
        t = k / FPS
        f = frame(idx, t, d)
        if idx + 1 < len(DUR) and t > d - XF:
            a = (t - (d - XF)) / XF
            f = Image.blend(f, frame(idx + 1, 0.0, DUR[idx + 1]), a)
        ff.stdin.write(f.tobytes())
ff.stdin.close()
ff.wait()
print("done", sum(DUR), "s")
