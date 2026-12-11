"""Realistic photo backgrounds for Fact Attack slides (added 6 Dec 2026).

Sources (download into a work folder, never hotlink):
  - Canva AI image (hook cover): generate-image -> create-design (full-bleed, no text) -> export jpg -> curl the URL.
  - NASA Image and Video Library: nasa_search(query) -> nasa_download(nasa_id, path)   (space topics)
  - Fallback: render2.py illustrated scenes.
photo_bg(path) returns the HTML background layer to pass as `bg` to render2.page()/fact().
"""
import base64, json, subprocess, urllib.parse, os
from render2 import W, H


def _curl(url, out=None, headers=()):
    cmd = ["curl", "-sfL", "-m", "60"] + sum([["-H", h] for h in headers], []) + ([ "-o", out] if out else []) + [url]
    r = subprocess.run(cmd, capture_output=True, text=out is None)
    if r.returncode:
        raise RuntimeError(f"download failed ({r.returncode}): {url}")
    return r.stdout


def nasa_search(query, n=10):
    """Return [(nasa_id, title, description)] for NASA images matching query."""
    d = json.loads(_curl("https://images-api.nasa.gov/search?media_type=image&q=" + urllib.parse.quote(query)))
    return [(it["data"][0]["nasa_id"], it["data"][0].get("title", ""), it["data"][0].get("description", "")[:160])
            for it in d["collection"]["items"][:n]]


def nasa_download(nasa_id, path):
    """Download the large (or original) jpg for a NASA image id."""
    d = json.loads(_curl(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(nasa_id)}"))
    hrefs = [i["href"].replace("http://", "https://") for i in d["collection"]["items"]]
    for key in ("~large.jpg", "~orig.jpg", "~medium.jpg"):
        for h in hrefs:
            if h.endswith(key):
                _curl(urllib.parse.quote(h, safe=":/~"), path)
                return path
    raise RuntimeError(f"no jpg for {nasa_id}")


def photo_bg(path, pos="center", darken=0.25, zoom=1.0, size="cover"):
    """Full-bleed photo with top/bottom dark fades + vignette so logo, title and card stay readable."""
    ext = os.path.splitext(path)[1].lstrip(".").replace("jpg", "jpeg") or "jpeg"
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    return f'''<div class="abs" style="inset:0;background:url(data:image/{ext};base64,{b64}) {pos}/{size} no-repeat;background-color:#000;transform:scale({zoom});"></div>
<div class="abs" style="inset:0;background:rgba(0,0,0,{darken});"></div>
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(4,1,10,.85) 0%,rgba(4,1,10,0) 22%,rgba(4,1,10,0) 52%,rgba(4,1,10,.9) 100%);"></div>
<div class="abs" style="inset:0;box-shadow:inset 0 0 220px 60px rgba(0,0,0,.75);"></div>'''
