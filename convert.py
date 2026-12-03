import os, io, sys
from PIL import Image
BASE = "/workspace/ds-repo"
def convert(path):
    if path.lower().endswith(".webp") or not path.lower().endswith((".png",".jpg",".jpeg")): return None
    out = os.path.splitext(path)[0] + ".webp"
    if os.path.exists(out): return "skip"
    im = Image.open(path); im.load()
    if im.width > 16383 or im.height > 16383:
        print("OVERSIZE-KEEP-PNG", path[-40:], im.size, flush=True)
        return "oversize"
    has_alpha = im.mode in ("RGBA","LA","PA") or (im.mode == "P" and "transparency" in im.info)
    buf = io.BytesIO()
    if has_alpha:
        im.save(buf, "WEBP", lossless=True, method=4)
    elif "PAPERCUT" in path.upper():
        im.save(buf, "WEBP", quality=95, method=4)
    else:
        im.save(buf, "WEBP", quality=90, method=4)
    data = buf.getvalue()
    if len(data) >= os.path.getsize(path):
        return "kept-png"
    open(out, "wb").write(data)
    return f"{os.path.getsize(path)//1024}KB -> {len(data)//1024}KB"
pack = sys.argv[1]
n = 0
for dp, dn, fn in os.walk(os.path.join(BASE, pack)):
    for f in sorted(fn):
        r = convert(os.path.join(dp, f))
        if r and r != "skip":
            print(pack, f[-38:], r, flush=True); n += 1
print("DONE", pack, n, flush=True)
