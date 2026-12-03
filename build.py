#!/usr/bin/env python3
"""Build entry.png: 3 December 2026 world news in one image.

One dominant scene (a tanker burning in the Strait of Hormuz) under a
huge headline, with four big-number panels below. Deterministic:
fixed geometry, no randomness, no network.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size * S)

img = Image.new("RGB", (W, H), (10, 18, 38))
d = ImageDraw.Draw(img, "RGBA")

# --- sky gradient (deep navy to ember horizon) ---
for y in range(0, 560 * S):
    t = y / (560 * S)
    r = int(10 + 90 * t * t)
    g = int(18 + 40 * t * t)
    b = int(38 + 30 * (1 - t))
    d.line([(0, y), (W, y)], fill=(r, g, b))

# sun low on horizon
d.ellipse([760 * S, 300 * S, 940 * S, 480 * S], fill=(255, 176, 66))
d.ellipse([775 * S, 315 * S, 925 * S, 465 * S], fill=(255, 199, 95))

# distant headlands framing the strait
d.polygon([(0, 470 * S), (300 * S, 400 * S), (430 * S, 470 * S), (430 * S, 560 * S), (0, 560 * S)], fill=(16, 26, 48))
d.polygon([(W, 460 * S), (700 * S, 395 * S), (590 * S, 470 * S), (590 * S, 560 * S), (W, 560 * S)], fill=(13, 22, 42))

# sea
for y in range(560 * S, 700 * S):
    t = (y - 560 * S) / (140 * S)
    d.line([(0, y), (W, y)], fill=(int(8 + 10 * t), int(30 + 14 * t), int(58 + 20 * t)))
# sun glitter path (soft, broken dashes)
for i in range(16):
    y = (572 + i * 8) * S
    wdt = (30 + i * 5) * S
    off = ((i * 37) % 23 - 11) * S
    d.line([(850 * S - wdt // 2 + off, y), (850 * S + wdt // 2 + off, y)], fill=(255, 190, 90, 70), width=3 * S)

# --- tanker (silhouette, centre-left) ---
hull_y = 585 * S
d.polygon([(180 * S, hull_y), (640 * S, hull_y), (600 * S, 640 * S), (230 * S, 640 * S)], fill=(6, 8, 14))
d.rectangle([180 * S, hull_y - 14 * S, 640 * S, hull_y], fill=(10, 12, 20))
for x in (222, 252):
    d.rectangle([x * S, hull_y - 26 * S, (x + 24) * S, hull_y - 12 * S], fill=(16, 20, 30))
d.rectangle([486 * S, hull_y - 26 * S, 540 * S, hull_y - 12 * S], fill=(16, 20, 30))
d.rectangle([560 * S, hull_y - 78 * S, 612 * S, hull_y - 12 * S], fill=(14, 17, 26))  # bridge
d.line([(586 * S, hull_y - 78 * S), (586 * S, hull_y - 104 * S)], fill=(14, 17, 26), width=4 * S)  # mast
d.rectangle([568 * S, hull_y - 70 * S, 604 * S, hull_y - 58 * S], fill=(255, 210, 110))  # lit windows
# bow wave + wake
d.polygon([(640 * S, 632 * S), (760 * S, 648 * S), (640 * S, 652 * S)], fill=(190, 220, 240, 160))
d.polygon([(180 * S, 632 * S), (60 * S, 650 * S), (180 * S, 654 * S)], fill=(170, 205, 230, 120))

# fire amidships: wavy layered flames with a faint halo
d.ellipse([215 * S, 328 * S, 515 * S, 588 * S], fill=(255, 122, 32, 16))
d.ellipse([250 * S, 368 * S, 480 * S, 588 * S], fill=(255, 130, 36, 14))
def flame(cx, base, wdt, hgt, color, lean=0):
    pts = []
    steps = 14
    for i in range(steps + 1):  # left edge up
        t = i / steps
        x = cx - wdt * (1 - t) ** 0.7 + lean * t * t + (6 if i % 3 == 0 else -4) * (1 - t)
        pts.append((x * S, (base - hgt * t) * S))
    for i in range(steps, -1, -1):  # right edge down
        t = i / steps
        x = cx + wdt * (1 - t) ** 0.7 + lean * t * t + (-5 if i % 3 == 1 else 4) * (1 - t)
        pts.append((x * S, (base - hgt * t) * S))
    d.polygon(pts, fill=color)
fb = 578
flame(360, fb, 105, 225, (196, 52, 14), lean=-18)
flame(322, fb, 74, 175, (232, 98, 18), lean=-10)
flame(400, fb, 66, 155, (242, 128, 22), lean=6)
flame(360, fb, 46, 112, (255, 178, 54), lean=-6)
flame(360, fb, 22, 66, (255, 232, 152), lean=-2)
# smoke column drifting left
for i, (sx, sy, sr) in enumerate([(352, 330, 44), (332, 288, 56), (308, 240, 70), (280, 192, 86)]):
    d.ellipse([(sx - sr) * S, (sy - sr) * S, (sx + sr) * S, (sy + sr) * S], fill=(28, 28, 36, 195 - i * 28))
# sparks
for sx, sy in [(296, 424), (424, 404), (352, 382), (458, 444), (276, 464), (398, 452)]:
    d.ellipse([sx * S, sy * S, (sx + 6) * S, (sy + 6) * S], fill=(255, 205, 90))

# sea mine bobbing near the bow, with ripples
mx, my = 705 * S, 636 * S
for rr, aa in [(58, 90), (42, 130)]:
    d.ellipse([mx - rr * S, my + 10 * S, mx + rr * S, my + 30 * S], outline=(190, 220, 245, aa), width=3 * S)
d.ellipse([mx - 22 * S, my - 22 * S, mx + 22 * S, my + 22 * S], fill=(16, 17, 22))
for dx, dy in [(0, -30), (21, -21), (30, 0), (21, 21), (0, 30), (-21, 21), (-30, 0), (-21, -21)]:
    d.line([(mx, my), (mx + dx * S, my + dy * S)], fill=(16, 17, 22), width=4 * S)
    d.ellipse([mx + dx * S - 4 * S, my + dy * S - 4 * S, mx + dx * S + 4 * S, my + dy * S + 4 * S], fill=(150, 46, 36))

# --- headline block ---
d.rectangle([0, 0, W, 196 * S], fill=(6, 10, 22, 235))
d.rectangle([0, 196 * S, W, 202 * S], fill=(255, 150, 40))
d.text((36 * S, 22 * S), "3 DECEMBER 2026", font=font(FB, 44), fill=(255, 170, 60))
d.text((34 * S, 76 * S), "A TANKER BURNS", font=font(FB, 78), fill=(255, 255, 255))
d.text((34 * S, 152 * S), "IN THE STRAIT OF HORMUZ", font=font(FB, 33), fill=(200, 220, 245))

# label on scene
d.rounded_rectangle([36 * S, 618 * S, 470 * S, 668 * S], radius=10 * S, fill=(6, 10, 22, 210))
d.text((52 * S, 628 * S), "Oil tanker hits sea mine, explodes", font=font(FB, 21), fill=(255, 255, 255))

# --- four panels ---
panels = [
    ("BITCOIN CRASH", "-11%", "$50.7K low", "Lowest since 2024;\n$1.8B wiped out", (255, 90, 70)),
    ("KYIV STRUCK", "4 KILLED", "mall hit", "Russian strike hits\nshopping centre", (120, 180, 255)),
    ("GAZA FLOODS", "20,000", "tents swamped", "Winter storms hit\ndisplaced families", (90, 210, 190)),
    ("NEPAL TOLL", "~4,000", "declared dead", "Flood-missing now\nlegally dead", (255, 200, 90)),
]
py0, py1 = 712 * S, 968 * S
pw = 238 * S
for i, (kicker, big, sub, small, accent) in enumerate(panels):
    x0 = (24 + i * 250) * S
    x1 = x0 + pw
    d.rounded_rectangle([x0, py0, x1, py1], radius=14 * S, fill=(16, 24, 44))
    d.rectangle([x0, py0, x1, py0 + 8 * S], fill=accent)
    d.text((x0 + 16 * S, py0 + 22 * S), kicker, font=font(FB, 19), fill=accent)
    d.text((x0 + 16 * S, py0 + 50 * S), big, font=font(FB, 44), fill=(255, 255, 255))
    d.text((x0 + 16 * S, py0 + 106 * S), sub, font=font(FB, 21), fill=accent)
    d.multiline_text((x0 + 16 * S, py0 + 146 * S), small, font=font(FR, 18), fill=(205, 218, 238), spacing=5 * S)

d.text((36 * S, 982 * S), "The world in one day  ·  Reuters · CoinDesk · AP", font=font(FR, 17), fill=(150, 168, 200))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
