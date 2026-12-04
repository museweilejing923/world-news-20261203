#!/usr/bin/env python3
"""Build entry.png v2: dense front page for 3 December 2026.

Masthead, a wide Hormuz hero scene, three medium scene cards, a
32-card story grid and a ticker line: 39 stories, 13 regions.
Deterministic: fixed geometry, no randomness, no network.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
INK = (12, 16, 28)
PAPER = (247, 244, 238)
GREY = (92, 98, 112)

def font(path, size):
    return ImageFont.truetype(path, size * S)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

# ---------- masthead ----------
d.rectangle([0, 0, W, 86 * S], fill=INK)
d.text((28 * S, 14 * S), "THURSDAY 3 DECEMBER 2026", font=font(FB, 34), fill=(255, 170, 60))
d.text((30 * S, 56 * S), "THE WORLD IN ONE DAY", font=font(FB, 19), fill=(255, 255, 255))
d.text((730 * S, 16 * S), "39 stories", font=font(FB, 28), fill=(255, 255, 255))
d.text((730 * S, 54 * S), "13 regions · 5 continents", font=font(FR, 14), fill=(180, 196, 220))

# ---------- hero: Hormuz ----------
hy0, hy1 = 86, 288
for y in range(hy0 * S, 240 * S):
    t = (y - hy0 * S) / (154 * S)
    d.line([(0, y), (W, y)], fill=(int(16 + 96 * t * t), int(26 + 42 * t * t), int(52 + 26 * (1 - t))))
d.ellipse([836 * S, 128 * S, 968 * S, 260 * S], fill=(255, 190, 80))
d.polygon([(0, 236 * S), (300 * S, 190 * S), (440 * S, 240 * S), (440 * S, 240 * S), (0, 240 * S)], fill=(14, 22, 42))
d.polygon([(W, 232 * S), (716 * S, 188 * S), (600 * S, 240 * S), (W, 240 * S)], fill=(12, 20, 38))
d.rectangle([0, 240 * S, W, hy1 * S], fill=(16, 44, 82))
hull = 252
d.polygon([(150 * S, hull * S), (560 * S, hull * S), (524 * S, 278 * S), (196 * S, 278 * S)], fill=(5, 7, 12))
d.line([(150 * S, hull * S), (560 * S, hull * S)], fill=(255, 170, 80), width=2 * S)
d.rectangle([150 * S, (hull - 10) * S, 560 * S, hull * S], fill=(8, 10, 16))
d.rectangle([486 * S, (hull - 52) * S, 524 * S, (hull - 10) * S], fill=(10, 12, 18))
d.rectangle([492 * S, (hull - 46) * S, 518 * S, (hull - 38) * S], fill=(255, 210, 110))
def flame(cx, base, wdt, hgt, color, lean=0):
    pts = []
    steps = 12
    for i in range(steps + 1):
        t = i / steps
        pts.append(((cx - wdt * (1 - t) ** 0.7 + lean * t * t + (5 if i % 3 == 0 else -3) * (1 - t)) * S, (base - hgt * t) * S))
    for i in range(steps, -1, -1):
        t = i / steps
        pts.append(((cx + wdt * (1 - t) ** 0.7 + lean * t * t + (-4 if i % 3 == 1 else 3) * (1 - t)) * S, (base - hgt * t) * S))
    d.polygon(pts, fill=color)
flame(310, 248, 86, 150, (200, 56, 14), lean=-12)
flame(284, 248, 58, 112, (236, 104, 18), lean=-6)
flame(340, 248, 50, 96, (244, 132, 22), lean=4)
flame(310, 248, 28, 64, (255, 196, 70), lean=-3)
for i, (sx, sy, sr) in enumerate([(300, 108, 26), (282, 90, 32)]):
    d.ellipse([(sx - sr) * S, (sy - sr) * S, (sx + sr) * S, (sy + sr) * S], fill=(26, 26, 34, 180 - i * 30))
mx, my = 620 * S, 266 * S
d.ellipse([mx - 15 * S, my - 15 * S, mx + 15 * S, my + 15 * S], fill=(14, 15, 20))
for dx, dy in [(0, -21), (15, -15), (21, 0), (15, 15), (0, 21), (-15, 15), (-21, 0), (-15, -15)]:
    d.line([(mx, my), (mx + dx * S, my + dy * S)], fill=(14, 15, 20), width=3 * S)
    d.ellipse([mx + dx * S - 3 * S, my + dy * S - 3 * S, mx + dx * S + 3 * S, my + dy * S + 3 * S], fill=(170, 52, 40))
d.rounded_rectangle([24 * S, 96 * S, 470 * S, 156 * S], radius=8 * S, fill=(6, 10, 20, 205))
d.text((38 * S, 103 * S), "TANKER BURNS IN HORMUZ", font=font(FB, 24), fill=(255, 255, 255))
d.text((38 * S, 132 * S), "Oil tanker hits sea mine, explodes", font=font(FR, 13), fill=(205, 222, 245))
d.text((24 * S, 262 * S), "MIDDLE EAST", font=font(FB, 13), fill=(255, 170, 60))

# ---------- three medium scene cards ----------
def card(x0, y0, x1, y1, fill=(255, 255, 255)):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=8 * S, fill=fill, outline=(216, 212, 202), width=1 * S)

cy0, cy1 = 296, 448
# BTC crash chart
card(24, cy0, 348, cy1)
d.text((38 * S, (cy0 + 8) * S), "MARKETS", font=font(FB, 12), fill=(214, 64, 40))
d.text((38 * S, (cy0 + 26) * S), "Bitcoin crashes 11%", font=font(FB, 21), fill=INK)
pts = [(44, cy0 + 66), (110, cy0 + 62), (170, cy0 + 74), (220, cy0 + 96), (268, cy0 + 118), (316, cy0 + 130)]
d.line([(x * S, y * S) for x, y in pts], fill=(214, 64, 40), width=4 * S)
for x, y in pts:
    d.ellipse([(x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S], fill=(214, 64, 40))
d.text((38 * S, (cy0 + 132) * S), "Quantum warning; low $50.7K", font=font(FR, 12), fill=GREY)
# Kyiv strike
card(356, cy0, 672, cy1)
d.text((370 * S, (cy0 + 8) * S), "UKRAINE", font=font(FB, 12), fill=(40, 90, 190))
d.text((370 * S, (cy0 + 26) * S), "Kyiv mall strike kills 4", font=font(FB, 21), fill=INK)
for bx, bh in [(386, 64), (440, 84), (494, 56), (548, 76)]:
    d.rectangle([bx * S, (cy0 + 128 - bh) * S, (bx + 44) * S, (cy0 + 128) * S], fill=(70, 84, 110))
    for wy in range(cy0 + 128 - bh + 8, cy0 + 120, 14):
        d.rectangle([(bx + 8) * S, wy * S, (bx + 16) * S, (wy + 7) * S], fill=(255, 214, 120))
d.polygon([(516 * S, (cy0 + 52) * S), (536 * S, (cy0 + 84) * S), (556 * S, (cy0 + 52) * S), (566 * S, (cy0 + 76) * S), (546 * S, (cy0 + 92) * S), (526 * S, (cy0 + 92) * S), (506 * S, (cy0 + 76) * S)], fill=(240, 120, 26))
d.text((370 * S, (cy0 + 132) * S), "Russian hit on Obolon centre", font=font(FR, 12), fill=GREY)
# Gaza floods
card(680, cy0, 1000, cy1)
d.text((694 * S, (cy0 + 8) * S), "GAZA", font=font(FB, 12), fill=(16, 140, 120))
d.text((694 * S, (cy0 + 26) * S), "Floods swamp 20,000 tents", font=font(FB, 21), fill=INK)
for tx in (712, 782, 852, 922):
    d.polygon([(tx * S, (cy0 + 118) * S), ((tx + 26) * S, (cy0 + 88) * S), ((tx + 52) * S, (cy0 + 118) * S)], fill=(214, 208, 196), outline=(150, 144, 130))
d.rectangle([700 * S, (cy0 + 118) * S, 980 * S, (cy0 + 128) * S], fill=(70, 140, 200))
for rx in range(716, 972, 26):
    d.line([(rx * S, (cy0 + 60) * S), ((rx - 6) * S, (cy0 + 76) * S)], fill=(70, 140, 200), width=2 * S)
d.text((694 * S, (cy0 + 132) * S), "Winter storms hit displaced", font=font(FR, 12), fill=GREY)

# ---------- story grid 4 x 8 ----------
stories = [
    ("NEPAL", "~4,000 missing declared dead", "Flood victims get certificates", (200, 130, 20)),
    ("M. EAST", "Houthi debris injures 4", "Missile falls on Riyadh tower", (214, 64, 40)),
    ("ISRAEL", "Eisenkot coalition revives", "Allies break ranks vs Netanyahu", (40, 90, 190)),
    ("EUROPE", "Germany summons Russian envoy", "Kyiv embassy damaged", (40, 90, 190)),
    ("EUROPE", "Denmark–France nuclear pact", "Deterrence amid sabotage fears", (40, 90, 190)),
    ("EU", "Tougher visas for Russians", "Stricter Schengen checks agreed", (40, 90, 190)),
    ("UKRAINE", "Refinery hit deep in Russia", "Taneco struck 1,000 km away", (40, 90, 190)),
    ("TECH", "Huang grilled 12 hours", "Senate presses Nvidia on China", (120, 60, 180)),
    ("TECH", "Gemini 4 Live launches", "Google: real-time AI 3× faster", (120, 60, 180)),
    ("SPAIN", "Sánchez era ends", "Right explores governing pact", (200, 130, 20)),
    ("FRANCE", "Le Pen vows Palestine reversal", "2027 presidential race heats up", (200, 130, 20)),
    ("USA", "Justices sceptical of AR-15 bans", "6–3 court hears gun case", (160, 30, 60)),
    ("USA", "Epstein Files II sent to Trump", "House 419–4, Senate voice vote", (160, 30, 60)),
    ("USA", "Jobless claims lowest since 1969", "181,000 as labour stays tight", (160, 30, 60)),
    ("USA", "Permitting overhaul signed", "Faster energy project approvals", (160, 30, 60)),
    ("USA", "63 pardons and commutations", "Trump grants clemency batch", (160, 30, 60)),
    ("CANADA", "Permits offline after AI attack", "Export system taken down", (160, 30, 60)),
    ("ASIA", "Kim in Beijing: Xi–Kim deals", "Historic visit expands ties", (16, 140, 120)),
    ("JAPAN", "Yen slides past 161", "Strong dollar; talks due", (16, 140, 120)),
    ("JAPAN", "Defence export goal $6.3bn", "First target set for 2035", (16, 140, 120)),
    ("THAILAND", "Mall gunman kills woman", "Pregnant victim; boy injured", (16, 140, 120)),
    ("PAKISTAN", "Bomb kills 3 schoolchildren", "Bannu blast on way home", (16, 140, 120)),
    ("N. KOREA", "20-fold pay rise stokes prices", "State wages jump, inflation up", (16, 140, 120)),
    ("AFRICA", "Ethiopia votes for presidency", "Abiy to be president in 2027", (90, 140, 40)),
    ("AFRICA", "19m face famine in Sudan", "UN chief: signs flashing red", (90, 140, 40)),
    ("AFRICA", "52 dead in Nigeria reprisals", "Borgu killings over two days", (90, 140, 40)),
    ("AFRICA", "Ebola vaccine reaches Ituri", "First doses; cases hit 12,254", (90, 140, 40)),
    ("LATIN AM.", "Soldiers face torture trial", "Ecuador: seven charged", (200, 100, 30)),
    ("SPORT", "Hakimi retains African crown", "Morocco sweep CAF Awards", (30, 150, 90)),
    ("SPORT", "Man Utd lose again, sit 19th", "Worst start in 105 years", (30, 150, 90)),
    ("SPORT", "Real Madrid rout Sociedad 4–0", "Güler free kick headlines win", (30, 150, 90)),
    ("CULTURE", "Bad Bunny tops Spotify again", "Record fifth year at No. 1", (180, 60, 140)),
]
def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw * S or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

gy0, gy1 = 456, 956
colw, rowh = 244, (gy1 - gy0) // 8
for i, (tag, head, det, col) in enumerate(stories):
    cx = 24 + (i % 4) * 250
    cyy = gy0 + (i // 4) * rowh
    card(cx, cyy, cx + colw, cyy + rowh - 6)
    d.rectangle([cx * S, cyy * S, (cx + 6) * S, (cyy + rowh - 6) * S], fill=col)
    d.text(((cx + 14) * S, (cyy + 4) * S), tag, font=font(FB, 10), fill=col)
    hy = cyy + 17
    for ln in wrap(head, font(FB, 13), colw - 24)[:2]:
        d.text(((cx + 14) * S, hy * S), ln, font=font(FB, 13), fill=INK)
        hy += 15
    for ln in wrap(det, font(FR, 10), colw - 24)[:1]:
        d.text(((cx + 14) * S, (hy + 1) * S), ln, font=font(FR, 10), fill=GREY)

# ---------- ticker ----------
d.rectangle([0, 962 * S, W, 1000 * S], fill=INK)
d.text((28 * S, 966 * S), "ALSO: $16m soup tureen smashes auction record  ·  World's largest wildlife crossing opens in LA", font=font(FB, 13), fill=(255, 255, 255))
d.text((28 * S, 984 * S), "US cuts Pakistani bank over Iran sanctions  ·  Trump grants 63 pardons  ·  Spain's Sánchez era ends", font=font(FB, 13), fill=(255, 210, 130))
d.text((28 * S, 1006 * S), "Sources: Reuters · AP · AFP · CoinDesk · Nikkei · SCMP · Al Jazeera", font=font(FR, 11), fill=GREY)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png v2")
