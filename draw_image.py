#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Newspaper-style image: masthead + date, one lead story and five
further stories, each with a flat drawn picture panel, a headline
and a short factual subline. All text is drawn with PIL; no photos,
no network, no copied artwork.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
BLUE = (30, 58, 95)
GREY = (90, 90, 90)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, spacing):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_ukraine(d, x, y, w, h):
    """Night skyline, explosion burst, smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
    # stars
    for sx, sy in [(20, 18), (90, 40), (160, 14), (240, 34), (320, 20),
                   (60, 70), (200, 62), (300, 66), (380, 44)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                  fill=(255, 255, 220))
    # buildings
    tops = [0.45, 0.30, 0.55, 0.38, 0.50, 0.34]
    bw = w // 6
    for i, t in enumerate(tops):
        bx = x + i * bw
        by = y + h * t
        d.rectangle([bx + 4, by, bx + bw - 4, y + h], fill=(12, 16, 28))
        for wy in range(int(by) + 14, y + h - 12, 26):
            for wx in range(bx + 12, bx + bw - 16, 22):
                d.rectangle([wx, wy, wx + 8, wy + 10], fill=(255, 214, 120))
    # explosion burst
    cx, cy, r = x + int(w * 0.68), y + int(h * 0.30), 52
    for rr, col in [(52, (255, 120, 20)), (38, (255, 170, 40)),
                    (24, (255, 220, 90))]:
        pts = []
        import math
        for k in range(16):
            a = math.pi * 2 * k / 16
            rr2 = rr if k % 2 == 0 else rr * 0.62
            pts.append((cx + rr2 * math.cos(a), cy + rr2 * math.sin(a)))
        d.polygon(pts, fill=col)
    # smoke
    for sx, sy, sr in [(cx - 70, cy - 46, 26), (cx - 30, cy - 62, 30),
                       (cx + 10, cy - 52, 24)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 125))
    # small Ukrainian flag on a rooftop
    fx, fy = x + 30, y + int(h * 0.28)
    d.line([(fx, fy), (fx, fy - 34)], fill=(220, 220, 220), width=3)
    d.rectangle([fx, fy - 34, fx + 44, fy - 23], fill=(0, 91, 187))
    d.rectangle([fx, fy - 23, fx + 44, fy - 12], fill=(255, 213, 0))


def scene_jersey(d, x, y, w, h):
    """Suburban house at night, police car with light bar."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
    for sx, sy in [(24, 16), (90, 34), (150, 14), (30, 60), (120, 58)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                  fill=(255, 255, 220))
    # house (top-left, small)
    hx, hy = x + 12, y + 14
    d.rectangle([hx, hy + 26, hx + 66, y + 84], fill=(70, 60, 50))
    d.polygon([(hx - 6, hy + 26), (hx + 33, hy), (hx + 72, hy + 26)],
              fill=(40, 32, 26))
    d.rectangle([hx + 12, hy + 44, hx + 26, hy + 62], fill=(255, 214, 120))
    d.rectangle([hx + 40, hy + 44, hx + 54, hy + 62], fill=(255, 214, 120))
    # police car (bottom, full width)
    cx, cy = x + 14, y + h - 58
    d.rectangle([cx, cy, cx + 140, cy + 34], fill=(16, 16, 20))
    d.polygon([(cx + 24, cy), (cx + 40, cy - 22), (cx + 96, cy - 22),
               (cx + 112, cy)], fill=(30, 30, 36))
    d.rectangle([cx + 32, cy - 28, cx + 60, cy - 22], fill=(220, 30, 30))
    d.rectangle([cx + 74, cy - 28, cx + 102, cy - 22], fill=(30, 90, 220))
    d.ellipse([cx + 16, cy + 30, cx + 36, cy + 50], fill=(10, 10, 10))
    d.ellipse([cx + 104, cy + 30, cx + 124, cy + 50], fill=(10, 10, 10))


def scene_airport(d, x, y, w, h):
    """Control tower, plane, runway sign."""
    d.rectangle([x, y, x + w, y + h], fill=(176, 216, 240))
    d.ellipse([x + w - 44, y + 16, x + w - 8, y + 52], fill=(255, 236, 150))
    # tower
    tx = x + 18
    d.rectangle([tx + 12, y + 60, tx + 34, y + h - 20], fill=(120, 120, 125))
    d.rectangle([tx, y + 34, tx + 46, y + 62], fill=(40, 60, 90))
    d.rectangle([tx + 6, y + 40, tx + 40, y + 56], fill=(150, 220, 255))
    # plane
    px, py = x + 70, y + 96
    d.ellipse([px, py, px + 96, py + 22], fill=(250, 250, 250))
    d.polygon([(px + 70, py + 4), (px + 118, py - 16), (px + 118, py + 6)],
              fill=(250, 250, 250))
    d.polygon([(px + 30, py + 18), (px + 52, py + 34), (px + 62, py + 18)],
              fill=(200, 200, 205))
    for wx in range(px + 12, px + 66, 12):
        d.rectangle([wx, py + 6, wx + 6, py + 12], fill=(30, 60, 90))
    # runway
    d.rectangle([x, y + h - 26, x + w, y + h - 14], fill=(60, 60, 66))
    for rx in range(x + 8, x + w - 8, 34):
        d.rectangle([rx, y + h - 22, rx + 18, y + h - 18],
                    fill=(255, 255, 255))


