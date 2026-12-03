#!/usr/bin/env python3
"""Generate frontpage.png v2 — one image summing up the world news of
Thursday 3 December 2026, for the make.fun bounty news-image-20261203.

Written fresh for this entry. Every count printed on the page (stories,
regions, sources, fields) is computed from the story data below, so the
page is internally consistent by construction. Deterministic: no network,
no randomness. Output: frontpage.png, 1024x1024, next to this file.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

W = H = 1024
BG = (247, 243, 232)
CARD = (255, 253, 246)
INK = (18, 18, 18)
GREY = (84, 84, 84)
ACCENT = (154, 26, 26)
NAVY = (24, 46, 84)
GREEN = (22, 110, 52)
GOLD = (176, 124, 22)

# ---------------------------------------------------------------- stories
# (region, field, source, status) ride along so the header counts are real.
SCENES = [
    dict(n=1, region="EUROPE - UKRAINE", field="War", source="Kyiv Independent / Al Jazeera",
         status="CONFIRMED", head="Kyiv counts its dead: 24 killed across Ukraine",
         body="Daytime drone and missile barrage: 10 dead in the capital, 6 at a Kharkiv bus "
              "station, 4 in Zaporizhzhia, 3 in Odesa, 1 in Poltava. German embassy damaged.",
         scene="kyiv"),
    dict(n=2, region="EAST ASIA - CHINA", field="Diplomacy", source="SCMP / Al Jazeera",
         status="CONFIRMED", head="Kim ends first China state visit in 44 years",
         body="Last stop Tianjin after talks with Xi (1 Dec) and tea (2 Dec); Xi pledges closer "
              "ties. The last such visit was Kim Il-sung's in 1982.",
         scene="train"),
    dict(n=3, region="AFRICA - MAURITANIA", field="Disaster", source="France 24 (AFP, IOM)",
         status="CONFIRMED", head="Migrant boat disaster: toll put at 224",
         body="Pirogue left Bargny, Senegal on 19 Nov with 395 aboard; about 171 survived. "
              "IOM says at least 100 dead; Mauritania has not yet confirmed the toll.",
         scene="boat"),
]

STATS = [
    dict(n=4, region="MIDDLE EAST - GAZA", field="Aid", source="UN News / Al Jazeera",
         status="CONFIRMED", big="20,000", head="Storm floods Gaza tents",
         body="Fourth winter in tents; meningitis fears among 2 million people in the Strip."),
    dict(n=5, region="MIDDLE EAST - ISRAEL", field="Politics", source="Times of Israel",
         status="CONFIRMED", big="48 / 61", head="Eisenkot bloc nears a majority",
         body="Pact with Bennett-Lapid list; bloc has 48 of 120 seats, 61 needed to oust Netanyahu."),
    dict(n=6, region="MIDDLE EAST - RIYADH", field="War", source="Al Jazeera / SCMP",
         status="CONFIRMED", big="4 HURT", head="Houthi missile debris hits Riyadh",
         body="Intercepted missile debris fell on an office tower; four wounded, coalition says."),
    dict(n=7, region="N. AMERICA - U.S.", field="Law", source="AP / Al Jazeera",
         status="CONFIRMED", big="TO TRUMP", head="Epstein files bill heads to Trump",
         body="Senate passes the second Epstein transparency bill; it now goes to the president."),
    dict(n=8, region="SPACE - PASADENA", field="Space", source="NASA",
         status="DUE", big="20:14 UTC", head="Europa Clipper swings past Earth tonight",
         body="Jupiter-bound probe passes 3,140-3,450 km up for a gravity assist."),
]

BRIEFS = [
    ("EUROPE", "War", "AP", "Kharkiv bus station strike kills 6, wounds 12"),
    ("EUROPE", "Energy", "BBC", "EU boards a 'shadow fleet' ship in the Arabian Sea"),
    ("MIDDLE EAST", "Energy", "ANI", "Ship hit in Hormuz; two Indian crew safe"),
    ("OCEANIA", "Politics", "AP", "PNG parliament rejects Bougainville independence"),
    ("AFRICA", "Economy", "Reuters", "DR Congo halts cobalt exports; prices firm"),
    ("GLOBAL", "Science", "NASA", "NASA grows strawberries and melons in ISS-like chambers"),
    ("AFRICA", "Culture", "BBC", "Uganda mourns singer Jose Chameleone, dead at 47"),
    ("S. ASIA", "Sport", "ESPN", "South Africa beat Bangladesh by 6 wickets"),
    ("OCEANIA", "Sport", "BBC", "England seal T20 series 3-2 over Australia"),
    ("S. ASIA", "Sport", "TOI", "Four Indian women boxers reach World Cup finals"),
    ("S. ASIA", "Markets", "Reuters", "Rupee falls to a near two-week low against the dollar"),
    ("S. ASIA", "Economy", "Reuters", "RBI policy decision in focus amid inflation"),
    ("GLOBAL", "Markets", "Reuters", "Gold in focus ahead of the US Fed meeting"),
    ("OCEANIA", "Economy", "The West", "Australia GDP slows to 1.9%, misses forecasts"),
    ("EUROPE", "Tech", "BBC", "UK Parliament bans smart glasses on its grounds"),
    ("N. AMERICA", "Law", "AP", "Judge halts Nidal Hasan firing-squad execution"),
    ("LATIN AMERICA", "Law", "Reuters", "Tribunal rejects Argentina's bid on Falklands oil"),
    ("EAST ASIA", "Diplomacy", "KCNA", "Kim: China ties are the 'first strategic task'"),
    ("EUROPE", "Diplomacy", "AP", "Rubio warns Russia's war may spread beyond Ukraine"),
    ("EUROPE", "War", "NATO", "NATO aid to Ukraine totals EUR 67bn, Rutte says"),
    ("MIDDLE EAST", "War", "Israel", "Israel says Arrow-4 missile defence tests pass"),
    ("EUROPE", "Sport", "McLaren", "F1 finale: Antonelli is champion on 427 points"),
    ("N. AMERICA", "Transport", "FAA", "FAA finds fault behind US air chaos, seeks $10.1bn"),
    ("AFRICA", "Economy", "Reuters", "African nations seek a stake in De Beers"),
    ("GLOBAL", "Culture", "OUP", "'Slopaganda' is named Oxford Word of the Year 2026"),
    ("S. ASIA", "Politics", "TOI", "Lok Sabha passes Delimitation Bill 363-166: seats 790 to 850"),
    ("AFRICA", "Crime", "BBC", "122 bodies found in Cape Town; police probe"),
    ("EUROPE", "War", "Al Jazeera", "Moscow says it downed 852 drones (claim)"),
    ("EUROPE", "Crime", "Al Jazeera", "Two held in London over aiding Iranian spies"),
    ("EUROPE", "Sport", "ESPN", "Newcastle beat Manchester United 2-1"),
    ("MIDDLE EAST", "Politics", "Al Jazeera", "Hezbollah protests in Beirut; a soldier killed"),
    ("MIDDLE EAST", "Law", "Al Jazeera", "Syrian general sent to France in the sarin case"),
    ("MIDDLE EAST", "War", "Al Jazeera", "Tehran threatens Gulf energy hubs (claim)"),
    ("MIDDLE EAST", "War", "Al Jazeera", "Yemen govt: Houthis killed 4 children in Lahij (claim)"),
    ("MIDDLE EAST", "Diplomacy", "Reuters", "Syria made eligible for US arms aid"),
    ("AFRICA", "Sport", "CAF", "Hakimi and Chawinga named Africa's best"),
    ("S.E. ASIA", "Economy", "SCMP", "Singapore's SIA puts $935.6m into Air India"),
    ("S.E. ASIA", "Crime", "Al Jazeera", "Papua unrest: 30+ buildings burnt in Jayapura"),
    ("S. ASIA", "Markets", "BusinessLine", "Sensex falls 818 points ahead of Friday's RBI decision"),
    ("N. AMERICA", "Weather", "AP / NWS", "California storm eases; one presumed dead, floods hit Thousand Oaks"),
    ("EUROPE", "Sport", "Chess.com", "Chess: Sindarov leads Gukesh 4.5-2.5; Game 8 today"),
    ("MIDDLE EAST", "War", "OHCHR", "Lebanon toll passes 4,000 since March, UN says"),
    ("S.E. ASIA", "Transport", "AP", "Myanmar bus crash kills at least 24, students among dead"),
    ("MIDDLE EAST", "War", "MSF", "Two MSF staff killed in an Israeli strike on a Gaza clinic"),
    ("MIDDLE EAST", "Religion", "AP", "Settlers set fire to two West Bank churches; condemnation follows"),
    ("MIDDLE EAST", "War", "Washington Post", "Iran used Starlink in attacks on US forces; SpaceX disputes the claim"),
    ("MIDDLE EAST", "War", "UN", "UN: Israel likely committed war crimes in Lebanon, Mar-Jun"),
]

ALL = SCENES + STATS + BRIEFS
TOTAL = len(ALL) + 8  # briefs list is numbered from 9; TOTAL recount below
TOTAL = 8 + len(BRIEFS)
REGIONS = len({s["region"].split(" - ")[0] for s in SCENES + STATS} | {b[0] for b in BRIEFS})
SOURCES = len({s["source"] for s in SCENES + STATS} | {b[2] for b in BRIEFS})
FIELDS = len({s["field"] for s in SCENES + STATS} | {b[1] for b in BRIEFS})

TIMELINE = [
    ("OVERNIGHT", "Kim ends Beijing visit"),
    ("MORNING", "UN war crimes in Lebanon"),
    ("MIDDAY", "Kyiv hit: 24 dead"),
    ("AFTERNOON", "Epstein bill to Trump"),
    ("EVENING", "Estonia border shut"),
    ("TONIGHT", "Clipper flyby 20:14 UTC"),
]

# coarse dot world map, 54 x 19 (land = #)
MAP = [
    "                                                      ",
    "      #######            #####  ##########            ",
    "   ###########      #######################  #####    ",
    "  ############       ###################### ########  ",
    "   #########          ##################   ######     ",
    "    ######            ################    ####       ",
    "     ####              ##############     ##         ",
    "     ###                ##########                    ",
    "      ##                 ########        #####       ",
    "      ###                 ######        ########     ",
    "       ###                 ####         ########     ",
    "       ####                 ##           ######      ",
    "        ###                                ####       ",
    "        ##                                  ##        ",
    "       ##                                                     ",
    "                                          #####         ",
    "                                           ###          ",
    "                                                      ",
]
# pins: story number -> (col, row)
PINS = {1: (26, 3), 2: (41, 4), 3: (22, 8), 4: (27, 6), 5: (29, 7), 7: (10, 4), 8: (7, 5)}

# ---------------------------------------------------------------- drawing
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, font, maxw, leading, fill=INK, max_lines=None):
    lines = wrap(text, font, maxw)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and d.textlength(last + "...", font=font) > maxw:
            last = last[:-1]
        lines[-1] = last + "..."
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def chip(x, y, label, color=GREEN):
    f = F(SANS_B, 9)
    tw = d.textlength(label, font=f)
    d.rectangle([x, y, x + tw + 10, y + 15], fill=color)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return x + tw + 10

def tag(x, y, label):
    f = F(SANS_B, 10)
    tw = d.textlength(label, font=f)
    d.rectangle([x, y, x + tw + 10, y + 16], fill=ACCENT)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))

# --- header
d.rectangle([0, 0, W, 5], fill=INK)
d.text((24, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=ACCENT)
hdr_r = f"{TOTAL} STORIES - {REGIONS} REGIONS - THU 3 DEC 2026"
d.text((W - 24 - d.textlength(hdr_r, font=F(SANS_B, 13)), 10), hdr_r, font=F(SANS_B, 13), fill=INK)
d.text((24, 30), "Thursday 3 December 2026", font=F(SERIF_B, 47), fill=INK)
sub = "Kyiv counts 24 dead - Kim heads home from China - toll 224 off Mauritania - Clipper flies past Earth tonight"
d.text((24, 84), sub, font=F(SANS, 14.5 if False else 14), fill=GREY)

# --- stats strip
stats = [(str(TOTAL), "STORIES"), (str(REGIONS), "REGIONS"), (str(SOURCES), "SOURCES"), (str(FIELDS), "FIELDS")]
sx, sw = 24, (W - 48 - 3 * 10) // 4
for i, (num, lab) in enumerate(stats):
    x = sx + i * (sw + 10)
    d.rectangle([x, 106, x + sw, 140], outline=INK, width=1)
    d.text((x + 12, 111), num, font=F(SERIF_B, 20), fill=ACCENT)
    d.text((x + 12 + d.textlength(num, font=F(SERIF_B, 20)) + 8, 118), lab, font=F(SANS_B, 11), fill=INK)

# --- timeline
ty = 148
segw = (W - 48) // 6
for i, (when, what) in enumerate(TIMELINE):
    x = 24 + i * segw
    d.text((x, ty), when, font=F(SANS_B, 10), fill=ACCENT)
    block(x, ty + 14, what, F(SANS, 10), segw - 8, 12, fill=GREY, max_lines=2)
d.line([24, ty + 42, W - 24, ty + 42], fill=INK, width=2)

# --- scenes
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    d.ellipse([x + w - 52, y + 10, x + w - 20, y + 42], fill=(240, 180, 60))
    for bx, bh in [(8, 26), (38, 36), (72, 22), (104, 32), (140, 24), (172, 34), (206, 26), (238, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 24, y + h], fill=(30, 38, 66))
        d.rectangle([x + bx + 5, y + h - bh + 6, x + bx + 10, y + h - bh + 11], fill=(250, 210, 90))
        d.rectangle([x + bx + 14, y + h - bh + 14, x + bx + 19, y + h - bh + 19], fill=(250, 210, 90))
    d.polygon([(x + 30, y + 14), (x + 44, y + 22), (x + 28, y + 24)], fill=(200, 200, 210))

def scene_train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 198, 224))
    d.rectangle([x + w - 120, y + 8, x + w - 8, y + h - 26], fill=(214, 196, 160))
    d.polygon([(x + w - 126, y + 10), (x + w - 64, y - 6 + 6), (x + w - 2, y + 10)], fill=ACCENT)
    d.rectangle([x + w - 104, y + 26, x + w - 88, y + h - 26], fill=(120, 96, 64))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 130, 84))
    d.rectangle([x + 10, y + h - 52, x + 150, y + h - 28], fill=(32, 84, 54))
    for i in range(5):
        d.rectangle([x + 20 + i * 26, y + h - 47, x + 36 + i * 26, y + h - 36], fill=(240, 230, 170))
    d.rectangle([x + 10, y + h - 30, x + 150, y + h - 26], fill=(20, 20, 20))

def scene_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 196, 222))
    d.ellipse([x + 14, y + 8, x + 40, y + 34], fill=(246, 200, 84))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(38, 96, 148))
    d.polygon([(x + 70, y + h - 32), (x + 210, y + h - 32), (x + 188, y + h - 16), (x + 92, y + h - 16)], fill=(122, 76, 40))
    d.rectangle([x + 128, y + h - 52, x + 134, y + h - 32], fill=(80, 52, 28))
    d.polygon([(x + 134, y + h - 52), (x + 160, y + h - 34), (x + 134, y + h - 34)], fill=(245, 240, 220))
    d.ellipse([x + w - 52, y + h - 24, x + w - 28, y + h - 8], outline=(230, 90, 40), width=4)

SCENE_FN = {"kyiv": scene_kyiv, "train": scene_train, "boat": scene_boat}
cy0 = ty + 52
cw = (W - 48 - 2 * 12) // 3
ch = 252
for i, s in enumerate(SCENES):
    x = 24 + i * (cw + 12)
    d.rectangle([x, cy0, x + cw, cy0 + ch], fill=CARD, outline=INK, width=1)
    SCENE_FN[s["scene"]](x + 8, cy0 + 8, cw - 16, 74)
    tag(x + 10, cy0 + 90, f'{s["n"]} - {s["region"]}')
    yy = block(x + 10, cy0 + 112, s["head"], F(SERIF_B, 16), cw - 20, 19, max_lines=3)
    yy = block(x + 10, yy + 2, s["body"], F(SANS, 11), cw - 20, 14, max_lines=5)
    d.text((x + 10, cy0 + ch - 34), "Source: " + s["source"], font=F(SANS, 9), fill=GREY)
    chip(x + 10, cy0 + ch - 18, s["status"])

# --- stat cards
sy0 = cy0 + ch + 10
sw5 = (W - 48 - 4 * 10) // 5
sh = 128
for i, s in enumerate(STATS):
    x = 24 + i * (sw5 + 10)
    d.rectangle([x, sy0, x + sw5, sy0 + sh], fill=CARD, outline=INK, width=1)
    d.text((x + 9, sy0 + 6), s["big"], font=F(SERIF_B, 19), fill=NAVY)
    ix, iy = x + sw5 - 40, sy0 + 7
    if i == 0:
        d.polygon([(ix, iy + 16), (ix + 15, iy), (ix + 30, iy + 16)], outline=NAVY, width=2)
        d.line([ix + 15, iy + 6, ix + 15, iy + 16], fill=NAVY, width=2)
    elif i == 1:
        d.polygon([(ix, iy + 2), (ix + 15, iy - 3), (ix + 30, iy + 2)], fill=NAVY)
        for k in range(4):
            d.rectangle([ix + 3 + k * 7, iy + 4, ix + 6 + k * 7, iy + 15], fill=NAVY)
        d.rectangle([ix, iy + 16, ix + 30, iy + 18], fill=NAVY)
    elif i == 2:
        d.line([ix + 2, iy + 16, ix + 22, iy + 2], fill=ACCENT, width=3)
        d.polygon([(ix + 22, iy + 2), (ix + 29, iy), (ix + 27, iy + 8)], fill=ACCENT)
        d.line([ix + 6, iy + 14, ix + 2, iy + 20], fill=GOLD, width=2)
    elif i == 3:
        d.arc([ix + 6, iy - 2, ix + 26, iy + 12], 180, 360, fill=NAVY, width=2)
        d.rectangle([ix + 2, iy + 12, ix + 30, iy + 14], fill=NAVY)
        for k in range(4):
            d.rectangle([ix + 5 + k * 7, iy + 14, ix + 7 + k * 7, iy + 19], fill=NAVY)
    else:
        d.rectangle([ix + 12, iy + 5, ix + 20, iy + 12], outline=NAVY, width=2)
        d.rectangle([ix, iy + 3, ix + 10, iy + 9], fill=NAVY)
        d.rectangle([ix + 22, iy + 8, ix + 32, iy + 14], fill=NAVY)
        d.line([ix + 16, iy + 12, ix + 16, iy + 18], fill=NAVY, width=2)
    yy = block(x + 9, sy0 + 34, s["head"], F(SERIF_B, 12), sw5 - 18, 14, max_lines=2)
    block(x + 9, yy + 1, s["body"], F(SANS, 9), sw5 - 18, 11, max_lines=4)

# --- bottom: map + date check (left), briefs (right)
by0 = sy0 + sh + 12
d.line([24, by0 - 4, W - 24, by0 - 4], fill=INK, width=2)
d.text((24, by0 + 2), "WHERE IT HAPPENED - PINS = STORY NUMBERS", font=F(SANS_B, 10), fill=ACCENT)
# simplified continent polygons in a 272x110 box (drawn for this entry)
mx, my = 24, by0 + 20
CONTINENTS = [
    [(8, 18), (30, 8), (58, 10), (66, 20), (54, 30), (44, 34), (36, 44), (24, 40), (14, 30)],
    [(62, 3), (77, 3), (75, 11), (63, 10)],
    [(38, 52), (52, 50), (58, 60), (52, 78), (44, 92), (38, 76), (34, 62)],
    [(116, 16), (132, 7), (150, 9), (157, 19), (147, 28), (134, 30), (123, 26), (115, 24)],
    [(121, 36), (140, 31), (156, 38), (161, 52), (151, 72), (139, 85), (128, 70), (121, 54)],
    [(158, 10), (200, 5), (238, 11), (253, 23), (237, 34), (215, 36), (201, 30), (187, 38), (177, 30), (163, 24)],
    [(205, 38), (214, 44), (211, 55), (203, 46)],
    [(228, 66), (252, 63), (259, 73), (247, 84), (231, 78)],
]
POLY_PINS = {1: (150, 19), 2: (229, 21), 3: (125, 43), 4: (157, 31), 5: (166, 38), 7: (31, 25), 8: (13, 30)}
for poly in CONTINENTS:
    d.polygon([(mx + px, my + py) for px, py in poly], fill=(198, 190, 166), outline=(120, 112, 92))
for px, py in [(216, 58), (228, 60), (240, 59)]:
    d.rectangle([mx + px, my + py, mx + px + 6, my + py + 3], fill=(198, 190, 166), outline=(120, 112, 92))
for num, (px, py) in POLY_PINS.items():
    d.ellipse([mx + px - 7, my + py - 7, mx + px + 7, my + py + 7], fill=ACCENT)
    t = str(num)
    d.text((mx + px - d.textlength(t, font=F(SANS_B, 8)) / 2, my + py - 4), t, font=F(SANS_B, 8), fill=(255, 255, 255))
map_end = my + 110
d.rectangle([24, map_end + 8, 24 + 272, map_end + 62], outline=ACCENT, width=1)
d.text((30, map_end + 12), "DATE CHECK - NOT 3 DECEMBER NEWS", font=F(SANS_B, 9), fill=ACCENT)
block(30, map_end + 26, "Michael Caine died 1 Dec - Warren Buffett died 1 Dec (tributes continue) - Spain's vote was 29 Nov. None is counted as today's news.",
      F(SANS, 9), 260, 11, max_lines=3)

# briefs in two columns, numbered from 9
bx = 312
bw2 = (W - bx - 24 - 16) // 2
per = (len(BRIEFS) + 1) // 2
last_y = by0
for ci in range(2):
    x = bx + ci * (bw2 + 16)
    yy = by0 + 2
    if ci == 0:
        d.text((x, yy), "AND ALSO - THE REST OF THURSDAY", font=F(SANS_B, 10), fill=ACCENT)
        yy += 16
    for j, (reg, fld, src, txt) in enumerate(BRIEFS[ci * per:(ci + 1) * per]):
        n = 9 + ci * per + j
        d.text((x, yy), f"{n}", font=F(SANS_B, 9), fill=ACCENT)
        yy2 = block(x + 20, yy, txt + " - " + src, F(SANS, 9), bw2 - 20, 11, max_lines=2)
        yy = yy2 + 3
    last_y = max(last_y, yy)

# --- footer
fy = H - 34
assert last_y < fy - 14, f"briefs overflow: last_y={last_y} footer={fy}"
d.line([24, fy - 6, W - 24, fy - 6], fill=INK, width=2)
d.text((24, fy), "Every story here happened or was first reported on Thursday 3 December 2026. Sources are named on each story.",
       font=F(SANS, 11), fill=INK)
d.text((24, fy + 15), "HOW SURE: CONFIRMED = 2+ major outlets - OFFICIAL = authority's word - REPORTED = one outlet - CLAIM = one side, unverified. Scenes are drawn, not photographs.",
       font=F(SANS, 9), fill=GREY)
d.rectangle([0, H - 5, W, H], fill=INK)

out = os.path.join(HERE, "frontpage.png")
img.save(out, format="PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes;", TOTAL, "stories,", REGIONS, "regions,", SOURCES, "sources,", FIELDS, "fields; briefs end y =", last_y)
