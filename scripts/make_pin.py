#!/usr/bin/env python3
"""Render a 1000x1500 Pinterest pin image for a post. Usage: make_pin.py _posts/FILE.md OUT.png [0|1|2]
Layout: title, subtitle and a "what's inside" card built from the post's numbered pick headings."""
import re, sys, hashlib, pathlib
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).parent
PALETTES = [("#1f3b2d", "#e9dcc3", "#c9a46a"), ("#23344a", "#e6eef5", "#e08a3c"),
            ("#3b2a1f", "#f1e6d6", "#7fa36b"), ("#2b2d42", "#edf2f4", "#ef8354")]
def fm(path):
    t = pathlib.Path(path).read_text()
    m = re.match(r"---\n(.*?)\n---", t, re.S).group(1)
    get = lambda k: (re.search(rf'^{k}:\s*"?(.*?)"?\s*$', m, re.M) or [None, ""])[1]
    return get("pin_title") or get("title"), get("pin_text"), t
def picks(text):
    """'### 3. Brand Model — best for X' -> 'Best for X'; headings without a dash keep their name."""
    out = []
    for h in re.findall(r"^### \d+\.\s*(.+?)\s*$", text, re.M):
        s = re.split(r"\s+[—–]\s+", h, maxsplit=1)[-1]
        out.append(s[:1].upper() + s[1:])
    return out
def wrap(draw, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
def main(post, out, variant="0"):
    title, sub, text = fm(post)
    items = picks(text)
    v = int(variant)
    if v == 1: sub = "Researched picks + who should skip each one"
    if v == 2: title, sub = sub or title, title
    bg, fg, accent = PALETTES[(int(hashlib.md5(title.encode()).hexdigest(), 16) + v) % len(PALETTES)]
    W, H = 1000, 1500
    serif = lambda n: ImageFont.truetype(str(HERE / "fonts/DejaVuSerif-Bold.ttf"), n)
    sans = lambda n: ImageFont.truetype(str(HERE / "fonts/DejaVuSans.ttf"), n)
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    # simple mountain silhouette
    d.polygon([(0, 1250), (260, 1060), (420, 1160), (640, 1000), (1000, 1230), (1000, 1500), (0, 1500)], fill=accent)
    d.polygon([(0, 1360), (330, 1240), (560, 1330), (800, 1220), (1000, 1340), (1000, 1500), (0, 1500)], fill=fg)
    size = 92
    while size > 60 and len(wrap(d, title, serif(size), W - 140)) > 4: size -= 6
    y = 90
    for line in wrap(d, title, serif(size), W - 140):
        d.text((70, y), line, font=serif(size), fill=fg); y += int(size * 1.22)
    d.rectangle([70, y + 16, 230, y + 26], fill=accent); y += 58
    for line in wrap(d, sub, sans(42), W - 140):
        d.text((70, y), line, font=sans(42), fill=fg); y += 56
    y += 34
    # "what's inside" card: as many picks as fit
    f, room = sans(40), 1180 - y
    rows = [s for s in items if d.textlength(s, font=f) <= W - 290][:max(0, min(5, (room - 50) // 66))]
    if len(rows) >= 3:
        h = 50 + 66 * len(rows)
        d.rounded_rectangle([60, y, W - 60, y + h], 28, fill=fg)
        for i, s in enumerate(rows):
            d.text((100, y + 34 + 66 * i), "✓", font=f, fill=accent)
            d.text((160, y + 34 + 66 * i), s, font=f, fill=bg)
    label = f"{len(items)} picks compared" if len(rows) >= 3 else "Read the guide"
    d.text((W / 2, 1385), label, font=serif(46), fill=bg, anchor="mm")
    d.text((W / 2, 1450), "TRAILHEAD PICKS", font=sans(34), fill=bg, anchor="mm")
    im.save(out, optimize=True)
if __name__ == "__main__":
    main(*sys.argv[1:4])
