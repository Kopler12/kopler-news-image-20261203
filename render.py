#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Thursday 3 December 2026.

A newspaper front page with the six stories that defined the day, each with
a flat drawn scene, a kicker, a headline and a short summary, plus a footer
ticker of smaller news. Deterministic: re-running produces identical bytes.
Requires Pillow; run: python3 render.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (248, 244, 232)
INK = (26, 26, 26)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_beijing(d, x, y, w, h):
    """Armoured train arriving in Beijing; a red gate and two leaders."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    d.ellipse([x + w - 110, y + 12, x + w - 46, y + 76], fill=(250, 214, 130))
    # distant wall silhouette
    d.rectangle([x, y + h - 58, x + w, y + h - 44], fill=(150, 168, 186))
    for wx in range(0, w, 64):
        d.rectangle([x + wx + 8, y + h - 78, x + wx + 28, y + h - 44],
                    fill=(150, 168, 186))
    # red gate (Tiananmen-style, simplified)
    gx, gy, gw, gh = x + 40, y + 34, 240, h - 34
    d.polygon([(gx - 14, gy + 16), (gx + gw + 14, gy + 16),
               (gx + gw - 6, gy - 14), (gx + 6, gy - 14)], fill=(122, 32, 22))
    d.rectangle([gx, gy + 16, gx + gw, gy + gh], fill=(178, 34, 34))
    d.rectangle([gx + 14, gy + 30, gx + gw - 14, gy + 44], fill=(240, 220, 160))
    for cx in range(gx + 22, gx + gw - 10, 34):
        d.rectangle([cx, gy + 52, cx + 12, gy + gh - 26], fill=(240, 220, 160))
    d.arc([gx + gw // 2 - 26, gy + gh - 34, gx + gw // 2 + 26, gy + gh + 18],
          180, 360, fill=(240, 220, 160), width=5)
    d.rectangle([gx + gw // 2 - 18, gy + gh - 20, gx + gw // 2 + 18, gy + gh],
                fill=(90, 20, 14))
    # flags on the gate
    for fx in (gx + 30, gx + gw - 30):
        d.line([fx, gy - 26, fx, gy + 16], fill=(90, 20, 14), width=3)
        d.polygon([(fx, gy - 26), (fx + 26, gy - 19), (fx, gy - 12)],
                  fill=(200, 40, 30))
    # armoured train, front three-quarter view
    tx, ty, tw, th = x + 340, y + h - 62, 560, 62
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=12, fill=(31, 58, 95))
    d.rounded_rectangle([tx + 8, ty + 8, tx + 150, ty + 34], radius=6,
                        fill=(180, 210, 235))
    for i in range(5):
        d.rectangle([tx + 170 + i * 74, ty + 10, tx + 228 + i * 74, ty + 32],
                    fill=(180, 210, 235))
    d.ellipse([tx + tw - 46, ty + 40, tx + tw - 22, ty + 56], fill=(250, 220, 90))
    d.ellipse([tx + 20, ty + 40, tx + 44, ty + 56], fill=(250, 220, 90))
    d.rectangle([tx, ty + th - 8, tx + tw, ty + th], fill=(20, 34, 56))
    # two figures shaking hands in front of the gate
    for fx, suit in ((x + 300, (30, 42, 66)), (x + 356, (60, 60, 60))):
        d.ellipse([fx, y + h - 96, fx + 22, y + h - 74], fill=(232, 190, 150))
        d.polygon([(fx - 2, y + h - 76), (fx + 24, y + h - 76),
                   (fx + 30, y + h - 30), (fx - 8, y + h - 30)], fill=suit)
        d.rectangle([fx + 6, y + h - 76, fx + 16, y + h - 52], fill=(245, 245, 245))
    d.line([x + 322, y + h - 58, x + 356, y + h - 58], fill=(232, 190, 150),
           width=5)


def scene_buffett(d, x, y, w, h):
    """Warren Buffett: portrait, white hair and glasses, rising chart."""
    d.rectangle([x, y, x + w, y + h], fill=(243, 233, 210))
    # rising chart behind
    pts = [(x + 8, y + h - 10), (x + 90, y + h - 26), (x + 170, y + h - 20),
           (x + 250, y + h - 40), (x + 330, y + h - 34), (x + 410, y + h - 54)]
    d.line(pts, fill=(46, 125, 50), width=4)
    d.polygon(pts + [(x + 410, y + h), (x + 8, y + h)], fill=(200, 225, 190))
    d.polygon([(x + 410, y + h - 54), (x + 410, y + h - 68),
               (x + 432, y + h - 54)], fill=(46, 125, 50))
    # portrait: shoulders, head, white hair, glasses
    cx = x + w // 2
    d.polygon([(cx - 96, y + h), (cx - 78, y + h - 34), (cx - 42, y + h - 44),
               (cx + 42, y + h - 44), (cx + 78, y + h - 34), (cx + 96, y + h)],
              fill=(31, 42, 68))
    d.polygon([(cx - 11, y + h - 42), (cx + 11, y + h - 42), (cx + 16, y + h - 12),
               (cx - 16, y + h - 12)], fill=(245, 245, 245))
    d.polygon([(cx - 9, y + h - 40), (cx + 9, y + h - 40), (cx + 20, y + h - 16),
               (cx - 20, y + h - 16)], fill=(178, 34, 34))
    d.ellipse([cx - 40, y + 6, cx + 40, y + 70], fill=(232, 190, 150))
    d.pieslice([cx - 42, y + 2, cx + 42, y + 50], 180, 360, fill=(245, 245, 245))
    d.pieslice([cx - 42, y + 10, cx - 22, y + 52], 90, 270, fill=(245, 245, 245))
    d.pieslice([cx + 22, y + 10, cx + 42, y + 52], 270, 90, fill=(245, 245, 245))
    for ex in (cx - 24, cx + 6):
        d.ellipse([ex, y + 34, ex + 18, y + 52], outline=(40, 40, 40), width=3)
    d.line([cx - 6, y + 43, cx + 6, y + 43], fill=(40, 40, 40), width=3)
    d.arc([cx - 14, y + 54, cx + 14, y + 68], 0, 180, fill=(120, 70, 50),
          width=3)
    # "96" tribute ribbon
    d.rectangle([x + 10, y + 8, x + 88, y + 34], fill=(26, 26, 26))
    d.text((x + 17, y + 12), "AGE 96", font=font(SANS_B, 17), fill=(250, 220, 90))


def scene_quake(d, x, y, w, h):
    """Aleutian quake: island volcano, big waves, seismograph zigzag."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 69, 107))
    d.ellipse([x + w - 96, y + 10, x + w - 40, y + 66], fill=(250, 214, 130))
    # island with volcano
    d.polygon([(x + 120, y + h - 30), (x + 200, y + 30), (x + 280, y + h - 30)],
              fill=(107, 58, 42))
    d.polygon([(x + 188, y + 30), (x + 212, y + 30), (x + 222, y + 52),
               (x + 178, y + 52)], fill=(232, 89, 12))
    d.polygon([(x + 196, y + 52), (x + 204, y + 52), (x + 212, y + 86),
               (x + 188, y + 86)], fill=(232, 89, 12))
    d.polygon([(x + 40, y + h - 30), (x + 360, y + h - 30), (x + 420, y + h),
               (x, y + h)], fill=(46, 74, 58))
    # waves
    for wy in (y + h - 22, y + h - 8):
        d.arc([x - 40, wy - 26, x + 90, wy + 26], 180, 360, fill=(255, 255, 255),
              width=5)
        d.arc([x + 300, wy - 26, x + 430, wy + 26], 180, 360,
              fill=(255, 255, 255), width=5)
    # seismograph zigzag
    zx, zy = x + 12, y + 14
    pts = [(zx, zy + 12)]
    for i, dy in enumerate([0, -10, 12, -14, 10, -6, 12, -16, 8, -10, 4, 0]):
        pts.append((zx + 14 * (i + 1), zy + 12 + dy))
    d.line(pts, fill=(255, 255, 255), width=3)
    # tsunami warning triangle
    tx, ty = x + w - 92, y + h - 74
    d.polygon([(tx + 34, ty), (tx + 68, ty + 60), (tx, ty + 60)],
              fill=(245, 197, 24))
    d.rectangle([tx + 30, ty + 22, tx + 38, ty + 42], fill=(26, 26, 26))
    d.rectangle([tx + 30, ty + 46, tx + 38, ty + 54], fill=(26, 26, 26))


