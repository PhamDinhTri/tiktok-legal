# -*- coding: utf-8 -*-
"""Ve icon app 1024x1024 bang PIL."""
from PIL import Image, ImageDraw
S = 4096
BG = (16, 24, 40)
GOLD = (232, 180, 74)
RED = (226, 59, 59)

img = Image.new("RGB", (S, S), BG)
d = ImageDraw.Draw(img)
c = S / 2
r = 0.335 * S
w = int(0.044 * S)
d.ellipse((c - r, c - r, c + r, c + r), outline=GOLD, width=w)

# mui ten phat, can quang hoc: lech phai mot chut cho can mat
h = 0.255 * S
k = 0.205 * S
cx = c + 0.016 * S
pts = [(cx - k * 0.5, c - h / 2), (cx + k, c), (cx - k * 0.5, c + h / 2)]
d.polygon(pts, fill=GOLD)

# cham do o dinh vong
rr = 0.036 * S
d.ellipse((c - rr, c - r - rr, c + rr, c - r + rr), fill=RED)

img.resize((1024, 1024), Image.LANCZOS).save(r"E:\youtube_short\tiktok_legal\icon.png", optimize=True)
print("ok")