def scene_chile(d, x, y, w, h):
    """Atacama desert, geoglyph lines, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 130))
    d.ellipse([x + w - 52, y + 12, x + w - 12, y + 52], fill=(255, 200, 60))
    # dunes
    d.polygon([(x, y + h), (x, y + int(h * 0.62)), (x + int(w * 0.45),
              y + int(h * 0.52)), (x + w, y + int(h * 0.66)), (x + w, y + h)],
              fill=(214, 164, 100))
    d.polygon([(x, y + h), (x, y + int(h * 0.78)), (x + int(w * 0.6),
              y + int(h * 0.70)), (x + w, y + int(h * 0.84)), (x + w, y + h)],
              fill=(196, 142, 82))
    # geoglyph: large ground pattern of concentric circles + lines
    gx, gy = x + 16, y + int(h * 0.56)
    for r in (34, 24, 14):
        d.ellipse([gx, gy, gx + 2 * r, gy + 2 * r], outline=(90, 50, 20),
                  width=4)
    d.line([(gx + 68, gy + 34), (gx + 150, gy + 34)], fill=(90, 50, 20),
           width=4)
    d.line([(gx + 68, gy + 34), (gx + 128, gy + 78)], fill=(90, 50, 20),
           width=4)
    d.line([(gx + 34, gy + 68), (gx + 34, gy + 108)], fill=(90, 50, 20),
           width=4)
    # camera on tripod, bottom-right
    tx = x + w - 46
    d.rectangle([tx, y + h - 62, tx + 28, y + h - 46], fill=(30, 30, 34))
    d.ellipse([tx + 28, y + h - 58, tx + 38, y + h - 50], fill=(60, 120, 180))
    d.line([(tx + 14, y + h - 46), (tx + 2, y + h - 8)], fill=(30, 30, 34),
           width=3)
    d.line([(tx + 14, y + h - 46), (tx + 26, y + h - 8)], fill=(30, 30, 34),
           width=3)


def scene_nvidia(d, x, y, w, h):
    """Capitol dome behind a green computer chip."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    # capitol dome, small, at the top
    cx = x + w // 2
    d.rectangle([cx - 34, y + 40, cx + 34, y + 62], fill=(200, 205, 210))
    d.pieslice([cx - 26, y + 14, cx + 26, y + 62], 180, 360,
               fill=(190, 195, 200))
    d.rectangle([cx - 3, y + 4, cx + 3, y + 16], fill=(190, 195, 200))
    for i in range(-1, 2):
        d.rectangle([cx + i * 22 - 5, y + 46, cx + i * 22 + 5, y + 62],
                    fill=(160, 165, 172))
    # chip, centred lower
    chx, chy = x + w // 2 - 40, y + h - 100
    d.rectangle([chx - 8, chy - 8, chx + 96, chy + 96], fill=(255, 255, 255),
                outline=(30, 30, 30), width=2)
    d.rectangle([chx, chy, chx + 88, chy + 88], fill=(34, 139, 34))
    d.rectangle([chx + 26, chy + 26, chx + 62, chy + 62], fill=(20, 90, 20))
    d.text((chx + 30, chy + 36), "AI", font=font(SANS_B, 22),
           fill=(255, 255, 255))
    for i in range(5):
        px = chx + 10 + i * 17
        d.line([(px, chy - 8), (px, chy)], fill=(30, 30, 30), width=3)
        d.line([(px, chy + 88), (px, chy + 96)], fill=(30, 30, 30), width=3)
        py = chy + 10 + i * 17
        d.line([(chx - 8, py), (chx, py)], fill=(30, 30, 30), width=3)
        d.line([(chx + 88, py), (chx + 96, py)], fill=(30, 30, 30), width=3)


def scene_sussex(d, x, y, w, h):
    """Gold crown and shield on navy."""
    d.rectangle([x, y, x + w, y + h], fill=(22, 34, 64))
    cx = x + w // 2
    # crown, scaled to fit the strip
    d.polygon([(cx - 40, y + 44), (cx - 40, y + 20), (cx - 20, y + 34),
               (cx, y + 12), (cx + 20, y + 34), (cx + 40, y + 20),
               (cx + 40, y + 44)], fill=(212, 175, 55))
    d.rectangle([cx - 40, y + 44, cx + 40, y + 54], fill=(212, 175, 55))
    for kx in (-28, 0, 28):
        d.ellipse([cx + kx - 4, y + 48, cx + kx + 4, y + 56],
                  fill=(200, 40, 60))
    d.ellipse([cx - 3, y + 6, cx + 3, y + 12], fill=(220, 220, 230))
    # shield below, inside the strip
    d.polygon([(cx - 26, y + 62), (cx + 26, y + 62), (cx + 26, y + 80),
               (cx, y + 92), (cx - 26, y + 80)], fill=(255, 255, 255))
    d.polygon([(cx - 26, y + 62), (cx, y + 62), (cx, y + 92),
               (cx - 26, y + 80)], fill=(200, 40, 60))
    d.polygon([(cx, y + 62), (cx + 26, y + 62), (cx + 26, y + 80),
               (cx, y + 92)], fill=(30, 60, 140))