def scene_india(d, x, y, w, h):
    """India: parliament colonnade, ballot box, tricolour band."""
    d.rectangle([x, y, x + w, y + h], fill=(247, 234, 215))
    # tricolour band across the top
    d.rectangle([x, y, x + w, y + 8], fill=(255, 153, 51))
    d.rectangle([x, y + 8, x + w, y + 16], fill=(245, 245, 245))
    d.rectangle([x, y + 16, x + w, y + 24], fill=(19, 136, 8))
    # parliament: round colonnade building
    bx, by, bw = x + 40, y + 34, 230
    d.ellipse([bx, by, bx + bw, by + 14], fill=(181, 118, 58))
    d.rectangle([bx + 8, by + 7, bx + bw - 8, by + 14], fill=(181, 118, 58))
    for i in range(7):
        cx = bx + 16 + i * 31
        d.rectangle([cx, by + 14, cx + 11, by + 46], fill=(140, 90, 43))
    d.rectangle([bx, by + 46, bx + bw, by + 54], fill=(140, 90, 43))
    d.rectangle([bx + 88, by - 4, bx + 142, by + 7], fill=(181, 118, 58))
    d.polygon([(bx + 82, by - 4), (bx + 148, by - 4), (bx + 115, by - 18)],
              fill=(122, 74, 34))
    # ballot box with a tick
    qx, qy = x + 320, y + 36
    d.rectangle([qx, qy, qx + 84, qy + 48], fill=(43, 76, 126))
    d.rectangle([qx - 6, qy - 8, qx + 90, qy + 4], fill=(31, 58, 95))
    d.rectangle([qx + 30, qy - 5, qx + 54, qy + 2], fill=(26, 26, 26))
    d.line([(qx + 14, qy + 26), (qx + 34, qy + 42), (qx + 70, qy + 10)],
           fill=(255, 255, 255), width=6)


