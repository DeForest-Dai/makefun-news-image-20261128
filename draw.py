#!/usr/bin/env python3
"""One-page world digest for Saturday 28 November 2026.

Entry for make.fun bounty news-image-20261128. The page carries forty
stories that happened on 28 November 2026 or were first reported that
day; each story names the outlet it came from. Rendering happens here
at twice final size; the committed entry.png is 1024 by 1024.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

Z = 2
W = 1024 * Z
EDGE = 24 * Z

BG = (250, 246, 236)
INK = (24, 22, 19)
DIM = (108, 100, 86)
LINE = (196, 186, 160)
RED = (172, 30, 34)
WINE = (122, 20, 25)
BLUE = (31, 78, 120)
TEAL = (14, 108, 108)
PLUM = (92, 58, 140)
AMBER = (184, 92, 2)
GREEN = (46, 108, 52)
TXT = (52, 50, 44)
WHITE = (255, 255, 255)

F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(path, pt):
    return ImageFont.truetype(path, int(round(pt * Z)))


def lines_for(d, s, fnt, maxw):
    words = s.split()
    out = []
    cur = words[0] if words else ""
    for wd in words[1:]:
        cand = cur + " " + wd
        if d.textlength(cand, font=fnt) <= maxw:
            cur = cand
        else:
            out.append(cur)
            cur = wd
    if cur:
        out.append(cur)
    return out


def T(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def HR(d, x0, x1, y, wgt=1.0, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=max(1, int(round(wgt * Z))))


def VR(d, x, y0, y1):
    d.line([(x, y0), (x, y1)], fill=LINE, width=max(1, int(round(1.0 * Z))))


def burst(d, cx, cy, r=11):
    for k in range(8):
        ang = math.radians(k * 45 + 12)
        ln = (r if k % 2 == 0 else r * 0.62) * Z
        d.line([(cx, cy), (cx + ln * math.cos(ang), cy - ln * math.sin(ang))],
               fill=(255, 148, 32), width=max(1, int(2 * Z)))
    rr = 3 * Z
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 202, 64))


def badge(d, x, y, n, col, bw=16, bh=13, pt=9.5):
    d.rectangle([x, y, x + bw * Z, y + bh * Z], fill=col)
    T(d, (x + bw * Z / 2, y - Z), str(n), F(F_BOLD, pt), fill=WHITE, anchor="ma")


def corner_tag(d, right, bottom, big, small, col=RED):
    tw, th = 58 * Z, 24 * Z
    x0 = right - tw - 4 * Z
    y0 = bottom - th - 4 * Z
    fs = F(F_BOLD, 6.5)
    lw = d.textlength(small, font=fs)
    d.rectangle([right - 4 * Z - lw - 3 * Z, y0 - 12 * Z, right - 4 * Z, y0 - 2 * Z], fill=BG)
    d.rectangle([x0, y0, x0 + tw, y0 + th], fill=col)
    T(d, (x0 + tw / 2, y0 + 2 * Z), big, F(F_SERIF, 15), fill=WHITE, anchor="ma")
    T(d, (right - 4 * Z, y0 - 10 * Z), small, fs, fill=col, anchor="ra")


TOP3 = [
    dict(n=1, kick="ASIA - DISASTER", c=WINE, art="school",
         head="Blast at Afghan school kills 10, wounds 110",
         body=("An explosives depot beside a primary and middle school in "
               "Asadabad, Kunar, blew up at 10 a.m. Officials blamed "
               "negligence; most of the wounded were children."),
         src="AP"),
    dict(n=2, kick="EUROPE - WAR", c=BLUE, art="drones",
         head="Russia claims 1,246 drones downed; 10 killed",
         body=("Moscow called it a near-record night. Ukraine said Russia "
               "launched 162 drones and 141 were stopped. Strikes killed "
               "10 across Ukraine, officials said Saturday."),
         src="AP"),
    dict(n=3, kick="ASIA - ELECTION", c=TEAL, art="ballot",
         head="Taiwan votes: ruling party gains, capital holds",
         body=("The DPP rose from 5 to at least 9 of 22 cities and "
               "counties and retook Taichung. The KMT kept Taipei. China "
               "sent 33 warplanes and 8 warships around the island."),
         src="REUTERS"),
]

GRID12 = [
    dict(n=4, kick="ASIA - WAR", c=PLUM, stat="21", sl="DEAD AT WEDDING",
         head="Myanmar strike hits wedding venue",
         body="A bomb fell on preparations for a displaced couple in Moe Bye; 5 children among the dead. A Mrauk-U market was also hit.",
         src="AFP"),
    dict(n=5, kick="MIDDLE EAST - WAR", c=WINE, stat="1", sl="CRUISE MISSILE STOPPED",
         head="Saudi defences down missile aimed at Riyadh",
         body="The coalition also destroyed a ballistic missile toward the south as Houthis claimed airport and energy strikes.",
         src="REUTERS"),
    dict(n=6, kick="OCEANIA - ELECTION", c=TEAL, stat="12 yrs", sl="LABOR RULE ENDS",
         head="Conservatives oust Labor in Victoria",
         body="Jess Wilson, 36, will be the first elected female premier. Labor fell from 54 seats toward single figures.",
         src="REUTERS"),
    dict(n=7, kick="MIDDLE EAST - POLITICS", c=WINE, stat="1st", sl="GO OFFERED TO RIVAL",
         head="Netanyahu offers Eisenkot first turn as PM",
         body="Facing loss of power, Netanyahu said he would step aside first in a unity government led by the ex-general.",
         src="REUTERS"),
    dict(n=8, kick="AMERICAS - RETAIL", c=AMBER, stat="$13.1bn", sl="ONLINE, +11%",
         head="Black Friday online spend hits record",
         body="Adobe Analytics put online sales at $13.1bn, above forecast, as shoppers bought toys, AI gadgets and essentials.",
         src="REUTERS"),
    dict(n=9, kick="AMERICAS - CRYPTO", c=PLUM, stat="-50%", sl="OVERNIGHT FALL",
         head="Trump-backed World Liberty token halves",
         body="The Trump family-backed token lost about half its value overnight, Reuters reported Saturday.",
         src="REUTERS"),
    dict(n=10, kick="AMERICAS - QUAKE", c=AMBER, stat="5.0", sl="OFF LOS ANGELES",
         head="Magnitude 5 quake rattles LA coast",
         body="The 9:30 a.m. quake off Manhattan Beach forced planes to go around; no major damage or injuries were reported.",
         src="AP - USGS"),
    dict(n=11, kick="EUROPE - CYBER", c=BLUE, stat="DWP", sl="ATTACK CONFIRMED",
         head="UK confirms cyberattack on benefits dept",
         body="Pension and benefits portals stayed offline Saturday; payments continued, no data loss evidenced.",
         src="AP - REUTERS"),
    dict(n=12, kick="MIDDLE EAST - WAR", c=WINE, stat="17", sl="MSF STAFF KILLED",
         head="Strike kills 2 MSF watchmen in Gaza",
         body="MSF said the marked clinic was hit late Friday; Israel called the men Hamas operatives, showing no evidence.",
         src="MSF - AP"),
    dict(n=13, kick="AMERICAS - BANKING", c=AMBER, stat="$5.9bn", sl="ASSETS SEIZED",
         head="Biggest US bank failure since 2024",
         body="Regulators closed Indiana's United Fidelity; First Citizens takes deposits. The FDIC cost was put at $1.83bn.",
         src="AP"),
    dict(n=14, kick="GLOBAL - LAW", c=BLUE, stat="18-3", sl="TRIBUNAL VOTE",
         head="Court rejects bid to halt Falklands drilling",
         body="ITLOS refused Argentina's emergency plea over the Sea Lion field; drilling is not due before March 2027.",
         src="REUTERS"),
    dict(n=15, kick="EUROPE - ELECTION", c=BLUE, stat="Sun", sl="SPAIN VOTES",
         head="Reflection day: right leads in Spain",
         body="Campaigns closed Friday. Final polls put the PP near 31% and Vox near 18%, enough together for a majority.",
         src="REUTERS"),
]

REST = [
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

FIGS = [
    ("1,246", "drones Russia claims downed overnight"),
    ("10 / 110", "dead / wounded at Kunar school"),
    ("$13.1bn", "US Black Friday online spend, +11%"),
    ("21", "killed at Myanmar wedding venue"),
    ("33 + 8", "Chinese warplanes + warships at Taiwan"),
]

SKIPPED = (
    "Left out on purpose - other days' news: Germany's 556bn-euro budget "
    "(Fri 27 Nov) - Kenya cult verdict, 123 deaths (Fri 27 Nov) - Uganda "
    "Ebola trial launch (Fri 27 Nov) - OpenAI countersuit (Fri 27 Nov) - "
    "WHO measles report (27 Nov) - UK net migration 77,000 (26 Nov) - "
    "Canary boat, 14 dead (Fri 27 Nov) - Pacific Archer disabled "
    "(Fri 27 Nov) - Spain's vote itself (Sun 29 Nov)"
)


def paint_school(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(232, 222, 198), outline=INK, width=max(1, Z // 2))
    T(d, (x0 + 8 * Z, y0 + 6 * Z), "ASADABAD - KUNAR", F(F_BOLD, 8), fill=(110, 88, 52))
    gy = y1 - 0.18 * h
    d.rectangle([x0, gy, x1, y1], fill=(168, 148, 108))
    bx, bw = x0 + 0.14 * w, 0.46 * w
    by = gy - 0.34 * h
    d.polygon([(bx, by), (bx + bw, by), (bx + bw, gy),
               (bx + 0.30 * bw, gy), (bx + 0.22 * bw, gy - 0.10 * h),
               (bx, gy - 0.06 * h)], fill=(214, 196, 158), outline=INK)
    d.rectangle([bx - 4 * Z, by - 5 * Z, bx + bw + 4 * Z, by], fill=(150, 70, 52), outline=INK)
    for fx in (0.08, 0.26, 0.62, 0.80):
        wx = bx + fx * bw
        d.rectangle([wx, by + 0.08 * h, wx + 0.10 * bw, by + 0.22 * h],
                    fill=(90, 110, 130), outline=INK)
    sx = x0 + 0.68 * w
    d.rectangle([sx, gy - 0.20 * h, sx + 0.22 * w, gy], fill=(120, 116, 108), outline=INK)
    d.polygon([(sx - 3 * Z, gy - 0.20 * h), (sx + 0.11 * w, gy - 0.28 * h),
               (sx + 0.22 * w + 3 * Z, gy - 0.20 * h)], fill=(90, 86, 80), outline=INK)
    burst(d, sx + 0.11 * w, gy - 0.30 * h, 12)
    for fx, fy in ((0.30, 0.30), (0.52, 0.22), (0.78, 0.34)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 4 * Z
        d.ellipse([px - r, py - r * 0.7, px + r, py + r * 0.7], fill=(150, 144, 132))
    corner_tag(d, x1, y1, "10 / 110", "DEAD / WOUNDED", col=WINE)


def paint_drones(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(197, 211, 229), outline=INK, width=max(1, Z // 2))
    T(d, (x0 + 8 * Z, y0 + 6 * Z), "OVERNIGHT - DRONE WAR", F(F_BOLD, 8), fill=(62, 82, 112))
    sil = (70, 78, 96)
    towers = [(0.02, 0.34, 0.10), (0.13, 0.44, 0.09), (0.24, 0.30, 0.08),
              (0.40, 0.40, 0.09), (0.58, 0.32, 0.08), (0.70, 0.46, 0.10),
              (0.83, 0.36, 0.09), (0.93, 0.28, 0.07)]
    for fx, fh, fw in towers:
        d.rectangle([x0 + fx * w, y1 - fh * h, x0 + (fx + fw) * w, y1], fill=sil)
    for fx, fh in ((0.175, 0.44), (0.445, 0.40), (0.75, 0.46)):
        cx = x0 + fx * w
        top = y1 - fh * h
        d.polygon([(cx - 5 * Z, top), (cx + 5 * Z, top), (cx, top - 9 * Z)], fill=sil)
        d.ellipse([cx - 4 * Z, top - 15 * Z, cx + 4 * Z, top - 7 * Z], fill=sil)
    for fx, fy in ((0.05, 0.72), (0.16, 0.80), (0.43, 0.78), (0.73, 0.72), (0.86, 0.78)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 1.2 * Z
        d.rectangle([px - r, py - r, px + r, py + r], fill=(255, 220, 130))
    for fx, fy in ((0.12, 0.22), (0.26, 0.16), (0.38, 0.26), (0.50, 0.18),
                   (0.62, 0.24), (0.74, 0.14), (0.86, 0.20)):
        dx, dy = x0 + fx * w, y0 + fy * h
        d.line([(dx, dy), (dx - 8 * Z, dy - 3 * Z)], fill=RED, width=max(1, Z // 2))
        r = 2.4 * Z
        d.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)], fill=INK)
    burst(d, x0 + 0.52 * w, y0 + 0.52 * h, 11)
    corner_tag(d, x1, y1, "1,246", "DRONES CLAIMED", col=BLUE)


def paint_ballot(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(206, 230, 222), outline=INK, width=max(1, Z // 2))
    T(d, (x0 + 8 * Z, y0 + 6 * Z), "TAIPEI - LOCAL VOTE", F(F_BOLD, 8), fill=(36, 92, 82))
    bx, bw = x0 + 0.16 * w, 0.34 * w
    by = y0 + 0.42 * h
    d.rectangle([bx, by, bx + bw, y1 - 0.14 * h], fill=(240, 240, 236),
                outline=INK, width=max(1, Z // 2))
    d.rectangle([bx + 0.18 * bw, by + 4 * Z, bx + 0.82 * bw, by + 7 * Z], fill=INK)
    px = bx + 0.30 * bw
    d.rectangle([px, by - 0.22 * h, px + 0.40 * bw, by + 5 * Z],
                fill=WHITE, outline=INK)
    T(d, (px + 0.20 * bw, by - 0.20 * h), "X", F(F_BOLD, 12), fill=TEAL, anchor="ma")
    ix, iy = x0 + 0.62 * w, y0 + 0.30 * h
    isle = [(ix + 0.10 * w, iy), (ix + 0.20 * w, iy + 0.10 * h),
            (ix + 0.22 * w, iy + 0.28 * h), (ix + 0.16 * w, iy + 0.44 * h),
            (ix + 0.06 * w, iy + 0.40 * h), (ix + 0.02 * w, iy + 0.18 * h)]
    d.polygon(isle, fill=(46, 140, 90), outline=INK)
    jx, jy = x0 + 0.78 * w, y0 + 0.20 * h
    d.polygon([(jx - 14 * Z, jy), (jx + 10 * Z, jy - 3 * Z),
               (jx + 14 * Z, jy + 2 * Z), (jx - 4 * Z, jy + 5 * Z)], fill=INK)
    d.line([(jx - 14 * Z, jy), (jx - 26 * Z, jy + 6 * Z)], fill=RED, width=max(1, Z // 2))
    corner_tag(d, x1, y1, "22", "CITIES VOTED", col=TEAL)


ART = {"school": paint_school, "drones": paint_drones, "ballot": paint_ballot}

# Rough continent outlines as (lon, lat) rings, for the dotted map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 15), (-83, 9),
     (-79, 9), (-81, 13), (-87, 16), (-92, 15), (-97, 16), (-102, 18),
     (-105, 22), (-110, 24), (-114, 29), (-117, 33), (-122, 37),
     (-124, 43), (-124, 48), (-130, 55), (-140, 60), (-152, 60),
     (-162, 61), (-168, 66)],
    [(-79, 9), (-75, 10), (-70, 12), (-62, 10), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-40, -21), (-48, -26), (-52, -33),
     (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -54),
     (-71, -54), (-73, -50), (-73, -44), (-73, -37), (-71, -30),
     (-70, -23), (-70, -18), (-75, -15), (-77, -12), (-79, -8),
     (-81, -4), (-80, 1), (-77, 4), (-79, 9)],
    [(-17, 15), (-10, 29), (-6, 35), (10, 37), (20, 32), (30, 31),
     (33, 28), (35, 24), (38, 21), (40, 15), (43, 12), (48, 11),
     (51, 12), (51, 10), (48, 5), (41, -2), (40, -8), (38, -18),
     (36, -22), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
     (12, -18), (13, -10), (9, -1), (9, 4), (-2, 5), (-8, 5),
     (-13, 8), (-17, 15)],
    [(-9, 43), (-9, 37), (-6, 36), (-2, 37), (0, 39), (3, 42),
     (7, 44), (10, 44), (12, 42), (14, 42), (18, 40), (19, 42),
     (23, 36), (26, 38), (27, 37), (30, 36), (36, 36), (36, 33),
     (34, 28), (35, 24), (38, 21), (40, 15), (43, 12), (45, 12),
     (50, 15), (55, 17), (58, 20), (59, 22), (57, 26), (54, 26),
     (51, 28), (48, 30), (49, 27), (52, 25), (56, 27), (60, 25),
     (61, 25), (66, 25), (67, 23), (70, 22), (72, 20), (72, 19),
     (73, 16), (74, 13), (76, 10), (77, 8), (80, 10), (80, 13),
     (82, 16), (84, 19), (87, 21), (88, 22), (91, 22), (92, 16),
     (93, 17), (94, 17), (95, 16), (97, 15), (98, 10), (99, 7),
     (100, 6), (101, 3), (103, 1), (104, 2), (103, 5), (102, 8),
     (100, 13), (101, 13), (103, 9), (105, 9), (106, 9), (107, 12),
     (109, 15), (109, 19), (110, 20), (114, 22), (118, 25),
     (120, 27), (121, 29), (122, 31), (120, 34), (119, 35),
     (122, 37), (122, 38), (121, 39), (119, 39), (118, 39),
     (121, 40), (124, 40), (126, 41), (127, 40), (128, 38),
     (129, 35), (127, 35), (126, 38), (128, 39), (130, 42),
     (132, 43), (135, 45), (137, 46), (138, 47), (140, 48),
     (141, 50), (141, 52), (142, 54), (143, 55), (142, 59),
     (150, 60), (156, 52), (158, 53), (156, 51), (150, 59),
     (145, 59), (150, 61), (155, 62), (160, 62), (165, 62),
     (170, 66), (178, 66), (178, 65), (170, 60), (162, 58),
     (155, 58), (150, 60), (142, 59), (140, 60), (135, 62),
     (130, 63), (125, 64), (120, 64), (115, 66), (110, 68),
     (105, 69), (100, 70), (95, 71), (90, 72), (85, 72),
     (80, 72), (75, 71), (70, 70), (65, 69), (60, 69),
     (55, 68), (50, 68), (45, 68), (40, 67), (35, 66),
     (32, 66), (28, 66), (25, 66), (22, 65), (20, 64),
     (18, 63), (16, 62), (14, 61), (12, 60), (10, 59),
     (8, 58), (6, 58), (5, 60), (5, 61), (7, 62),
     (10, 63), (12, 64), (15, 65), (18, 66), (21, 67),
     (25, 68), (28, 69), (30, 70), (31, 70), (28, 68),
     (25, 66), (22, 64), (20, 62), (18, 60), (16, 58),
     (14, 56), (12, 55), (10, 55), (8, 55), (7, 54),
     (5, 53), (3, 52), (2, 51), (1, 51), (0, 50),
     (-1, 50), (-2, 49), (-4, 48), (-5, 48), (-4, 47),
     (-2, 47), (-1, 46), (-2, 44), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (137, -35), (139, -37),
     (140, -38), (145, -38), (147, -38), (150, -37), (153, -30),
     (153, -27), (151, -24), (149, -20), (146, -19), (145, -15),
     (143, -11), (142, -11), (141, -13), (141, -17), (140, -18),
     (136, -15), (135, -12), (133, -12), (132, -11), (129, -14),
     (126, -14), (122, -17), (117, -20), (113, -22)],
    [(167, -45), (168, -47), (170, -44), (172, -41), (174, -39),
     (176, -38), (178, -37), (176, -37), (174, -36), (173, -35),
     (174, -37), (175, -38), (174, -39), (172, -41), (170, -43),
     (168, -46), (167, -45)],
    [(-45, 60), (-42, 60), (-40, 63), (-38, 65), (-35, 68),
     (-32, 68), (-30, 68), (-22, 70), (-20, 72), (-22, 76),
     (-25, 80), (-30, 82), (-40, 83), (-50, 82), (-58, 80),
     (-60, 76), (-55, 72), (-52, 70), (-50, 66), (-52, 64),
     (-53, 62), (-50, 60), (-45, 60)],
    [(130, 31), (131, 32), (132, 33), (133, 34), (134, 34),
     (135, 34), (136, 35), (137, 35), (138, 35), (139, 36),
     (140, 36), (140, 37), (141, 39), (141, 40), (141, 42),
     (140, 43), (140, 44), (141, 45), (142, 44), (141, 43),
     (140, 42), (140, 40), (139, 38), (138, 37), (137, 36),
     (136, 35), (135, 34), (134, 33), (132, 33), (131, 32),
     (130, 31)],
    [(-5, 50), (-3, 51), (-1, 51), (0, 52), (1, 52), (0, 53),
     (-1, 54), (-2, 55), (-3, 56), (-4, 58), (-5, 58), (-6, 57),
     (-5, 55), (-4, 54), (-5, 53), (-5, 51), (-5, 50)],
]


def inside(lon, lat, ring):
    hit = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
            if lon < xin:
                hit = not hit
    return hit


LAND_RINGS = [
    [(-168, 66), (-145, 70), (-130, 70), (-115, 68), (-100, 69), (-88, 66),
     (-82, 62), (-78, 58), (-70, 55), (-60, 50), (-65, 44), (-70, 42),
     (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 29),
     (-96, 28), (-97, 24), (-95, 19), (-92, 15), (-86, 13), (-83, 9),
     (-79, 9), (-82, 14), (-88, 16), (-94, 17), (-97, 16), (-102, 18),
     (-106, 23), (-110, 24), (-114, 30), (-117, 33), (-122, 38),
     (-124, 46), (-128, 52), (-135, 57), (-145, 60), (-155, 59),
     (-163, 60), (-168, 66)],
    [(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-38, -15), (-40, -22), (-48, -27), (-52, -33),
     (-58, -39), (-63, -42), (-65, -47), (-67, -52), (-68, -55),
     (-71, -54), (-73, -49), (-73, -42), (-72, -34), (-70, -26),
     (-70, -19), (-75, -15), (-78, -9), (-81, -4), (-80, 2),
     (-77, 5), (-79, 9)],
    [(-17, 15), (-10, 29), (-6, 34), (3, 37), (10, 37), (20, 32),
     (30, 31), (33, 27), (36, 23), (39, 20), (40, 15), (43, 12),
     (48, 11), (51, 12), (50, 8), (45, 3), (41, -3), (40, -9),
     (38, -17), (36, -22), (33, -27), (27, -33), (20, -35),
     (17, -32), (14, -25), (12, -18), (13, -11), (9, -2), (9, 4),
     (3, 6), (-5, 5), (-10, 7), (-14, 9), (-17, 15)],
    [(-9, 44), (-9, 38), (-6, 36), (-2, 37), (0, 39), (3, 42),
     (7, 44), (10, 44), (13, 45), (14, 42), (18, 40), (20, 40),
     (23, 37), (26, 38), (27, 37), (30, 36), (36, 36), (36, 33),
     (35, 29), (36, 24), (38, 21), (40, 15), (43, 12), (48, 14),
     (54, 17), (58, 20), (59, 23), (57, 26), (52, 26), (50, 27),
     (48, 30), (50, 26), (54, 26), (56, 27), (60, 25), (64, 25),
     (67, 23), (70, 21), (72, 19), (73, 15), (75, 12), (77, 8),
     (79, 10), (80, 13), (82, 16), (85, 19), (87, 21), (89, 22),
     (91, 22), (92, 17), (94, 17), (95, 16), (97, 15), (98, 11),
     (99, 7), (100, 5), (103, 1), (104, 2), (102, 6), (100, 10),
     (101, 13), (103, 9), (105, 9), (107, 11), (109, 14), (109, 19),
     (111, 21), (114, 22), (118, 25), (120, 28), (122, 31), (120, 34),
     (120, 36), (122, 38), (121, 39), (119, 39), (121, 41), (124, 40),
     (126, 41), (127, 40), (128, 38), (129, 35), (127, 35), (126, 38),
     (128, 40), (130, 42), (132, 43), (135, 45), (137, 47), (139, 48),
     (141, 50), (142, 53), (142, 56), (145, 59), (150, 60), (154, 58),
     (156, 52), (158, 53), (155, 58), (150, 61), (145, 61), (140, 62),
     (135, 64), (130, 65), (125, 66), (120, 68), (115, 69), (110, 70),
     (105, 71), (100, 72), (95, 73), (90, 72), (85, 73), (80, 73),
     (75, 72), (70, 71), (65, 70), (60, 69), (55, 68), (50, 68),
     (45, 68), (40, 67), (35, 66), (32, 66), (28, 66), (24, 66),
     (20, 65), (18, 62), (16, 60), (14, 58), (12, 56), (10, 57),
     (8, 57), (6, 58), (5, 60), (6, 62), (9, 63), (12, 64),
     (15, 65), (18, 66), (21, 67), (24, 68), (27, 69), (30, 70),
     (31, 70), (28, 68), (25, 66), (22, 64), (20, 61), (18, 59),
     (16, 57), (14, 55), (12, 54), (10, 54), (8, 54), (6, 53),
     (4, 52), (2, 51), (1, 51), (0, 50), (-1, 50), (-2, 49),
     (-4, 48), (-5, 48), (-4, 47), (-2, 47), (-1, 46), (-2, 44),
     (-9, 44)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (133, -32), (136, -35), (139, -37), (142, -38),
     (146, -39), (150, -37), (153, -31), (153, -27), (151, -24),
     (149, -20), (146, -19), (145, -15), (143, -11), (142, -11),
     (141, -14), (141, -18), (139, -18), (136, -16), (135, -13),
     (132, -12), (130, -13), (127, -14), (123, -17), (118, -20),
     (113, -22)],
    [(-45, 60), (-40, 62), (-36, 65), (-32, 68), (-26, 70), (-22, 71),
     (-21, 74), (-24, 77), (-28, 80), (-35, 81), (-45, 81), (-55, 79),
     (-60, 76), (-58, 72), (-54, 70), (-52, 66), (-53, 63), (-50, 61),
     (-45, 60)],
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
     (141, 39), (141, 42), (140, 44), (142, 44), (141, 42), (140, 39),
     (139, 37), (137, 36), (135, 34), (133, 34), (131, 32), (130, 31)],
    [(-5, 50), (-3, 51), (-1, 51), (0, 52), (1, 52), (0, 53),
     (-1, 54), (-2, 55), (-3, 57), (-4, 58), (-6, 57), (-5, 55),
     (-4, 54), (-5, 52), (-5, 50)],
    [(167, -45), (169, -47), (171, -44), (173, -41), (175, -39),
     (178, -38), (176, -37), (174, -36), (173, -35), (174, -37),
     (174, -39), (172, -41), (170, -43), (168, -46), (167, -45)],
]


def is_land(lon, lat):
    return any(inside(lon, lat, ring) for ring in LAND_RINGS)


PINS = [
    (1, 71.1, 34.4, 0, 0), (2, 30.5, 50.4, 0, 0), (3, 121.6, 25.0, 0, 0),
    (4, 97.0, 19.8, 0, 0), (5, 46.7, 24.6, 0, 0), (6, 145.0, -37.8, 0, 0),
    (7, 35.2, 31.8, 0, 0), (8, -98.0, 39.0, -8, -6), (9, -74.0, 40.7, 6, 8),
    (10, -118.4, 34.0, 0, 0), (11, -0.1, 51.5, 0, 0), (12, 34.5, 31.5, -10, 2),
    (13, -87.6, 38.0, 8, 2), (14, -58.5, -51.7, 0, 0), (15, -3.7, 40.4, 10, -4),
]


ROW_LAND = [
    [(3, 21), (31, 39), (44, 89)],
    [(4, 24), (32, 38), (44, 88)],
    [(6, 27), (43, 86)],
    [(8, 29), (42, 84)],
    [(9, 28), (42, 80)],
    [(9, 27), (41, 78)],
    [(10, 26), (40, 76)],
    [(11, 24), (40, 74)],
    [(13, 22), (40, 73)],
    [(24, 31), (41, 72)],
    [(25, 33), (42, 76)],
    [(25, 36), (43, 78)],
    [(26, 36), (44, 82)],
    [(27, 34), (44, 83)],
    [(27, 33), (45, 83)],
    [(28, 32), (46, 83)],
    [(28, 31), (74, 88)],
    [(28, 30), (86, 88)],
    [(28, 29)],
    [(28, 28)],
]


def paint_map(d, x0, y0, width, height):
    cols, rows = 90, 20
    cw, ch = width / cols, height / rows
    dot = 3.1 * Z
    for r in range(rows):
        cy = y0 + (r + 0.5) * ch
        for c0, c1 in ROW_LAND[r]:
            for c in range(c0, c1 + 1):
                cx = x0 + (c + 0.5) * cw
                d.ellipse([cx - dot, cy - dot, cx + dot, cy + dot],
                          fill=(148, 126, 84))
    pf = F(F_BOLD, 7)
    for num, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 180) / 360 * width + dx * Z
        py = y0 + (71 - lat) / 130 * height + dy * Z
        pr = 5.5 * Z
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=RED,
                  outline=WHITE, width=max(1, Z // 2))
        T(d, (px, py - pr + Z), str(num), pf, fill=WHITE, anchor="ma")


def build_page():
    img = Image.new("RGB", (W, W), BG)
    d = ImageDraw.Draw(img)
    L, R = EDGE, W - EDGE
    y = 13 * Z
    band = F(F_BOLD, 10.5)
    T(d, (L, y), "THE WORLD IN ONE DAY", band)
    T(d, (W // 2, y), "DAY 332 OF 2026", band, fill=RED, anchor="ma")
    T(d, (R, y), "SATURDAY 28 NOV", band, anchor="ra")
    y += 17 * Z
    HR(d, L, R, y, 1.2)
    y += 6 * Z
    T(d, (W // 2, y), "Saturday 28 November 2026", F(F_SERIF, 56), anchor="ma")
    y += 60 * Z
    HR(d, L, R, y, 1)
    y += 4 * Z
    T(d, (W // 2, y),
      "40 STORIES  -  6 REGIONS  -  EVERY ONE DATED SATURDAY 28 NOVEMBER 2026",
      F(F_BOLD, 12), anchor="ma")
    y += 17 * Z
    HR(d, L, R, y, 2.2)
    y += 5 * Z
    sf, sn = F(F_SERIF, 27), F(F_REG, 9)
    slot = (R - L) // len(FIGS)
    for i, (fig, note) in enumerate(FIGS):
        sx = L + i * slot
        mid = sx + slot // 2
        T(d, (mid, y), fig, sf, fill=RED if i == 0 else INK, anchor="ma")
        for j, ln in enumerate(lines_for(d, note, sn, slot - 10 * Z)[:2]):
            T(d, (mid, y + (26 + j * 11) * Z), ln, sn, fill=DIM, anchor="ma")
        if i:
            VR(d, sx, y + 2 * Z, y + 46 * Z)
    y += 50 * Z
    HR(d, L, R, y, 1)
    y += 6 * Z
    kick, headf = F(F_BOLD, 10), F(F_SERIF, 20)
    bodyf, srcf = F(F_REG, 10.5), F(F_BOLD, 8)
    gut = 12 * Z
    colw = (R - L - 2 * gut) // 3
    arth = 96 * Z
    bottom = y
    for i, st in enumerate(TOP3):
        x0 = L + i * (colw + gut)
        x1 = x0 + colw
        ART[st["art"]](d, (x0, y, x1, y + arth))
        yy = y + arth + 8 * Z
        badge(d, x0, yy, st["n"], st["c"])
        T(d, (x0 + 21 * Z, yy), st["kick"], kick, fill=st["c"])
        yy += 17 * Z
        for ln in lines_for(d, st["head"], headf, colw):
            T(d, (x0, yy), ln, headf)
            yy += 22 * Z
        yy += 4 * Z
        for ln in lines_for(d, st["body"], bodyf, colw):
            T(d, (x0, yy), ln, bodyf, fill=TXT)
            yy += 13 * Z
        yy += 3 * Z
        T(d, (x0, yy), st["src"], srcf, fill=DIM)
        bottom = max(bottom, yy + 10 * Z)
    y = bottom + 4 * Z
    HR(d, L, R, y, 1)
    y += 6 * Z
    gk = F(F_BOLD, 8.5)
    gs, gss = F(F_SERIF, 19), F(F_SERIF, 16.5)
    gsn, gh = F(F_BOLD, 6.5), F(F_SERIF, 13.5)
    gb, gsrc = F(F_REG, 9.5), F(F_BOLD, 7.5)
    cellw = (R - L - 3 * gut) // 4
    cellh = 96 * Z
    gap = 5 * Z
    for i, st in enumerate(GRID12):
        row, col = divmod(i, 4)
        x0 = L + col * (cellw + gut)
        y0 = y + row * (cellh + gap)
        x1 = x0 + cellw
        d.line([(x0, y0), (x1, y0)], fill=st["c"], width=3 * Z)
        yy = y0 + 5 * Z
        badge(d, x0, yy, st["n"], st["c"], bw=13, bh=11, pt=8)
        T(d, (x0 + 17 * Z, yy), st["kick"], gk, fill=st["c"])
        sw = 60 * Z
        f = gss if len(st["stat"]) > 5 else gs
        T(d, (x0, yy + 15 * Z), st["stat"], f)
        for j, ln in enumerate(lines_for(d, st["sl"], gsn, sw)[:2]):
            T(d, (x0, yy + (36 + j * 8) * Z), ln, gsn, fill=DIM)
        tx = x0 + sw + 4 * Z
        tw = x1 - tx
        yy += 15 * Z
        for ln in lines_for(d, st["head"], gh, tw):
            T(d, (tx, yy), ln, gh)
            yy += 16 * Z
        yy += 2 * Z
        for ln in lines_for(d, st["body"], gb, tw)[:3]:
            T(d, (tx, yy), ln, gb, fill=TXT)
            yy += 11.5 * Z
        T(d, (tx, yy + 2 * Z), st["src"], gsrc, fill=DIM)
    y += 3 * cellh + 2 * gap + 6 * Z
    HR(d, L, R, y, 1)
    y += 4 * Z
    T(d, (L, y), "WHERE IT HAPPENED", F(F_BOLD, 11))
    T(d, (L + 150 * Z, y), "pins carry the story numbers", F(F_REG, 9.5), fill=DIM)
    y += 16 * Z
    mh = 92 * Z
    paint_map(d, L, y, R - L, mh)
    y += mh + 4 * Z
    HR(d, L, R, y, 1)
    y += 4 * Z
    d.rectangle([L, y, R, y + 14 * Z], fill=INK)
    T(d, (L + 5 * Z, y + Z), "ALSO ON SATURDAY 28 NOV", F(F_BOLD, 10), fill=WHITE)
    y += 17 * Z
    af, ab, asrc = F(F_REG, 9), F(F_BOLD, 9), F(F_REG, 8)
    half = (R - L) // 2
    rows = (len(REST) + 1) // 2
    for i, (num, headline, source) in enumerate(REST):
        col = i % 2
        row = i // 2
        x0 = L + col * half
        yy = y + row * 9 * Z
        T(d, (x0, yy), str(num), ab, fill=RED)
        nx = x0 + d.textlength(f"{num}  ", font=ab)
        room = half - (nx - x0) - 4 * Z
        trimmed = headline
        while d.textlength(trimmed + "  - " + source, font=af) > room and len(trimmed) > 20:
            trimmed = trimmed[:-1].rstrip(" ,;")
        T(d, (nx, yy), trimmed, af)
        sx = nx + d.textlength(trimmed + "  ", font=af)
        T(d, (sx, yy), "- " + source, asrc, fill=DIM)
    y += rows * 9 * Z + 6 * Z
    HR(d, L, R, y, 1)
    y += 4 * Z
    d.rectangle([L, y, L + 74 * Z, y + 13 * Z], fill=RED)
    T(d, (L + 5 * Z, y + Z), "DATE CHECK", F(F_BOLD, 9.5), fill=WHITE)
    nf = F(F_REG, 9)
    nx = L + 80 * Z
    for ln in lines_for(d, SKIPPED, nf, R - nx):
        T(d, (nx, y), ln, nf, fill=TXT)
        y += 11 * Z
    y += 4 * Z
    T(d, (W // 2, y),
      ("Every story here happened, or was first reported, on Saturday 28 "
       "November 2026, as the named outlets reported it. Maps and drawings "
       "are original vector-style art."),
      F(F_REG, 8), fill=DIM, anchor="ma")
    return img.resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build_page().save(os.path.join(here, "entry.png"))
    print("wrote entry.png")
