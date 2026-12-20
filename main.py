#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist - a wordless comic image.

A proud guard dog holds a ladder steady while a raccoon steals the
cookie jar from a high kitchen shelf. Pure PIL shapes, no text.
Deterministic, offline, 1024x1024.
"""
from PIL import Image, ImageDraw
import math

W = H = 1024
OUT = "output.png"

INK = (58, 38, 28)
WALL = (168, 216, 199)
WALL_D = (140, 196, 178)
FLOOR = (196, 138, 92)
FLOOR_D = (170, 112, 70)
CREAM = (255, 243, 214)
GOLD = (232, 164, 76)
GOLD_D = (196, 124, 48)
GOLD_L = (250, 205, 130)
GREY = (128, 134, 146)
GREY_D = (84, 90, 104)
GREY_L = (205, 210, 218)
RED = (214, 64, 64)
WOOD = (146, 96, 58)
WOOD_L = (180, 128, 80)
COOKIE = (205, 145, 82)
CHOCO = (92, 54, 34)
GLASS = (205, 235, 240)


def ell(d, box, fill, outline=INK, width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def line(d, pts, fill=INK, width=8):
    d.line(pts, fill=fill, width=width, joint="curve")


def cookie(d, cx, cy, r):
    ell(d, [cx - r, cy - r, cx + r, cy + r], COOKIE, width=5)
    for dx, dy in [(-0.4, -0.3), (0.35, -0.45), (0.05, 0.1), (-0.45, 0.4), (0.45, 0.35)]:
        cr = max(4, int(r * 0.18))
        d.ellipse([cx + dx * r - cr, cy + dy * r - cr,
                   cx + dx * r + cr, cy + dy * r + cr], fill=CHOCO)


def sparkle(d, cx, cy, r, fill=(255, 214, 84)):
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
           (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
           (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
           (cx - r * 0.28, cy - r * 0.28)]
    d.polygon(pts, fill=fill, outline=INK)


def draw():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- kitchen backdrop ----
    d.rectangle([0, 0, W, 812], fill=WALL)
    for x in range(0, W, 128):  # subtle wall tiles
        line(d, [(x, 0), (x, 812)], fill=WALL_D, width=3)
    for y in range(0, 812, 128):
        line(d, [(0, y), (W, y)], fill=WALL_D, width=3)
    d.rectangle([0, 812, W, H], fill=FLOOR)
    line(d, [(0, 812), (W, 812)], width=8)
    for x in range(-200, W + 200, 170):
        line(d, [(x, H), (x + 120, 812)], fill=FLOOR_D, width=5)

    # window, top-left (kitchen cue, no lettering)
    d.rounded_rectangle([48, 56, 300, 308], 18, fill=(190, 228, 245),
                        outline=INK, width=8)
    line(d, [(174, 56), (174, 308)], width=7)
    line(d, [(48, 182), (300, 182)], width=7)
    ell(d, [86, 84, 150, 148], (255, 214, 84), width=5)          # sun
    ell(d, [196, 96, 282, 140], (255, 255, 255), width=5)        # cloud
    ell(d, [70, 226, 150, 262], (255, 255, 255), width=5)

    # wall clock, mid-left (blank face, no numerals)
    ell(d, [356, 84, 452, 180], CREAM, width=7)
    line(d, [(404, 132), (404, 102)], width=7)
    line(d, [(404, 132), (428, 144)], width=7)
    ell(d, [396, 124, 412, 140], RED, width=3)

    # ---- high shelf, top-right: the prize zone ----
    d.rectangle([556, 238, 996, 272], fill=WOOD, outline=INK, width=7)
    for bx in (610, 920):
        d.polygon([(bx, 272), (bx + 44, 272), (bx, 330)], fill=WOOD_L, outline=INK)
    # plain jars on the shelf (blank, no labels)
    for jx, jw, jh, col in [(576, 62, 96, (240, 180, 90)), (652, 52, 76, (214, 110, 90))]:
        d.rounded_rectangle([jx, 238 - jh, jx + jw, 238], 12, fill=col,
                            outline=INK, width=6)
        d.rectangle([jx + 4, 238 - jh - 16, jx + jw - 4, 238 - jh + 4],
                    fill=WOOD_L, outline=INK, width=5)

    # giant cookie jar being stolen, far right of shelf
    jar = [836, 62, 982, 238]
    d.rounded_rectangle(jar, 26, fill=GLASS, outline=INK, width=8)
    for cx, cy, r in [(884, 196, 34), (938, 202, 32), (910, 146, 34),
                      (872, 112, 26), (946, 118, 28)]:
        cookie(d, cx, cy, r)
    d.rounded_rectangle(jar, 26, outline=INK, width=8)
    # lid tipped open, leaning on the rim
    d.polygon([(828, 70), (962, 26), (986, 58), (852, 104)], fill=RED, outline=INK)
    line(d, [(828, 70), (962, 26), (986, 58), (852, 104), (828, 70)], width=6)

    # ---- ladder: bold diagonal from floor to shelf ----
    # rails
    rail_l = [(352, 918), (636, 262)]
    rail_r = [(492, 918), (776, 262)]
    for rail in (rail_l, rail_r):
        line(d, rail, fill=INK, width=34)
        line(d, rail, fill=WOOD_L, width=22)
    # rungs
    for t in [0.10, 0.24, 0.38, 0.52, 0.66, 0.80, 0.93]:
        x1 = rail_l[0][0] + (rail_l[1][0] - rail_l[0][0]) * t
        y1 = rail_l[0][1] + (rail_l[1][1] - rail_l[0][1]) * t
        x2 = rail_r[0][0] + (rail_r[1][0] - rail_r[0][0]) * t
        y2 = rail_r[0][1] + (rail_r[1][1] - rail_r[0][1]) * t
        line(d, [(x1, y1), (x2, y2)], fill=INK, width=26)
        line(d, [(x1, y1), (x2, y2)], fill=WOOD, width=15)

    # falling cookies escaping the jar, clear of the raccoon
    cookie(d, 612, 420, 26)
    cookie(d, 668, 560, 22)
    cookie(d, 902, 612, 26)

    # ---- raccoon at the top, hugging the jar, thoroughly pleased ----
    # striped tail curling behind, right side
    for i, (tx, ty, tr) in enumerate([(884, 420, 44), (922, 372, 42),
                                      (930, 318, 38), (912, 268, 34)]):
        ell(d, [tx - tr, ty - tr, tx + tr, ty + tr],
            GREY if i % 2 == 0 else GREY_D, width=6)
    # body standing on a rung, leaning into the jar
    ell(d, [688, 300, 884, 512], GREY, width=8)
    ell(d, [736, 372, 852, 500], GREY_L, width=5)               # belly
    # feet gripping the rung
    ell(d, [700, 486, 782, 532], GREY_D, width=6)
    ell(d, [800, 486, 882, 532], GREY_D, width=6)
    # arm stretched to the jar
    line(d, [(836, 368), (908, 210)], fill=INK, width=44)
    line(d, [(836, 368), (908, 210)], fill=GREY, width=30)
    ell(d, [876, 172, 936, 228], GREY_D, width=6)               # paw on jar
    # other arm clutching a stolen cookie to its chest
    line(d, [(716, 386), (768, 440)], fill=INK, width=40)
    line(d, [(716, 386), (768, 440)], fill=GREY, width=27)
    cookie(d, 786, 452, 40)
    # head with mask
    ell(d, [676, 128, 884, 330], GREY, width=8)
    for ex in (700, 824):                                       # ears
        d.polygon([(ex, 168), (ex + 28, 96), (ex + 62, 160)], fill=GREY, outline=INK)
        d.polygon([(ex + 16, 156), (ex + 30, 120), (ex + 48, 152)], fill=GREY_L)
    ell(d, [716, 226, 844, 330], CREAM, width=5)                # muzzle area
    # bandit mask
    d.rounded_rectangle([684, 186, 876, 258], 36, fill=GREY_D, outline=INK, width=6)
    for ex in (742, 818):                                       # happy eyes
        ell(d, [ex - 26, 196, ex + 26, 248], (255, 255, 255), width=5)
        ell(d, [ex - 11, 210, ex + 11, 238], INK, width=3)
        ell(d, [ex - 4, 212, ex + 5, 222], (255, 255, 255), width=1)
    ell(d, [762, 262, 798, 292], INK, width=4)                  # nose
    d.pieslice([742, 272, 818, 336], 15, 165, fill=(120, 52, 48),
               outline=INK, width=5)                           # open pleased grin
    ell(d, [764, 306, 796, 330], (244, 130, 150), width=3)      # tongue tip
    ell(d, [700, 272, 742, 302], (244, 160, 150), outline=None, width=1)  # blush
    ell(d, [820, 272, 862, 302], (244, 160, 150), outline=None, width=1)

    # ---- guard dog at the base: braced, gripping both rails, dopey pride ----
    # wagging tail with motion arcs
    line(d, [(118, 742), (44, 646)], fill=INK, width=40)
    line(d, [(118, 742), (44, 646)], fill=GOLD, width=26)
    for r in (58, 92):
        d.arc([44 - r, 646 - r, 44 + r, 646 + r], 200, 320, fill=INK, width=6)
    # hind legs / feet planted wide
    ell(d, [96, 846, 252, 922], GOLD, width=8)
    ell(d, [300, 856, 452, 930], GOLD, width=8)
    for tx in (150, 196, 356, 402):
        line(d, [(tx, 884), (tx, 916)], width=6)
    # big body, chest puffed toward the ladder
    ell(d, [92, 560, 472, 900], GOLD, width=9)
    ell(d, [216, 640, 452, 884], GOLD_L, width=5)               # chest/belly
    # arms reaching up to grip the ladder rails (paws centred ON the rails:
    # left rail passes ~(506,560), right rail ~(602,664))
    line(d, [(392, 656), (506, 560)], fill=INK, width=58)
    line(d, [(392, 656), (506, 560)], fill=GOLD, width=42)
    line(d, [(420, 724), (602, 664)], fill=INK, width=58)
    line(d, [(420, 724), (602, 664)], fill=GOLD, width=42)
    # paws wrapped on the rails (drawn over rails = gripping)
    ell(d, [464, 518, 548, 602], GOLD_L, width=7)
    ell(d, [560, 622, 644, 706], GOLD_L, width=7)
    for px, py in [(490, 538), (516, 532), (586, 642), (612, 636)]:
        line(d, [(px, py), (px + 8, py + 34)], width=6)
    # red guard collar with round tag (blank)
    d.polygon([(150, 586), (392, 540), (408, 600), (168, 652)], fill=RED, outline=INK)
    ell(d, [268, 600, 330, 662], (255, 214, 84), width=6)
    # head, tilted up toward the raccoon
    ell(d, [96, 322, 428, 632], GOLD, width=9)
    # floppy ears
    ell(d, [78, 356, 196, 596], GOLD_D, width=8)
    ell(d, [352, 330, 452, 540], GOLD_D, width=8)
    # muzzle pointing up-right
    ell(d, [226, 470, 440, 618], GOLD_L, width=7)
    ell(d, [368, 462, 448, 534], INK, width=5)                  # nose
    ell(d, [386, 474, 414, 496], (255, 255, 255), outline=None, width=1)
    # open dopey grin with tongue lolling out
    d.pieslice([252, 500, 420, 640], 10, 150, fill=(120, 52, 48), outline=INK, width=6)
    ell(d, [296, 566, 372, 672], (244, 130, 150), width=6)      # tongue
    line(d, [(334, 584), (334, 646)], fill=(214, 96, 120), width=6)
    # eyes gazing up at the thief, proud brows
    for ex, ey in [(196, 440), (308, 420)]:
        ell(d, [ex - 34, ey - 38, ex + 34, ey + 38], (255, 255, 255), width=6)
        ell(d, [ex + 2, ey - 34, ex + 30, ey - 2], INK, width=3)   # pupil up-right
        ell(d, [ex + 12, ey - 30, ex + 22, ey - 18], (255, 255, 255), width=1)
    d.arc([156, 352, 236, 402], 200, 340, fill=INK, width=10)   # raised proud brows
    d.arc([272, 332, 352, 382], 200, 340, fill=INK, width=10)
    ell(d, [132, 500, 182, 536], (244, 160, 150), outline=None, width=1)  # blush

    # crumbs + sparkles: the heist is going great
    for cx, cy in [(620, 940), (700, 966), (560, 972), (820, 934)]:
        cookie(d, cx, cy, 20)
    sparkle(d, 520, 330, 30)
    sparkle(d, 470, 180, 24)
    sparkle(d, 950, 560, 26)

    img.save(OUT)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    draw()