def scene_un(d, x, y, w, h):
    """UN report: globe with olive branches over a damaged clinic."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 235, 245))
    # globe
    cx, cy, r = x + 104, y + 48, 36
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(43, 108, 176))
    d.ellipse([cx - 20, cy - 22, cx - 2, cy - 4], fill=(255, 255, 255))
    d.ellipse([cx + 4, cy + 6, cx + 24, cy + 24], fill=(255, 255, 255))
    d.ellipse([cx - 8, cy + 14, cx + 10, cy + 28], fill=(255, 255, 255))
    # olive branches
    for side in (-1, 1):
        bx0 = cx + side * 50
        d.arc([bx0 - 20, cy - 24, bx0 + 20, cy + 36], 0, 360,
              fill=(47, 125, 50), width=2)
        for ly in (-14, 2, 18):
            d.ellipse([bx0 - 10, cy + ly, bx0 + 2, cy + ly + 10],
                      fill=(47, 125, 50))
    # damaged clinic building, lower right
    bx, by = x + 252, y + 30
    d.rectangle([bx, by, bx + 176, by + 56], fill=(200, 200, 196))
    d.polygon([(bx + 58, by), (bx + 112, by), (bx + 85, by + 24)],
              fill=(120, 120, 116))
    for i in range(4):
        d.rectangle([bx + 12 + i * 42, by + 10, bx + 34 + i * 42, by + 28],
                    fill=(90, 110, 130))
    d.rectangle([bx + 72, by + 36, bx + 98, by + 56], fill=(90, 90, 88))
    # red cross emblem
    kx, ky = x + 264, y + 62
    d.rectangle([kx, ky, kx + 30, ky + 9], fill=(192, 57, 43))
    d.rectangle([kx + 10, ky - 10, kx + 20, ky + 19], fill=(192, 57, 43))


def scene_oil(d, x, y, w, h):
    """Hormuz: tanker in the strait, derrick, barrel, satellite above.

    Drawn relative to the box size, so it fits both a tall scene and the
    short full-width strip used for story 6.
    """
    d.rectangle([x, y, x + w, y + h], fill=(246, 217, 168))
    sun_r = max(8, h // 5)
    d.ellipse([x + w - sun_r - 8, y + 4, x + w - 8, y + 4 + 2 * sun_r],
              fill=(232, 89, 12))
    # satellite with panels, top left
    sx, sy = x + 8, y + 5
    sw = max(16, w // 11)
    sh = max(7, sw // 2)
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(220, 225, 230))
    d.rectangle([sx - sw // 2, sy + 1, sx, sy + sh - 1], fill=(43, 108, 176))
    d.rectangle([sx + sw, sy + 1, sx + sw + sw // 2, sy + sh - 1],
                fill=(43, 108, 176))
    # sea
    sea_y = y + int(h * 0.52)
    d.rectangle([x, sea_y, x + w, y + h], fill=(31, 78, 121))
    d.arc([x + 8, sea_y + 3, x + 76, sea_y + 17], 180, 360,
          fill=(255, 255, 255), width=3)
    # tanker
    tw = int(w * 0.58)
    th = max(12, int(h * 0.30))
    tx, ty = x + 10, sea_y + 2
    d.polygon([(tx, ty + th // 2), (tx + tw, ty + th // 2),
               (tx + tw - 10, ty + th), (tx + 6, ty + th)], fill=(51, 51, 51))
    cw_ = tw // 3
    for i, col in enumerate(((192, 57, 43), (39, 174, 96), (245, 197, 24))):
        d.rectangle([tx + 6 + i * cw_, ty, tx + 6 + (i + 1) * cw_ - 2,
                     ty + th // 2], fill=col)
    # derrick on the far shore
    dx = x + w - 64
    d.polygon([(dx, sea_y + 22), (dx + 11, sea_y - 4), (dx + 22, sea_y + 22)],
              fill=(40, 40, 40))
    # barrel with price, bottom right
    bx, by = x + w - 40, y + h - 24
    d.ellipse([bx, by, bx + 32, by + 7], fill=(43, 108, 176))
    d.rectangle([bx, by + 3, bx + 32, by + 20], fill=(43, 108, 176))
    d.text((bx + 3, by + 6), "$96", font=font(SANS_B, 11),
           fill=(255, 255, 255))


STORIES = [
    dict(kicker="ASIA · CHINA — LEAD", scene=scene_beijing,
         headline="KIM JONG UN IN BEIJING",
         summary="North Korea's leader arrives by armoured train for his "
                 "first state visit to China in 15 years, and meets "
                 "President Xi Jinping."),
    dict(kicker="AMERICAS · BUSINESS", scene=scene_buffett,
         headline="WARREN BUFFETT DEAD AT 96",
         summary="The Berkshire Hathaway chairman and legendary investor "
                 "dies; tributes pour in from around the world."),
    dict(kicker="AMERICAS · ALASKA", scene=scene_quake,
         headline="7.5 QUAKE OFF ALEUTIAN ISLANDS",
         summary="A magnitude 7.5 earthquake strikes near the Aleutian "
                 "Islands; a tsunami warning is issued."),
    dict(kicker="ASIA · INDIA", scene=scene_india,
         headline="LOK SABHA PASSES DELIMITATION BILL",
         summary="India's lower house votes 363 in favour: parliament "
                 "grows to 850 seats, with 33% reserved for women."),
    dict(kicker="MIDDLE EAST · UNITED NATIONS", scene=scene_un,
         headline="UN: ISRAEL COMMITTED WAR CRIMES IN LEBANON",
         summary="A UN report accuses Israel of war crimes in Lebanon; "
                 "two MSF staff are killed in an Israeli strike on a "
                 "Gaza clinic."),
    dict(kicker="ENERGY · MARKETS", scene=scene_oil,
         headline="BRENT ABOVE $96 AS HORMUZ FEARS GROW",
         summary="Brent crude tops $96 a barrel on fears of shipping "
                 "disruption in the Strait of Hormuz; the Washington "
                 "Post reports Iran used Starlink in an attack on "
                 "US forces."),
]

TICKER = ("MICHAEL CAINE DEAD AT 93  ·  OXFORD WORD OF THE YEAR 2026: "
          "'SLOPAGANDA'  ·  INDIA v NEW ZEALAND 2ND TEST ENDS IN A DRAW, "
          "SERIES 0-0  ·  FLASH FLOOD WARNINGS IN LOS ANGELES AS WINTER "
          "STORM NEARS  ·  M6.8 QUAKE SHAKES SOUTHERN MEXICO")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.line([MARGIN, 26, W - MARGIN, 26], fill=RULE, width=3)
    mast = font(SERIF_B, 76)
    d.text((W // 2, 34), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    d.line([MARGIN, 122, W - MARGIN, 122], fill=RULE, width=2)
    d.line([MARGIN, 126, W - MARGIN, 126], fill=RULE, width=1)

    # --- dateline strip ---
    d.text((MARGIN, 136), "THURSDAY · 3 DECEMBER 2026", font=font(SANS_B, 21),
           fill=RED)
    d.text((W - MARGIN, 138), "THE DAY'S NEWS IN ONE PAGE",
           font=font(SANS, 15), fill=GREY, anchor="ra")
    d.line([MARGIN, 164, W - MARGIN, 164], fill=RULE, width=2)

    # --- lead story (full width) ---
    lead = STORIES[0]
    sy = 174
    d.rectangle([MARGIN, sy, W - MARGIN, sy + 138], outline=INK, width=2)
    lead["scene"](d, MARGIN + 2, sy + 2, CW - 4, 134)
    y = sy + 146
    d.text((MARGIN, y), lead["kicker"], font=font(SANS_B, 15), fill=RED)
    y += 22
    d.text((MARGIN, y), lead["headline"], font=font(SERIF_B, 32), fill=INK)
    y += 42
    sum_lines = wrap(d, lead["summary"], font(SANS, 19), CW)
    y = draw_lines(d, sum_lines, MARGIN, y, font(SANS, 19), INK, 24)
    d.line([MARGIN, 440, W - MARGIN, 440], fill=RULE, width=2)

    # --- grid: stories 2-5, two columns x two rows ---
    col_w = (CW - 20) // 2
    row_y = [450, 670]
    for idx, story in enumerate(STORIES[1:5]):
        col = idx % 2
        ry = row_y[idx // 2]
        x = MARGIN + col * (col_w + 20)
        d.rectangle([x, ry, x + col_w, ry + 96], outline=INK, width=2)
        story["scene"](d, x + 2, ry + 2, col_w - 4, 92)
        yy = ry + 102
        d.text((x, yy), story["kicker"], font=font(SANS_B, 13), fill=RED)
        yy += 19
        hl = wrap(d, story["headline"], font(SERIF_B, 21), col_w)
        yy = draw_lines(d, hl, x, yy, font(SERIF_B, 21), INK, 23)
        yy += 3
        sl = wrap(d, story["summary"], font(SANS, 15), col_w)
        draw_lines(d, sl, x, yy, font(SANS, 15), INK, 17)
    d.line([MARGIN, 896, W - MARGIN, 896], fill=RULE, width=2)

    # --- story 6: full-width strip ---
    s6 = STORIES[5]
    sy6 = 904
    d.rectangle([MARGIN, sy6, MARGIN + 190, sy6 + 62], outline=INK, width=2)
    s6["scene"](d, MARGIN + 2, sy6 + 2, 186, 58)
    tx = MARGIN + 204
    d.text((tx, sy6), s6["kicker"], font=font(SANS_B, 13), fill=RED)
    d.text((tx, sy6 + 19), s6["headline"], font=font(SERIF_B, 21), fill=INK)
    s6_lines = wrap(d, s6["summary"], font(SANS, 14), CW - 204)
    draw_lines(d, s6_lines, tx, sy6 + 43, font(SANS, 14), INK, 16)

    # --- footer ticker ---
    d.rectangle([0, 978, W, H], fill=(26, 26, 26))
    tick_lines = wrap(d, TICKER, font(SANS, 14), W - 24)
    draw_lines(d, tick_lines, 12, 982, font(SANS, 14), (245, 245, 245), 17)

    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render().save(out, "PNG", optimize=True)
    print("wrote", out)
