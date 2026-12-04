#!/usr/bin/env python3
"""Build entry.png v3 for 3 December 2026: dense front page with
12 illustrated scene cards + 20 text cards + ticker (36 stories).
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

def card(x0, y0, x1, y1, fill=(255, 255, 255)):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=8 * S, fill=fill, outline=(216, 212, 202), width=1 * S)

# ---------- masthead ----------
d.rectangle([0, 0, W, 82 * S], fill=INK)
d.text((28 * S, 12 * S), "THURSDAY 3 DECEMBER 2026", font=font(FB, 34), fill=(255, 170, 60))
d.text((30 * S, 52 * S), "THE WORLD IN ONE DAY", font=font(FB, 19), fill=(255, 255, 255))
d.text((730 * S, 14 * S), "36 stories", font=font(FB, 28), fill=(255, 255, 255))
d.text((730 * S, 50 * S), "13 regions · 5 continents", font=font(FR, 14), fill=(180, 196, 220))

# ---------- hero: Hormuz ----------
hy0, hy1 = 82, 252
for y in range(hy0 * S, 214 * S):
    t = (y - hy0 * S) / (132 * S)
    d.line([(0, y), (W, y)], fill=(int(16 + 96 * t * t), int(26 + 42 * t * t), int(52 + 26 * (1 - t))))
d.ellipse([836 * S, 104 * S, 968 * S, 236 * S], fill=(255, 190, 80))
d.polygon([(0, 210 * S), (300 * S, 168 * S), (440 * S, 214 * S), (0, 214 * S)], fill=(14, 22, 42))
d.polygon([(W, 206 * S), (716 * S, 166 * S), (600 * S, 214 * S), (W, 214 * S)], fill=(12, 20, 38))
d.rectangle([0, 214 * S, W, hy1 * S], fill=(16, 44, 82))
hull = 226
d.polygon([(150 * S, hull * S), (560 * S, hull * S), (524 * S, 248 * S), (196 * S, 248 * S)], fill=(5, 7, 12))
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
flame(310, 222, 86, 128, (200, 56, 14), lean=-12)
flame(284, 222, 58, 96, (236, 104, 18), lean=-6)
flame(340, 222, 50, 82, (244, 132, 22), lean=4)
flame(310, 222, 28, 54, (255, 196, 70), lean=-3)
for i, (sx, sy, sr) in enumerate([(300, 100, 24), (282, 84, 30)]):
    d.ellipse([(sx - sr) * S, (sy - sr) * S, (sx + sr) * S, (sy + sr) * S], fill=(26, 26, 34, 180 - i * 30))
mx, my = 620 * S, 238 * S
d.ellipse([mx - 14 * S, my - 14 * S, mx + 14 * S, my + 14 * S], fill=(14, 15, 20))
for dx, dy in [(0, -20), (14, -14), (20, 0), (14, 14), (0, 20), (-14, 14), (-20, 0), (-14, -14)]:
    d.line([(mx, my), (mx + dx * S, my + dy * S)], fill=(14, 15, 20), width=3 * S)
    d.ellipse([mx + dx * S - 3 * S, my + dy * S - 3 * S, mx + dx * S + 3 * S, my + dy * S + 3 * S], fill=(170, 52, 40))
d.rounded_rectangle([24 * S, 92 * S, 470 * S, 150 * S], radius=8 * S, fill=(6, 10, 20, 205))
d.text((38 * S, 99 * S), "TANKER BURNS IN HORMUZ", font=font(FB, 24), fill=(255, 255, 255))
d.text((38 * S, 127 * S), "Oil tanker hits sea mine, explodes", font=font(FR, 13), fill=(205, 222, 245))
d.text((24 * S, 232 * S), "MIDDLE EAST", font=font(FB, 12), fill=(255, 170, 60))

# ---------- scene cards 4 x 3 ----------
def scene_card(cx, cy, tag, col, head, det, draw_fn):
    card(cx, cy, cx + 244, cy + 122)
    draw_fn(cx + 12, cy + 8, cx + 232, cy + 66)
    d.text(((cx + 12) * S, (cy + 70) * S), tag, font=font(FB, 10), fill=col)
    hy = cy + 83
    for ln in wrap(head, font(FB, 13), 220)[:2]:
        d.text(((cx + 12) * S, hy * S), ln, font=font(FB, 13), fill=INK)
        hy += 15
    d.text(((cx + 12) * S, (cy + 108) * S), det, font=font(FR, 10), fill=GREY)

def sc_btc(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(20, 24, 40))
    pts = [(x0 + 10, y0 + 14), (x0 + 70, y0 + 10), (x0 + 120, y0 + 20), (x0 + 160, y0 + 38), (x0 + 195, y0 + 50)]
    d.line([(x * S, y * S) for x, y in pts], fill=(240, 90, 60), width=4 * S)
    for x, y in pts:
        d.ellipse([(x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S], fill=(240, 90, 60))
    d.text(((x0 + 8) * S, (y1 - 18) * S), "-11%", font=font(FB, 16), fill=(255, 200, 90))

def sc_kyiv(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(16, 26, 52))
    for bx, bh in [(x0 + 16, 34), (x0 + 66, 46), (x0 + 116, 30), (x0 + 166, 42)]:
        d.rectangle([bx * S, (y1 - bh) * S, (bx + 38) * S, y1 * S], fill=(70, 84, 110))
        for wy in range(y1 - bh + 6, y1 - 6, 12):
            d.rectangle([(bx + 7) * S, wy * S, (bx + 14) * S, (wy + 6) * S], fill=(255, 214, 120))
    d.polygon([((x0 + 138) * S, (y0 + 8) * S), ((x0 + 150) * S, (y0 + 28) * S), ((x0 + 162) * S, (y0 + 8) * S), ((x0 + 168) * S, (y0 + 24) * S), ((x0 + 156) * S, (y0 + 34) * S), ((x0 + 144) * S, (y0 + 34) * S), ((x0 + 132) * S, (y0 + 24) * S)], fill=(240, 120, 26))

def sc_gaza(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(120, 150, 180))
    for tx in (x0 + 14, x0 + 72, x0 + 130, x0 + 182):
        d.polygon([(tx * S, (y1 - 12) * S), ((tx + 22) * S, (y1 - 36) * S), ((tx + 44) * S, (y1 - 12) * S)], fill=(222, 216, 204), outline=(150, 144, 130))
    d.rectangle([x0 * S, (y1 - 12) * S, x1 * S, y1 * S], fill=(70, 140, 200))
    for rx in range(x0 + 16, x1 - 8, 24):
        d.line([(rx * S, (y0 + 6) * S), ((rx - 5) * S, (y0 + 20) * S)], fill=(230, 240, 255), width=2 * S)

def sc_nepal(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(150, 190, 225))
    d.polygon([((x0 + 10) * S, y1 * S), ((x0 + 80) * S, (y0 + 12) * S), ((x0 + 150) * S, y1 * S)], fill=(90, 110, 140))
    d.polygon([((x0 + 62) * S, (y0 + 26) * S), ((x0 + 80) * S, (y0 + 12) * S), ((x0 + 98) * S, (y0 + 26) * S), ((x0 + 88) * S, (y0 + 32) * S), ((x0 + 80) * S, (y0 + 26) * S), ((x0 + 72) * S, (y0 + 32) * S)], fill=(255, 255, 255))
    d.polygon([((x0 + 120) * S, y1 * S), ((x0 + 175) * S, (y0 + 24) * S), ((x0 + 220) * S, y1 * S)], fill=(110, 128, 155))
    d.rectangle([x0 * S, (y1 - 8) * S, x1 * S, y1 * S], fill=(90, 140, 200))

def sc_riyadh(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(30, 30, 60))
    d.polygon([((x0 + 90) * S, y1 * S), ((x0 + 108) * S, (y0 + 8) * S), ((x0 + 126) * S, y1 * S)], fill=(120, 130, 160))
    d.rectangle([(x0 + 104) * S, (y0 + 20) * S, (x0 + 112) * S, (y0 + 34) * S], fill=(255, 214, 120))
    d.line([((x0 + 30) * S, (y0 + 10) * S), ((x0 + 96) * S, (y0 + 34) * S)], fill=(255, 170, 80), width=3 * S)
    d.ellipse([((x0 + 92) * S, (y0 + 30) * S), ((x0 + 104) * S, (y0 + 42) * S)], fill=(240, 120, 26))
    for bx in (x0 + 150, x0 + 180):
        d.rectangle([bx * S, (y1 - 26) * S, (bx + 22) * S, y1 * S], fill=(80, 90, 120))

def sc_yen(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(240, 240, 235))
    d.ellipse([((x0 + 18) * S, (y0 + 10) * S), ((x0 + 58) * S, (y0 + 50) * S)], fill=(250, 205, 90), outline=(190, 150, 40), width=2 * S)
    d.text(((x0 + 30) * S, (y0 + 18) * S), "¥", font=font(FB, 24), fill=(120, 90, 10))
    pts = [(x0 + 80, y0 + 12), (x0 + 130, y0 + 22), (x0 + 175, y0 + 36), (x0 + 212, y0 + 48)]
    d.line([(x * S, y * S) for x, y in pts], fill=(200, 60, 60), width=4 * S)
    d.text(((x0 + 150) * S, (y0 + 4) * S), "161", font=font(FB, 18), fill=(200, 60, 60))

def sc_kim(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(200, 215, 235))
    d.rectangle([(x0 + 30) * S, (y0 + 8) * S, (x0 + 78) * S, (y0 + 32) * S], fill=(200, 40, 40))
    d.rectangle([(x0 + 150) * S, (y0 + 8) * S, (x0 + 198) * S, (y0 + 32) * S], fill=(40, 70, 160))
    d.line([((x0 + 30) * S, (y0 + 8) * S), ((x0 + 30) * S, y1 * S)], fill=(90, 90, 90), width=2 * S)
    d.line([((x0 + 198) * S, (y0 + 8) * S), ((x0 + 198) * S, y1 * S)], fill=(90, 90, 90), width=2 * S)
    for fx in (x0 + 84, x0 + 128):
        d.ellipse([(fx * S, (y0 + 30) * S), ((fx + 14) * S, (y0 + 44) * S)], fill=(240, 200, 160))
        d.rectangle([fx * S, (y0 + 44) * S, (fx + 14) * S, y1 * S], fill=(30, 34, 48))

def sc_sudan(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(245, 200, 120))
    d.ellipse([((x0 + 168) * S, (y0 + 6) * S), ((x0 + 208) * S, (y0 + 46) * S)], fill=(255, 150, 50))
    d.rectangle([x0 * S, (y1 - 18) * S, x1 * S, y1 * S], fill=(190, 140, 80))
    for cxp in (x0 + 30, x0 + 70, x0 + 110):
        d.line([(cxp * S, (y1 - 16) * S), ((cxp + 14) * S, (y1 - 6) * S), ((cxp + 26) * S, (y1 - 14) * S)], fill=(120, 84, 40), width=2 * S)
    for wx in (x0 + 44, x0 + 64, x0 + 84):
        d.line([(wx * S, (y1 - 18) * S), (wx * S, (y1 - 34) * S)], fill=(150, 110, 40), width=2 * S)
        d.ellipse([((wx - 4) * S, (y1 - 42) * S), ((wx + 4) * S, (y1 - 32) * S)], fill=(220, 180, 80))

def sc_ebola(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(235, 245, 240))
    vx, vy = x0 + 60, y0 + 30
    d.ellipse([((vx - 18) * S, (vy - 18) * S), ((vx + 18) * S, (vy + 18) * S)], fill=(120, 180, 90))
    for dx, dy in [(0, -24), (17, -17), (24, 0), (17, 17), (0, 24), (-17, 17), (-24, 0), (-17, -17)]:
        d.line([(vx * S, vy * S), ((vx + dx) * S, (vy + dy) * S)], fill=(90, 150, 70), width=3 * S)
        d.ellipse([((vx + dx - 3) * S, (vy + dy - 3) * S), ((vx + dx + 3) * S, (vy + dy + 3) * S)], fill=(70, 130, 60))
    d.rectangle([(x0 + 150) * S, (y0 + 16) * S, (x0 + 168) * S, (y0 + 52) * S], fill=(200, 225, 240), outline=(120, 160, 190))
    d.rectangle([(x0 + 150) * S, (y0 + 34) * S, (x0 + 168) * S, (y0 + 52) * S], fill=(90, 170, 220))
    d.rectangle([(x0 + 152) * S, (y0 + 10) * S, (x0 + 166) * S, (y0 + 16) * S], fill=(90, 90, 90))

def sc_ethiopia(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(190, 220, 240))
    d.polygon([((x0 + 40) * S, (y0 + 24) * S), ((x0 + 110) * S, (y0 + 8) * S), ((x0 + 180) * S, (y0 + 24) * S)], fill=(140, 90, 60))
    d.rectangle([(x0 + 46) * S, (y0 + 24) * S, (x0 + 174) * S, y1 * S], fill=(230, 220, 200))
    for px in range(x0 + 58, x0 + 168, 22):
        d.rectangle([px * S, (y0 + 30) * S, (px + 8) * S, y1 * S], fill=(255, 255, 255))
    d.line([((x0 + 110) * S, (y0 + 2) * S), ((x0 + 110) * S, (y0 + 8) * S)], fill=(90, 90, 90), width=2 * S)
    d.rectangle([(x0 + 110) * S, (y0 + 2) * S, (x0 + 128) * S, (y0 + 10) * S], fill=(40, 150, 70))

def sc_trophy(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(24, 40, 30))
    d.polygon([((x0 + 84) * S, (y0 + 8) * S), ((x0 + 136) * S, (y0 + 8) * S), ((x0 + 128) * S, (y0 + 34) * S), ((x0 + 92) * S, (y0 + 34) * S)], fill=(250, 200, 70))
    d.arc([((x0 + 70) * S, (y0 + 10) * S), ((x0 + 92) * S, (y0 + 30) * S)], 90, 270, fill=(250, 200, 70), width=3 * S)
    d.arc([((x0 + 128) * S, (y0 + 10) * S), ((x0 + 150) * S, (y0 + 30) * S)], 270, 90, fill=(250, 200, 70), width=3 * S)
    d.rectangle([(x0 + 104) * S, (y0 + 34) * S, (x0 + 116) * S, (y0 + 46) * S], fill=(230, 180, 60))
    d.rectangle([(x0 + 92) * S, (y0 + 46) * S, (x0 + 128) * S, (y0 + 52) * S], fill=(190, 150, 40))
    d.ellipse([((x0 + 160) * S, (y0 + 26) * S), ((x0 + 196) * S, (y0 + 62) * S)], fill=(255, 255, 255), outline=(60, 60, 60))
    d.polygon([((x0 + 172) * S, (y0 + 38) * S), ((x0 + 184) * S, (y0 + 38) * S), ((x0 + 180) * S, (y0 + 48) * S), ((x0 + 176) * S, (y0 + 48) * S)], fill=(40, 40, 40))

def sc_crossing(x0, y0, x1, y1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=(160, 205, 170))
    d.rectangle([x0 * S, (y1 - 20) * S, x1 * S, y1 * S], fill=(70, 70, 80))
    for rx in range(x0 + 8, x1 - 16, 28):
        d.rectangle([rx * S, (y1 - 12) * S, (rx + 14) * S, (y1 - 9) * S], fill=(255, 255, 255))
    d.polygon([(x0 * S, (y1 - 20) * S), ((x0 + 60) * S, (y0 + 18) * S), ((x0 + 160) * S, (y0 + 18) * S), (x1 * S, (y1 - 20) * S)], fill=(110, 170, 110))
    for tx in (x0 + 86, x0 + 110, x0 + 134):
        d.polygon([(tx * S, (y0 + 24) * S), ((tx + 8) * S, (y0 + 10) * S), ((tx + 16) * S, (y0 + 24) * S)], fill=(50, 120, 60))

scenes = [
    ("MARKETS", (214, 64, 40), "Bitcoin crashes 11%", "Quantum warning; low $50.7K", sc_btc),
    ("UKRAINE", (40, 90, 190), "Kyiv mall strike kills 4", "Russian hit on Obolon centre", sc_kyiv),
    ("GAZA", (16, 140, 120), "Floods swamp 20,000 tents", "Winter storms hit displaced", sc_gaza),
    ("NEPAL", (200, 130, 20), "~4,000 declared dead", "Missing flood victims certified", sc_nepal),
    ("M. EAST", (214, 64, 40), "Houthi debris injures 4", "Missile falls on Riyadh tower", sc_riyadh),
    ("JAPAN", (16, 140, 120), "Yen slides past 161", "Strong dollar; talks due", sc_yen),
    ("ASIA", (16, 140, 120), "Kim in Beijing: Xi–Kim deals", "Historic visit expands ties", sc_kim),
    ("AFRICA", (90, 140, 40), "19m face famine in Sudan", "UN chief: signs flashing red", sc_sudan),
    ("AFRICA", (90, 140, 40), "Ebola vaccine reaches Ituri", "First doses; cases hit 12,254", sc_ebola),
    ("AFRICA", (90, 140, 40), "Ethiopia votes for presidency", "Abiy to be president in 2027", sc_ethiopia),
    ("SPORT", (30, 150, 90), "Hakimi retains African crown", "Morocco sweep CAF Awards", sc_trophy),
    ("CLIMATE", (50, 140, 90), "Wildlife crossing opens", "World's largest, over LA freeway", sc_crossing),
]
sy0 = 260
for i, (tag, col, head, det, fn) in enumerate(scenes):
    cx = 24 + (i % 4) * 250
    cy = sy0 + (i // 4) * 128
    scene_card(cx, cy, tag, col, head, det, fn)

# ---------- text cards 4 x 5 ----------
stories = [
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
    ("THAILAND", "Mall gunman kills woman", "Pregnant victim; boy injured", (16, 140, 120)),
    ("PAKISTAN", "Bomb kills 3 schoolchildren", "Bannu blast on way home", (16, 140, 120)),
    ("AFRICA", "52 dead in Nigeria reprisals", "Borgu killings over two days", (90, 140, 40)),
    ("SPORT", "Man Utd lose again, sit 19th", "Worst start in 105 years", (30, 150, 90)),
    ("CULTURE", "Bad Bunny tops Spotify again", "Record fifth year at No. 1", (180, 60, 140)),
]
ty0 = sy0 + 3 * 128 + 6
rowh = 62
for i, (tag, head, det, col) in enumerate(stories):
    cx = 24 + (i % 4) * 250
    cy = ty0 + (i // 4) * rowh
    card(cx, cy, cx + 244, cy + rowh - 6)
    d.rectangle([cx * S, cy * S, (cx + 6) * S, (cy + rowh - 6) * S], fill=col)
    d.text(((cx + 14) * S, (cy + 4) * S), tag, font=font(FB, 10), fill=col)
    hy = cy + 17
    for ln in wrap(head, font(FB, 13), 220)[:2]:
        d.text(((cx + 14) * S, hy * S), ln, font=font(FB, 13), fill=INK)
        hy += 15
    d.text(((cx + 14) * S, (hy + 1) * S), det, font=font(FR, 10), fill=GREY)

# ---------- ticker ----------
d.rectangle([0, 962 * S, W, 1000 * S], fill=INK)
d.text((28 * S, 966 * S), "ALSO: $16m soup tureen smashes auction record  ·  Real Madrid rout Sociedad 4–0  ·  Ecuador soldiers face torture trial", font=font(FB, 12), fill=(255, 255, 255))
d.text((28 * S, 984 * S), "US cuts Pakistani bank over Iran sanctions  ·  Japan defence export goal $6.3bn  ·  N. Korea 20-fold pay rise stokes prices", font=font(FB, 12), fill=(255, 210, 130))
d.text((28 * S, 1006 * S), "Sources: Reuters · AP · AFP · CoinDesk · Nikkei · SCMP · Al Jazeera", font=font(FR, 11), fill=GREY)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png v3")