# ---------------------------------------------------------------- page
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    # outer border
    d.rectangle([M - 8, M - 8, W - M + 8, H - M + 8], outline=INK, width=3)

    # masthead
    f_mast = font(SERIF_B, 80)
    d.text((W // 2, 34), "THE WORLD TODAY", font=f_mast, fill=INK,
           anchor="ma")
    rule(d, M + 10, 128, W - M - 10, 3)
    rule(d, M + 10, 134, W - M - 10, 1)
    f_date = font(SANS_B, 30)
    d.text((W // 2, 144), "THURSDAY, 3 DECEMBER 2026", font=f_date,
           fill=RED, anchor="ma")
    f_tag = font(SANS, 17)
    d.text((W // 2, 184), "Six stories from one day, around the world",
           font=f_tag, fill=GREY, anchor="ma")
    rule(d, M + 10, 214, W - M - 10, 2)

    # ---- lead story: Ukraine -------------------------------------
    lx, ly, lw, lh = M + 10, 228, W - 2 * (M + 10), 216
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    scene_ukraine(d, lx + 2, ly + 2, 400, lh - 4)
    tx = lx + 424
    f_kick = font(SANS_B, 18)
    d.text((tx, ly + 14), "UKRAINE  •  WAR", font=f_kick, fill=RED)
    f_lead = font(SANS_B, 40)
    lead = wrap(d, "RUSSIAN ATTACKS KILL 24 IN UKRAINE", f_lead, lw - 448)
    y = text_block(d, tx, ly + 44, lead, f_lead, INK, 2)
    f_sub = font(SANS, 21)
    sub = wrap(d, "German embassy in Kyiv damaged in overnight "
                  "strikes across the country, officials say",
               f_sub, lw - 448)
    text_block(d, tx, y + 8, sub, f_sub, (60, 60, 60), 2)

    # ---- 2x2 grid -------------------------------------------------
    gy = 460
    gw, gh = (W - 2 * (M + 10) - 16) // 2, 186
    stories = [
        ("NEW JERSEY  •  CRIME", "TWO CHILDREN AND A POLICE OFFICER KILLED",
         "A man killed two children and an officer in New Jersey.",
         scene_jersey),
        ("UNITED STATES  •  POLITICS", "TRUMP CONDEMNS AIRPORT NAME CHANGE",
         "President attacks the vote to strip John Wayne's name from a "
         "California airport.", scene_airport),
        ("CHILE  •  SOUTH AMERICA", "CHILE FREES FRENCH ATHLETES",
         "Runners held after posing at an off-limits desert geoglyph are "
         "freed by a judge.", scene_chile),
        ("TECH  •  WASHINGTON", "NVIDIA CHIEF FACES SENATE TODAY",
         "Jensen Huang to be questioned in public over AI chips reaching "
         "China.", scene_nvidia),
    ]
    for i, (kick, head, sub, scene) in enumerate(stories):
        px = M + 10 + (i % 2) * (gw + 16)
        py = gy + (i // 2) * (gh + 14)
        d.rectangle([px, py, px + gw, py + gh], outline=INK, width=2)
        scene(d, px + 2, py + 2, 168, gh - 4)
        tx = px + 182
        d.text((tx, py + 10), kick, font=font(SANS_B, 14), fill=RED)
        f_h = font(SANS_B, 22)
        lines = wrap(d, head, f_h, gw - 196)
        y = text_block(d, tx, py + 32, lines, f_h, INK, 1)
        f_s = font(SANS, 16)
        slines = wrap(d, sub, f_s, gw - 196)
        text_block(d, tx, y + 4, slines, f_s, (60, 60, 60), 1)

    # ---- bottom strip: Sussex -------------------------------------
    by = gy + 2 * gh + 28
    bh = 96
    d.rectangle([M + 10, by, W - M - 10, by + bh], outline=INK, width=2)
    scene_sussex(d, M + 12, by + 2, 150, bh - 4)
    tx = M + 178
    d.text((tx, by + 12), "UNITED KINGDOM  •  ROYALS",
           font=font(SANS_B, 14), fill=RED)
    d.text((tx, by + 34), "HARRY AND MEGHAN DENIED EXTRA POLICE PROTECTION",
           font=font(SANS_B, 24), fill=INK)
    d.text((tx, by + 66), "Couple to keep relying on private security "
           "after a UK review of their arrangements.",
           font=font(SANS, 17), fill=(60, 60, 60))

    # footer
    f_f = font(SANS, 14)
    d.text((W // 2, H - 44), "Sources: BBC, Reuters  •  Thursday 3 "
           "December 2026", font=f_f, fill=GREY, anchor="ma")
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    draw()
    print("wrote entry.png")
