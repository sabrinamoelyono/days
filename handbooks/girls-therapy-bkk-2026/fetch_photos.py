"""Fetch one photo per venue from its Time Out Bangkok listing into img/venues/<slug>.jpg.

Run:  python3 fetch_photos.py && python3 build.py && node render.js
Needs www.timeout.com and media.timeout.com reachable. Venues without a Time Out page are
listed at the end; add those photos by hand (same file name). Photos are Time Out's / the
venues' — clear rights before the guide goes to customers.
"""
import io
import re
import subprocess
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
OUT = HERE / "img" / "venues"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

# guide slug -> Time Out Bangkok paths to try (first that has an og:image wins)
SOURCES = {
    "messenger-service": ["bars/messengerservice-bar", "th/bars/messengerservice-bar"],
    "find-the-locker-room": ["bars/find-the-locker-room"],
    "tichuca-rooftop-bar": ["bars/tichuca", "bars/tichuca-rooftop-bar"],
    "rabbit-hole": ["bars/rabbit-hole"],
    "bar-335": ["bars/bar-335"],
    "havana-social": ["bars/havana-social"],
    "abandoned-mansion": ["bars/abandoned-mansion", "restaurants/abandoned-mansion"],
    "aether": ["bars/aether", "nightlife/aether"],
    "teens-of-thailand": ["bars/teens-of-thailand"],
    "g-o-d": ["bars/g-o-d"],
    "hex-bar": ["bars/hex-bar"],
    "clutch": ["bars/clutch-bar"],
    "smalls": ["bars/smalls"],
    "mod-kaew": ["bars/mod-kaew", "restaurants/mod-kaew"],
    "yayyyyy-record-bar": ["bars/yayyyyy-record-bar"],
    "aftersun-listening-bar": ["bars/aftersun-listening-bar"],
    "don-t-open-the-fridge": ["bars/dont-open-the-fridge", "bars/don-t-open-the-fridge"],
    "dry-wave-cocktail": ["bars/dry-wave-cocktail-studio", "bars/dry-wave"],
    "muin": ["bars/muin", "restaurants/muin"],
    "supanniga-eating-room": ["restaurants/supanniga-eating-room"],
    "lim-lao-sar": ["restaurants/lim-lao-sar"],  # not lim-lao-ngow: that is a different shop
    "urai-braised-goose": ["restaurants/urai-braised-goose"],
    "phed-mark": ["restaurants/phed-mark"],
    "som-tum-pot": ["restaurants/som-tum-pot"],
    "banthat-thong": ["restaurants/banthat-thong-road", "things-to-do/banthat-thong-road"],
    "ega-songwat": ["restaurants/ega-songwat", "restaurants/ega"],
    "wabi-s": ["restaurants/wabis", "restaurants/wabi-s"],
    "local-boys-coffee": ["restaurants/local-boys-coffee"],
    "song-wat-coffee-roaster": ["restaurants/song-wat-coffee-roaster"],
    "matchamaru": ["restaurants/matchamaru"],
    "song-viet": ["restaurants/song-viet"],
    "such-a-small-world": ["things-to-do/such-a-small-world", "bars/such-a-small-world"],
    "ssoundnamm": ["restaurants/ssoundnamm"],
    "ravello": ["restaurants/ravello"],
}


def get(url):
    r = subprocess.run(["curl", "-sSL", "-m", "25", "-A", UA, url], capture_output=True)
    return r.stdout if r.returncode == 0 else b""


missing = []
OUT.mkdir(parents=True, exist_ok=True)
for slug, paths in SOURCES.items():
    if (OUT / f"{slug}.jpg").exists():
        continue
    img_url = None
    for p in paths:
        html = get(f"https://www.timeout.com/bangkok/{p}").decode("utf-8", "ignore")
        m = re.search(r'<meta property="og:image" content="([^"]+)"', html)
        if m and "timeout.com" in m.group(1):
            img_url = m.group(1)
            break
    data = get(img_url) if img_url else b""
    try:
        im = Image.open(io.BytesIO(data)).convert("RGB")
        im.thumbnail((1400, 1400))
        im.save(OUT / f"{slug}.jpg", quality=88)
        print("ok      ", slug)
    except Exception:
        missing.append(slug)
        print("missing ", slug)
print(f"\n{len(missing)} without a photo:", ", ".join(missing))
