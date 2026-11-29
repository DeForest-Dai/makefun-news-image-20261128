#!/usr/bin/env python3
"""Saturday broadsheet for 28 November 2026 (make.fun news-image-20261128).

Forty stories, each one an event of Saturday 28 November 2026 or first
reported that day, credited to the outlet named on the page. Drawn with
PIL at double size and reduced to 1024x1024. Fully deterministic: the
same code always writes the same entry.png bytes.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
SIDE = 1024 * SCALE
MARGIN = 24 * SCALE

PAPER = (250, 246, 236)
INK = (24, 22, 19)
MUTED = (108, 100, 86)
RULE = (196, 186, 160)
RED = (172, 30, 34)
DARKRED = (122, 20, 25)
BLUE = (31, 78, 120)
TEAL = (14, 108, 108)
VIOLET = (92, 58, 140)
ORANGE = (184, 92, 2)
GREEN = (46, 108, 52)
BODY = (52, 50, 44)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(round(size * SCALE)))


def wrap(d, text, fnt, width):
    out, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def put(d, x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def hrule(d, x0, x1, y, fill=INK, w=1.0):
    d.line([(x0, y), (x1, y)], fill=fill, width=max(1, int(round(w * SCALE))))


def vrule(d, x, y0, y1, fill=RULE, w=1.0):
    d.line([(x, y0), (x, y1)], fill=fill, width=max(1, int(round(w * SCALE))))


def starburst(d, cx, cy, r=11):
    for i in range(8):
        a = math.radians(i * 45 + 12)
        ln = (r if i % 2 == 0 else r * 0.62) * SCALE
        d.line([(cx, cy), (cx + ln * math.cos(a), cy - ln * math.sin(a))],
               fill=(255, 148, 32), width=max(1, int(2 * SCALE)))
    rr = 3 * SCALE
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 202, 64))


def number_chip(d, x, y, num, colour, w=16, h=13, pts=9.5):
    d.rectangle([x, y, x + w * SCALE, y + h * SCALE], fill=colour)
    put(d, x + w * SCALE / 2, y - 1 * SCALE, str(num), font(SANSB, pts),
        fill=(255, 255, 255), anchor="ma")


def stat_tag(d, right, bottom, big, small, colour=RED):
    fb = font(SERIF, 15)
    fs = font(SANSB, 6.5)
    tw, th = 58 * SCALE, 24 * SCALE
    x0 = right - tw - 4 * SCALE
    y0 = bottom - th - 4 * SCALE
    lw = d.textlength(small, font=fs)
    d.rectangle([right - 4 * SCALE - lw - 3 * SCALE, y0 - 12 * SCALE,
                 right - 4 * SCALE, y0 - 2 * SCALE], fill=PAPER)
    d.rectangle([x0, y0, x0 + tw, y0 + th], fill=colour)
    put(d, x0 + tw / 2, y0 + 2 * SCALE, big, fb, fill=(255, 255, 255),
        anchor="ma")
    put(d, right - 4 * SCALE, y0 - 10 * SCALE, small, fs, fill=colour,
        anchor="ra")


LEADS = [
    {"n": 1, "kick": "ASIA - DISASTER", "c": DARKRED, "art": "school",
     "head": "Blast at Afghan school kills 10, wounds 110",
     "body": "An explosives depot beside a primary and middle school in "
             "Asadabad, Kunar, blew up at 10 a.m. Officials blamed "
             "negligence; most of the wounded were children.",
     "src": "AP"},
    {"n": 2, "kick": "EUROPE - WAR", "c": BLUE, "art": "drones",
     "head": "Russia claims 1,246 drones downed; 10 killed",
     "body": "Moscow called it a near-record night. Ukraine said Russia "
             "launched 162 drones and 141 were stopped. Strikes killed "
             "10 across Ukraine, officials said Saturday.",
     "src": "AP"},
    {"n": 3, "kick": "ASIA - ELECTION", "c": TEAL, "art": "ballot",
     "head": "Taiwan votes: ruling party gains, capital holds",
     "body": "The DPP rose from 5 to at least 9 of 22 cities and "
             "counties and retook Taichung. The KMT kept Taipei. China "
             "sent 33 warplanes and 8 warships around the island.",
     "src": "REUTERS"},
]

CARDS = [
    {"n": 4, "kick": "ASIA - WAR", "c": VIOLET, "stat": "21",
     "sl": "DEAD AT WEDDING",
     "head": "Myanmar strike hits wedding venue",
     "body": "A bomb fell on preparations for a displaced couple in Moe Bye; 5 children among the dead. A Mrauk-U market was also hit.",
     "src": "AFP"},
    {"n": 5, "kick": "MIDDLE EAST - WAR", "c": DARKRED, "stat": "1",
     "sl": "CRUISE MISSILE STOPPED",
     "head": "Saudi defences down missile aimed at Riyadh",
     "body": "The coalition also destroyed a ballistic missile toward the south as Houthis claimed airport and energy strikes.",
     "src": "REUTERS"},
    {"n": 6, "kick": "OCEANIA - ELECTION", "c": TEAL, "stat": "12 yrs",
     "sl": "LABOR RULE ENDS",
     "head": "Conservatives oust Labor in Victoria",
     "body": "Jess Wilson, 36, will be the first elected female premier. Labor fell from 54 seats toward single figures.",
     "src": "REUTERS"},
    {"n": 7, "kick": "MIDDLE EAST - POLITICS", "c": DARKRED, "stat": "1st",
     "sl": "GO OFFERED TO RIVAL",
     "head": "Netanyahu offers Eisenkot first turn as PM",
     "body": "Facing loss of power, Netanyahu said he would step aside first in a unity government led by the ex-general.",
     "src": "REUTERS"},
    {"n": 8, "kick": "AMERICAS - RETAIL", "c": ORANGE, "stat": "$13.1bn",
     "sl": "ONLINE, +11%",
     "head": "Black Friday online spend hits record",
     "body": "Adobe Analytics put online sales at $13.1bn, above forecast, as shoppers bought toys, AI gadgets and essentials.",
     "src": "REUTERS"},
    {"n": 9, "kick": "AMERICAS - CRYPTO", "c": VIOLET, "stat": "-50%",
     "sl": "OVERNIGHT FALL",
     "head": "Trump-backed World Liberty token halves",
     "body": "The Trump family-backed token lost about half its value overnight, Reuters reported Saturday.",
     "src": "REUTERS"},
    {"n": 10, "kick": "AMERICAS - QUAKE", "c": ORANGE, "stat": "5.0",
     "sl": "OFF LOS ANGELES",
     "head": "Magnitude 5 quake rattles LA coast",
     "body": "The 9:30 a.m. quake off Manhattan Beach forced planes to go around; no major damage or injuries were reported.",
     "src": "AP - USGS"},
    {"n": 11, "kick": "EUROPE - CYBER", "c": BLUE, "stat": "DWP",
     "sl": "ATTACK CONFIRMED",
     "head": "UK confirms cyberattack on benefits dept",
     "body": "Pension and benefits portals stayed offline Saturday; payments continued, no data loss evidenced.",
     "src": "AP - REUTERS"},
    {"n": 12, "kick": "MIDDLE EAST - WAR", "c": DARKRED, "stat": "17",
     "sl": "MSF STAFF KILLED",
     "head": "Strike kills 2 MSF watchmen in Gaza",
     "body": "MSF said the marked clinic was hit late Friday; Israel called the men Hamas operatives, showing no evidence.",
     "src": "MSF - AP"},
    {"n": 13, "kick": "AMERICAS - BANKING", "c": ORANGE, "stat": "$5.9bn",
     "sl": "ASSETS SEIZED",
     "head": "Biggest US bank failure since 2024",
     "body": "Regulators closed Indiana's United Fidelity; First Citizens takes deposits. The FDIC cost was put at $1.83bn.",
     "src": "AP"},
    {"n": 14, "kick": "GLOBAL - LAW", "c": BLUE, "stat": "18-3",
     "sl": "TRIBUNAL VOTE",
     "head": "Court rejects bid to halt Falklands drilling",
     "body": "ITLOS refused Argentina's emergency plea over the Sea Lion field; drilling is not due before March 2027.",
     "src": "REUTERS"},
    {"n": 15, "kick": "EUROPE - ELECTION", "c": BLUE, "stat": "Sun",
     "sl": "SPAIN VOTES",
     "head": "Reflection day: right leads in Spain",
     "body": "Campaigns closed Friday. Final polls put the PP near 31% and Vox near 18%, enough together for a majority.",
     "src": "REUTERS"},
]

BRIEFS = [
    (16, "France marches draw 44,500; turnout falls sharply", "REUTERS"),
    (17, "UN rapporteur Albanese reaches Mexico after Costa Rica bar", "REUTERS"),
    (18, "EPA: no lead in drinking water after Iowa blast", "REUTERS"),
    (19, "China shoppers shun premium puffers; sub-500-yuan coats sell", "REUTERS"),
    (20, "Brentford rout Man Utd 4-0 on Pochettino home debut", "REUTERS"),
    (21, "Robinson beats Shiffrin to win Killington giant slalom", "REUTERS"),
    (22, "Blue Jays agree record $115M deal with Morejon", "REUTERS"),
    (23, "Wales rout Japan 40-10; Adams scores twice", "REUTERS"),
    (24, "Eight nations urge Palestinian elections by early 2027", "REUTERS"),
    (25, "Athletic and LaLiga condemn abuse of Williams brothers", "REUTERS"),
    (26, "EU delays plug-in hybrid rating update until 2030", "REUTERS"),
    (27, "Macy's 100th parade marches two days late", "AP"),
    (28, "Air Force: Cloud One breach spared critical systems", "AP"),
    (29, "Tbilisi marks two years of nightly pro-EU marches", "AP"),
    (30, "Albania Independence Day clashes; 8 hurt in Tirana", "AP - REUTERS"),
    (31, "Nigeria senator Idiat Adebule dies at 56", "REPORTS"),
    (32, "East Coast cleanup: 900,000 lost power in storm", "AP"),
    (33, "Palmeiras beat Estudiantes 1-0 for 4th Libertadores", "REUTERS"),
    (34, "All Blacks beat England 26-8 for Nations 3rd place", "REUTERS"),
    (35, "Malinin wins NHK Trophy with 305.31 total", "REUTERS"),
    (36, "Russell takes Qatar pole in 1:21.695", "REUTERS"),
    (37, "Alaves stun Real Madrid 2-1 at the Bernabeu", "LALIGA"),
    (38, "Matildas beat Colombia 3-1 in Canberra friendly", "REPORTS"),
    (39, "North Melbourne win third straight AFLW flag", "REPORTS"),
    (40, "Braves re-sign Dubon to 3-year, $30M deal", "AP"),
]

FIGURES = [
    ("1,246", "drones Russia claims downed overnight"),
    ("10 / 110", "dead / wounded at Kunar school"),
    ("$13.1bn", "US Black Friday online spend, +11%"),
    ("21", "killed at Myanmar wedding venue"),
    ("33 + 8", "Chinese warplanes + warships at Taiwan"),
]

EXCLUDED = (
    "Left out on purpose - other days' news: Germany's 556bn-euro budget "
    "(Fri 27 Nov) - Kenya cult verdict, 123 deaths (Fri 27 Nov) - Uganda "
    "Ebola trial launch (Fri 27 Nov) - OpenAI countersuit (Fri 27 Nov) - "
    "WHO measles report (27 Nov) - UK net migration 77,000 (26 Nov) - "
    "Canary boat, 14 dead (Fri 27 Nov) - Pacific Archer disabled "
    "(Fri 27 Nov) - Spain's vote itself (Sun 29 Nov)"
)


def art_school(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(232, 222, 198), outline=INK, width=max(1, SCALE // 2))
    put(d, x0 + 8 * SCALE, y0 + 6 * SCALE, "ASADABAD - KUNAR",
        font(SANSB, 8), fill=(110, 88, 52))
    ground = y1 - 0.18 * h
    d.rectangle([x0, ground, x1, y1], fill=(168, 148, 108))
    # school block with a collapsed corner
    bx, bw = x0 + 0.14 * w, 0.46 * w
    by = ground - 0.34 * h
    d.polygon([(bx, by), (bx + bw, by), (bx + bw, ground),
               (bx + 0.30 * bw, ground), (bx + 0.22 * bw, ground - 0.10 * h),
               (bx, ground - 0.06 * h)], fill=(214, 196, 158), outline=INK)
    d.rectangle([bx - 4 * SCALE, by - 5 * SCALE, bx + bw + 4 * SCALE, by],
                fill=(150, 70, 52), outline=INK)
    for fx in (0.08, 0.26, 0.62, 0.80):
        wx = bx + fx * bw
        d.rectangle([wx, by + 0.08 * h, wx + 0.10 * bw, by + 0.22 * h],
                    fill=(90, 110, 130), outline=INK)
    # depot shed at right
    sx = x0 + 0.68 * w
    d.rectangle([sx, ground - 0.20 * h, sx + 0.22 * w, ground],
                fill=(120, 116, 108), outline=INK)
    d.polygon([(sx - 3 * SCALE, ground - 0.20 * h),
               (sx + 0.11 * w, ground - 0.28 * h),
               (sx + 0.22 * w + 3 * SCALE, ground - 0.20 * h)],
              fill=(90, 86, 80), outline=INK)
    starburst(d, sx + 0.11 * w, ground - 0.30 * h, 12)
    for fx, fy in ((0.30, 0.30), (0.52, 0.22), (0.78, 0.34)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 4 * SCALE
        d.ellipse([px - r, py - r * 0.7, px + r, py + r * 0.7],
                  fill=(150, 144, 132))
    stat_tag(d, x1, y1, "10 / 110", "DEAD / WOUNDED", colour=DARKRED)


def art_drones(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(197, 211, 229), outline=INK, width=max(1, SCALE // 2))
    put(d, x0 + 8 * SCALE, y0 + 6 * SCALE, "OVERNIGHT - DRONE WAR",
        font(SANSB, 8), fill=(62, 82, 112))
    sil = (70, 78, 96)
    for fx, fh, fw in [(0.02, 0.34, 0.10), (0.13, 0.44, 0.09), (0.24, 0.30, 0.08),
                       (0.40, 0.40, 0.09), (0.58, 0.32, 0.08), (0.70, 0.46, 0.10),
                       (0.83, 0.36, 0.09), (0.93, 0.28, 0.07)]:
        d.rectangle([x0 + fx * w, y1 - fh * h, x0 + (fx + fw) * w, y1], fill=sil)
    for fx, fh in ((0.175, 0.44), (0.445, 0.40), (0.75, 0.46)):
        cx = x0 + fx * w
        top = y1 - fh * h
        d.polygon([(cx - 5 * SCALE, top), (cx + 5 * SCALE, top),
                   (cx, top - 9 * SCALE)], fill=sil)
        d.ellipse([cx - 4 * SCALE, top - 15 * SCALE, cx + 4 * SCALE,
                   top - 7 * SCALE], fill=sil)
    for fx, fy in ((0.05, 0.72), (0.16, 0.80), (0.43, 0.78), (0.73, 0.72),
                   (0.86, 0.78)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 1.2 * SCALE
        d.rectangle([px - r, py - r, px + r, py + r], fill=(255, 220, 130))
    for fx, fy in ((0.12, 0.22), (0.26, 0.16), (0.38, 0.26), (0.50, 0.18),
                   (0.62, 0.24), (0.74, 0.14), (0.86, 0.20)):
        dx, dy = x0 + fx * w, y0 + fy * h
        d.line([(dx, dy), (dx - 8 * SCALE, dy - 3 * SCALE)], fill=RED,
               width=max(1, SCALE // 2))
        r = 2.4 * SCALE
        d.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)],
                  fill=INK)
    starburst(d, x0 + 0.52 * w, y0 + 0.52 * h, 11)
    stat_tag(d, x1, y1, "1,246", "DRONES CLAIMED", colour=BLUE)


def art_ballot(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(206, 230, 222), outline=INK, width=max(1, SCALE // 2))
    put(d, x0 + 8 * SCALE, y0 + 6 * SCALE, "TAIPEI - LOCAL VOTE",
        font(SANSB, 8), fill=(36, 92, 82))
    # ballot box
    bx, bw = x0 + 0.16 * w, 0.34 * w
    by = y0 + 0.42 * h
    d.rectangle([bx, by, bx + bw, y1 - 0.14 * h], fill=(240, 240, 236),
                outline=INK, width=max(1, SCALE // 2))
    d.rectangle([bx + 0.18 * bw, by + 4 * SCALE, bx + 0.82 * bw,
                 by + 7 * SCALE], fill=INK)
    # ballot paper going in
    px = bx + 0.30 * bw
    d.rectangle([px, by - 0.22 * h, px + 0.40 * bw, by + 5 * SCALE],
                fill=(255, 255, 255), outline=INK)
    put(d, px + 0.20 * bw, by - 0.20 * h, "X", font(SANSB, 12),
        fill=TEAL, anchor="ma")
    # island outline at right (stylised)
    ix, iy = x0 + 0.62 * w, y0 + 0.30 * h
    pts = [(ix + 0.10 * w, iy), (ix + 0.20 * w, iy + 0.10 * h),
           (ix + 0.22 * w, iy + 0.28 * h), (ix + 0.16 * w, iy + 0.44 * h),
           (ix + 0.06 * w, iy + 0.40 * h), (ix + 0.02 * w, iy + 0.18 * h)]
    d.polygon(pts, fill=(46, 140, 90), outline=INK)
    # jet silhouette
    jx, jy = x0 + 0.78 * w, y0 + 0.20 * h
    d.polygon([(jx - 14 * SCALE, jy), (jx + 10 * SCALE, jy - 3 * SCALE),
               (jx + 14 * SCALE, jy + 2 * SCALE), (jx - 4 * SCALE, jy + 5 * SCALE)],
              fill=INK)
    d.line([(jx - 14 * SCALE, jy), (jx - 26 * SCALE, jy + 6 * SCALE)],
           fill=RED, width=max(1, SCALE // 2))
    stat_tag(d, x1, y1, "22", "CITIES VOTED", colour=TEAL)


ARTWORK = {"school": art_school, "drones": art_drones, "ballot": art_ballot}

LAND = [
    "    #####################      #######              ######################################",
    "   ###########################  ########             ##########################################",
    "        #####################               ###############################################",
    "           ####################             ###############################################",
    "            ################               ##########  ##########################  #       ",
    "             ##############               ########################################        ",
    "              ###########                 ##################  ###############             ",
    "                ########                 ##################  ############                 ",
    "                 #######                 ##############   ###  #####  #                     ",
    "                     ############        #################      ######                      ",
    "                        ##############           ############ ###############              ",
    "                       ###############           ##########       #########                 ",
    "                        ##############            #########          ########                ",
    "                          ############            ######## ##         #########               ",
    "                          ###########             ######              ###########            ",
    "                          ########                #####               ##########   ###       ",
    "                         #######                                       ###                 ",
    "                         ####                                          ##                  ",
    "                         ###                                                               ",
    "                                                                                           ",
]


def on_land(lon, lat):
    col = int((lon + 180) / 4)
    row = int((71 - lat) / 6.5)
    if 0 <= row < len(LAND):
        line = LAND[row].ljust(90)
        if 0 <= col < 90:
            return line[col] == "#"
    return False


PINS = [
    (1, 71.1, 34.4, 0, 0), (2, 30.5, 50.4, 0, 0), (3, 121.6, 25.0, 0, 0),
    (4, 97.0, 19.8, 0, 0), (5, 46.7, 24.6, 0, 0), (6, 145.0, -37.8, 0, 0),
    (7, 35.2, 31.8, 0, 0), (8, -98.0, 39.0, -8, -6), (9, -74.0, 40.7, 6, 8),
    (10, -118.4, 34.0, 0, 0), (11, -0.1, 51.5, 0, 0), (12, 34.5, 31.5, -10, 2),
    (13, -87.6, 38.0, 8, 2), (14, -58.5, -51.7, 0, 0), (15, -3.7, 40.4, 10, -4),
]


def draw_map(d, x0, y0, width, height):
    cols, rows = 90, 20
    cw, ch = width / cols, height / rows
    dot = 2.1 * SCALE
    for r in range(rows):
        lat = 71 - (r + 0.5) * (130 / rows)
        cy = y0 + (r + 0.5) * ch
        for c in range(cols):
            lon = -180 + (c + 0.5) * (360 / cols)
            if on_land(lon, lat):
                cx = x0 + (c + 0.5) * cw
                d.ellipse([cx - dot, cy - dot, cx + dot, cy + dot],
                          fill=(182, 162, 118))
    pf = font(SANSB, 7)
    for num, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 180) / 360 * width + dx * SCALE
        py = y0 + (71 - lat) / 130 * height + dy * SCALE
        pr = 5.5 * SCALE
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=RED,
                  outline=(255, 255, 255), width=max(1, SCALE // 2))
        put(d, px, py - pr + 1 * SCALE, str(num), pf, fill=(255, 255, 255),
            anchor="ma")


def render():
    img = Image.new("RGB", (SIDE, SIDE), PAPER)
    d = ImageDraw.Draw(img)
    left, right = MARGIN, SIDE - MARGIN
    y = 13 * SCALE
    band = font(SANSB, 10.5)
    put(d, left, y, "THE WORLD IN ONE DAY", band)
    put(d, SIDE // 2, y, "DAY 332 OF 2026", band, fill=RED, anchor="ma")
    put(d, right, y, "SATURDAY 28 NOV", band, anchor="ra")
    y += 17 * SCALE
    hrule(d, left, right, y, w=1.2)
    y += 6 * SCALE
    put(d, SIDE // 2, y, "Saturday 28 November 2026", font(SERIF, 56),
        anchor="ma")
    y += 60 * SCALE
    hrule(d, left, right, y, w=1)
    y += 4 * SCALE
    put(d, SIDE // 2, y,
        "40 STORIES  -  6 REGIONS  -  EVERY ONE DATED SATURDAY 28 NOVEMBER 2026",
        font(SANSB, 12), anchor="ma")
    y += 17 * SCALE
    hrule(d, left, right, y, w=2.2)
    y += 5 * SCALE
    sf = font(SERIF, 27)
    sn = font(SANS, 9)
    slot = (right - left) // len(FIGURES)
    for i, (fig, note) in enumerate(FIGURES):
        sx = left + i * slot
        mid = sx + slot // 2
        put(d, mid, y, fig, sf, fill=RED if i == 0 else INK, anchor="ma")
        for j, ln in enumerate(wrap(d, note, sn, slot - 10 * SCALE)[:2]):
            put(d, mid, y + (26 + j * 11) * SCALE, ln, sn, fill=MUTED,
                anchor="ma")
        if i:
            vrule(d, sx, y + 2 * SCALE, y + 46 * SCALE)
    y += 50 * SCALE
    hrule(d, left, right, y, w=1)
    y += 6 * SCALE
    kick = font(SANSB, 10)
    headf = font(SERIF, 20)
    bodyf = font(SANS, 10.5)
    srcf = font(SANSB, 8)
    gut = 12 * SCALE
    colw = (right - left - 2 * gut) // 3
    arth = 96 * SCALE
    bottom = y
    for i, st in enumerate(LEADS):
        x0 = left + i * (colw + gut)
        x1 = x0 + colw
        ARTWORK[st["art"]](d, (x0, y, x1, y + arth))
        yy = y + arth + 8 * SCALE
        number_chip(d, x0, yy, st["n"], st["c"])
        put(d, x0 + 21 * SCALE, yy, st["kick"], kick, fill=st["c"])
        yy += 17 * SCALE
        for ln in wrap(d, st["head"], headf, colw):
            put(d, x0, yy, ln, headf)
            yy += 22 * SCALE
        yy += 4 * SCALE
        for ln in wrap(d, st["body"], bodyf, colw):
            put(d, x0, yy, ln, bodyf, fill=BODY)
            yy += 13 * SCALE
        yy += 3 * SCALE
        put(d, x0, yy, st["src"], srcf, fill=MUTED)
        bottom = max(bottom, yy + 10 * SCALE)
    y = bottom + 4 * SCALE
    hrule(d, left, right, y, w=1)
    y += 6 * SCALE
    gk = font(SANSB, 8.5)
    gs = font(SERIF, 19)
    gss = font(SERIF, 16.5)
    gsn = font(SANSB, 6.5)
    gh = font(SERIF, 13.5)
    gb = font(SANS, 9.5)
    gsrc = font(SANSB, 7.5)
    cellw = (right - left - 3 * gut) // 4
    cellh = 96 * SCALE
    gap = 5 * SCALE
    for i, st in enumerate(CARDS):
        row, col = divmod(i, 4)
        x0 = left + col * (cellw + gut)
        y0 = y + row * (cellh + gap)
        x1 = x0 + cellw
        d.line([(x0, y0), (x1, y0)], fill=st["c"], width=3 * SCALE)
        yy = y0 + 5 * SCALE
        number_chip(d, x0, yy, st["n"], st["c"], w=13, h=11, pts=8)
        put(d, x0 + 17 * SCALE, yy, st["kick"], gk, fill=st["c"])
        sw = 60 * SCALE
        f = gss if len(st["stat"]) > 5 else gs
        put(d, x0, yy + 15 * SCALE, st["stat"], f)
        for j, ln in enumerate(wrap(d, st["sl"], gsn, sw)[:2]):
            put(d, x0, yy + (36 + j * 8) * SCALE, ln, gsn, fill=MUTED)
        tx = x0 + sw + 4 * SCALE
        tw = x1 - tx
        yy += 15 * SCALE
        for ln in wrap(d, st["head"], gh, tw):
            put(d, tx, yy, ln, gh)
            yy += 16 * SCALE
        yy += 2 * SCALE
        for ln in wrap(d, st["body"], gb, tw)[:3]:
            put(d, tx, yy, ln, gb, fill=BODY)
            yy += 11.5 * SCALE
        put(d, tx, yy + 2 * SCALE, st["src"], gsrc, fill=MUTED)
    y += 3 * cellh + 2 * gap + 6 * SCALE
    hrule(d, left, right, y, w=1)
    y += 4 * SCALE
    put(d, left, y, "WHERE IT HAPPENED", font(SANSB, 11))
    put(d, left + 150 * SCALE, y, "pins carry the story numbers",
        font(SANS, 9.5), fill=MUTED)
    y += 16 * SCALE
    mh = 92 * SCALE
    draw_map(d, left, y, right - left, mh)
    y += mh + 4 * SCALE
    hrule(d, left, right, y, w=1)
    y += 4 * SCALE
    d.rectangle([left, y, right, y + 14 * SCALE], fill=INK)
    put(d, left + 5 * SCALE, y + 1 * SCALE, "ALSO ON SATURDAY 28 NOV",
        font(SANSB, 10), fill=(255, 255, 255))
    y += 17 * SCALE
    af = font(SANS, 9)
    ab = font(SANSB, 9)
    asrc = font(SANS, 8)
    half = (right - left) // 2
    rows = (len(BRIEFS) + 1) // 2
    for i, (num, headline, source) in enumerate(BRIEFS):
        col = i % 2
        row = i // 2
        x0 = left + col * half
        yy = y + row * 9 * SCALE
        put(d, x0, yy, str(num), ab, fill=RED)
        nx = x0 + d.textlength(f"{num}  ", font=ab)
        room = half - (nx - x0) - 4 * SCALE
        trimmed = headline
        while (d.textlength(trimmed + "  - " + source, font=af) > room
               and len(trimmed) > 20):
            trimmed = trimmed[:-1].rstrip(" ,;")
        put(d, nx, yy, trimmed, af)
        sx = nx + d.textlength(trimmed + "  ", font=af)
        put(d, sx, yy, "- " + source, asrc, fill=MUTED)
    y += rows * 9 * SCALE + 6 * SCALE
    hrule(d, left, right, y, w=1)
    y += 4 * SCALE
    d.rectangle([left, y, left + 74 * SCALE, y + 13 * SCALE], fill=RED)
    put(d, left + 5 * SCALE, y + 1 * SCALE, "DATE CHECK",
        font(SANSB, 9.5), fill=(255, 255, 255))
    nf = font(SANS, 9)
    nx = left + 80 * SCALE
    for ln in wrap(d, EXCLUDED, nf, right - nx):
        put(d, nx, y, ln, nf, fill=BODY)
        y += 11 * SCALE
    y += 4 * SCALE
    put(d, SIDE // 2, y,
        "Every story here happened, or was first reported, on Saturday 28 "
        "November 2026, as the named outlets reported it. Maps and drawings "
        "are original vector-style art.",
        font(SANS, 8), fill=MUTED, anchor="ma")
    return img.resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    render().save(os.path.join(here, "entry.png"))
    print("wrote entry.png")
