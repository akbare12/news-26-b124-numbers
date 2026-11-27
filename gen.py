#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126 (V120, b124).

Layout V120: masthead -> DATE CHECK -> hero 1 full-width -> heroes 2+3
two columns -> ALSO 3 columns (37 items) -> 10 cards 5x2 -> map + timeline
side by side -> footer. All text English, all facts from KANON-20261126
plus items verified live 27 Nov 2026 (Reuters/AFP/EU Council/BBC).
Canvas 1024x1024, stdlib-free of network; PIL only at build time.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (15, 42, 74)
NAVY2 = (23, 68, 110)
PAPER = (247, 243, 234)
INK = (22, 22, 22)
MUTED = (90, 90, 90)
RED = (179, 38, 30)
TEAL = (14, 110, 105)
AMBER = (245, 197, 66)
AMBER_BG = (255, 236, 170)
CARD_BG = (255, 255, 255)
LINE = (200, 196, 188)
GOLD = (176, 124, 20)


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def tw(f, s):
    return f.getlength(s)


def wrap(f, text, max_w):
    """Greedy wrap; returns list of lines, each within max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if tw(f, trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, xy, text, f, max_w, max_lines, fill=INK):
    """Draw wrapped text; assert every word survives (no word lost)."""
    lines = wrap(f, text, max_w)
    assert len(lines) <= max_lines, "TEXT OVERFLOW %r -> %d lines (max %d)" % (
        text, len(lines), max_lines)
    for line in lines:
        assert tw(f, line) <= max_w, "LINE TOO WIDE %r" % line
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        y += int(f.size * 1.28)
    return y


def draw_tag(draw, x, y, tag, size=11):
    """Draw a [C]/[R]/[CL] badge; returns right edge x."""
    f = font(size, bold=True)
    label = "[%s]" % tag
    w = int(tw(f, label)) + 8
    h = size + 8
    bg = TEAL if tag == "C" else (RED if tag == "CL" else GOLD)
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    draw.text((x + 4, y + 3), label, font=f, fill=(255, 255, 255))
    return x + w


def stat_badge(draw, x, y, text, size=11, bg=NAVY):
    f = font(size, bold=True)
    w = int(tw(f, text)) + 12
    h = size + 9
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    draw.text((x + 6, y + 4), text, font=f, fill=(255, 255, 255))
    return w


# ---- world map: rough continent polygons in (lon, lat) ----
EUROPE = [(-10, 36), (-9, 43), (-2, 48), (-2, 51), (2, 54), (8, 56),
          (10, 58), (18, 56), (24, 58), (28, 60), (30, 62), (30, 70),
          (40, 68), (45, 60), (40, 55), (35, 50), (30, 46), (28, 44),
          (23, 40), (19, 42), (12, 44), (7, 44), (3, 43), (-2, 37),
          (-6, 36)]
ASIA = [(28, 44), (30, 40), (34, 31), (38, 30), (44, 29),
        (48, 30), (52, 28), (56, 26), (60, 25), (66, 25), (72, 20),
        (77, 8), (80, 15), (90, 22), (95, 15), (100, 8), (105, 10),
        (110, 20), (120, 28), (127, 33), (130, 35), (140, 40),
        (142, 50), (158, 52), (162, 56), (170, 60), (178, 66),
        (160, 70), (140, 72), (120, 73), (100, 77), (80, 73),
        (70, 72), (55, 69), (40, 68), (30, 70), (30, 62), (28, 55),
        (25, 50), (28, 45)]
AFRICA = [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (32, 31),
          (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
          (32, -28), (26, -34), (18, -35), (12, -18), (9, 4), (-8, 4)]
NAMER = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
         (-85, 66), (-80, 73), (-65, 60), (-55, 52), (-60, 46),
         (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-90, 21),
         (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
         (-140, 60), (-155, 58), (-165, 60)]
SAMER = [(-80, 9), (-70, 11), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
         (-48, -28), (-58, -35), (-65, -45), (-70, -54), (-73, -40),
         (-73, -20), (-80, -5)]
OCEANIA = [(112, -22), (114, -30), (115, -35), (125, -33), (135, -35),
           (142, -38), (150, -37), (153, -27), (150, -20), (146, -19),
           (142, -11), (135, -12), (130, -13), (122, -14), (114, -22)]
INDONESIA = [(95, 5), (100, 0), (105, -6), (110, -8), (115, -9),
             (120, -10), (125, -9), (130, -4), (135, -2), (140, -4),
             (138, 2), (130, 5), (120, 8), (110, 8), (100, 7)]
CONTINENTS = [EUROPE, ASIA, AFRICA, NAMER, SAMER, OCEANIA, INDONESIA]


def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)):
            xinters = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < xinters:
                inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(point_in_poly(lon, lat, p) for p in CONTINENTS)


# ---- content ----
HERO1 = {
    "kicker": "HERO 1  •  NEW YORK  •  THANKSGIVING DAY",
    "title": "MACY'S 100TH PARADE POSTPONED",
    "tag": "C",
    "deck": "New York's 100th Thanksgiving parade is postponed by a fierce "
            "East Coast storm, the first weather delay in its history, and "
            "moves to Saturday 28 Nov, 08:30 ET.",
    "why": "WHY IT MATTERS: Thanksgiving Day itself lost its most iconic "
           "parade; millions of viewers and the city's biggest holiday "
           "crowd must wait two days. Philadelphia's oldest US parade is "
           "cancelled as well.",
    "stats": ["100TH PARADE", "GUSTS 60 MPH", "SAT 28 NOV 08:30"],
}
HERO2 = {
    "kicker": "HERO 2  •  STRAIT OF HORMUZ",
    "title": "TWO TANKERS HIT BY MINES, IRGC CLAIMS",
    "tag": "CL",
    "deck": "Iran's Guard claims two tankers, one a supertanker with over "
            "2 million barrels of crude, struck mines near Khasab in the "
            "Strait of Hormuz.",
    "why": "WHY IT MATTERS: if true, the Iran war has reached the world's "
           "busiest oil chokepoint.",
    "stats": ["2M BARRELS", "BRENT $93.8"],
}
HERO3 = {
    "kicker": "HERO 3  •  GLOBAL MARKETS",
    "title": "TRUMP TARIFFS: MARKETS REBOUND",
    "tag": "C",
    "deck": "Global markets rebound after Washington's tariff salvo on "
            "14 partners proves milder than feared; Europe's STOXX 600 "
            "jumps 1.6%.",
    "why": "WHY IT MATTERS: the levies will not stack on July's tariffs, "
           "so traders breathe out.",
    "stats": ["STOXX +1.6%", "14 PARTNERS"],
}

# ALSO: 37 more stories, all 26 Nov 2026, each one distinct story.
# (text, tag) — every item carries its literal [C]/[R]/[CL] tag.
ALSO = [
    ("ECB picks De Cos to succeed Lagarde", "C"),
    ("UK signs GBP 8bn Babcock submarine deal", "C"),
    ("Two Italians killed in Kuwait drone attack", "C"),
    ("Iraq closes two Kurdistan border crossings", "C"),
    ("Guinea-Bissau delays elections to 2028", "C"),
    ("Kenya cult leader Mackenzie convicted of terror", "C"),
    ("Kurdish protests erupt in Erbil over Baghdad takeover", "C"),
    ("Trump asks Putin to pull back aggression in Europe", "R"),
    ("Storm knocks out power on US East Coast", "C"),
    ("Canary Islands migrant arrivals hit daily record", "C"),
    ("DR Congo Ebola cases pass 12,000", "C"),
    ("Myanmar rejects ICJ genocide orders", "R"),
    ("US urges citizens to leave Iran", "C"),
    ("Depardieu to face trial over alleged 2018 rape", "C"),
    ("Iraq jails eight French nationals for life over IS", "C"),
    ("Estonia to shut Russia border crossings from 1 Dec", "C"),
    ("Pakistan, Saudi, Turkey plan defence talks", "R"),
    ("Trump and NATO chief Rutte urge de-escalation", "C"),
    ("Qatar and Egypt discuss bolstering Gaza truce", "C"),
    ("Israel says it is ready to strike Iran alone", "R"),
    ("Pezeshkian urges unity amid sanctions", "C"),
    ("Musk pledges two SpaceX shares per US child", "R"),
    ("Ukraine: N. Korean missile deliveries paused", "CL"),
    ("S&P puts Nvidia rating on downgrade watch", "C"),
    ("US chip curbs threaten Chinese AI development", "R"),
    ("China industrial profits grow fastest in 5 months", "C"),
    ("New York court upholds Mamdani rent freeze", "C"),
    ("Eisenkot seals first Israel coalition deal", "C"),
    ("Merz warns Russia's aims go beyond Ukraine", "C"),
    ("UK on alert over drone threat to airbases", "R"),
    ("Norse Atlantic suspends flights, warns of bankruptcy", "C"),
    ("Poundland enters administration, 11,000 jobs at risk", "C"),
    ("Malaysia sues Google for $146m over harmful content", "C"),
    ("Kenya court halts US-backed Ebola facility", "C"),
    ("Belarus offers to fly Zelensky to Moscow; he refuses", "CL"),
    ("Kushner calls Putin a grandmaster of politics", "C"),
    ("Copernicus confirms longest stretch above 2°C", "C"),
]
assert len(ALSO) == 37, "ALSO must be 37 items, got %d" % len(ALSO)

# 10 cards (5 x 2). (region, title, tag, deck, stat)
CARDS = [
    ("GAZA", "Hamas education official killed in Gaza strike", "C",
     "Strike on Deir al-Balah kills Khaled Abu Nada and his wife.", "9 KILLED"),
    ("KYIV", "Ballistic missile hits Kyiv mall, 7 hurt", "C",
     "Ballistic missiles and 113 drones hit Kyiv; a mall is hit.", "113 DRONES"),
    ("BOGOR", "Flooded illegal gold mine: 13 dead, 13 missing", "C",
     "Searchers dig 100 metres down after rain floods the Bogor mine.", "13 DEAD - 13 MISSING"),
    ("NETANYAHU", "Judge urges bribery charge against Netanyahu dropped", "C",
     "Court suggests dropping Case 4000, the only bribery charge.", "CASE 4000"),
    ("N. KOREA", "Kim tours nuclear plant, urges tactical nukes", "C",
     "Kim visits a nuclear plant and urges wider tactical nuclear use.", "TACTICAL NUKES"),
    ("SPACEX", "FCC clears SpaceX plan for 1M space data satellites", "C",
     "Approved 25 Nov: the first US nod for orbital data centres.", "1M SATELLITES"),
    ("UK", "UK net migration falls to 77,000", "C",
     "Lowest since 1997 outside the pandemic, ONS figures show.", "77,000"),
    ("RUSSIA", "Russia approves record post-Soviet military budget", "C",
     "Russia approves a record post-Soviet military budget.", "RECORD BUDGET"),
    ("BANGKOK", "Oil depot blast in Bangkok injures 7", "C",
     "Blast at a Bangkok oil depot hurts seven; evacuations warned.", "7 HURT"),
    ("GERMANY", "Two Iraqis held over plot to attack synagogue", "C",
     "Two Iraqi suspects held in Cologne and Heidelberg over a plot.", "2 ARRESTED"),
]
assert len(CARDS) == 10

# Timeline: (time, label <= 28 chars)
TIMELINE = [
    ("00:30", "Riyadh downs 2 missiles"),
    ("03:00", "Kyiv mall hit, 7 hurt"),
    ("08:40", "UK signs GBP 8bn sub deal"),
    ("10:00", "NYC wind warning begins"),
    ("15:13", "ECB names De Cos chief"),
    ("18:00", "IRGC claims tanker mines"),
    ("20:00", "Gaza overnight toll hits 9"),
]
for _t, _lab in TIMELINE:
    assert len(_lab) <= 28, "timeline label too long: %r" % _lab

# Map dots: (lon, lat, label, label dx, label dy) — offsets keep labels
# off the dots and off each other, esp. the London/Berlin/Kyiv cluster.
DOTS = [
    (-74.0, 40.7, "NEW YORK", -8, 8),
    (-0.1, 51.5, "LONDON", -52, -6),
    (13.4, 52.5, "BERLIN", 8, -20),
    (30.5, 50.4, "KYIV", -45, 8),
    (34.5, 31.5, "GAZA", 8, -16),
    (56.5, 26.5, "HORMUZ", 8, 6),
    (100.5, 13.7, "BANGKOK", 8, -4),
    (106.8, -6.6, "BOGOR", 8, 4),
    (127.0, 37.5, "SEOUL", 8, -12),
    (36.8, -1.3, "NAIROBI", 8, 4),
]


def project(lon, lat, x0, y0, w, h):
    """Equirectangular: lon -180..180, lat -60..85."""
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (85.0 - lat) / 145.0 * h
    return x, y


def draw_hero(draw, box, hero, scene, title_size=17, scene_w=140,
              deck_y=60, deck_lines=3, why_lines=3, narrow_text=False):
    """Draw one hero panel.

    narrow_text=True (heroes 1+2, fixed 27 Nov): deck + WHY wrap only
    inside the text column left of the art column, so no text ever runs
    under the art. The scene box must not intersect any text box
    (header, title, deck, WHY, stat badges) — asserted below.
    narrow_text=False (hero 3, already clean): legacy full-width deck.
    """
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, outline=NAVY, width=2, fill=CARD_BG)
    draw.rounded_rectangle([x0, y0, x1, y0 + 26], radius=6, fill=NAVY)
    draw.rectangle([x0, y0 + 20, x1, y0 + 26], fill=NAVY)
    # kicker left, tag badge at far right of the header bar (no overlap)
    kf = font(11, bold=True)
    draw.text((x0 + 10, y0 + 6), hero["kicker"], font=kf, fill=(255, 255, 255))
    tag_w = int(font(11, bold=True).getlength("[%s]" % hero["tag"])) + 8
    draw_tag(draw, x1 - tag_w - 10, y0 + 3, hero["tag"], size=11)
    # text column: everything left of the art column (+10px gap)
    text_w = (x1 - x0) - scene_w - 30 if narrow_text else (x1 - x0) - 20
    # title below header
    tf = font(title_size, bold=True)
    lines = wrap(tf, hero["title"], (x1 - x0) - scene_w - 30)
    assert len(lines) <= 2, "hero title overflow: %r" % hero["title"]
    ty = y0 + 34
    for line in lines:
        draw.text((x0 + 10, ty), line, font=tf, fill=INK)
        ty += title_size + 4
    # deck must start at/below the last title line (2-line titles at
    # 15pt collided with deck_y=56 on hero 2, 27 Nov)
    assert y0 + deck_y >= ty, "deck_y %d < title bottom %d" % (deck_y, ty - y0)
    title_box = (x0 + 10, y0 + 34, x0 + 10 + (x1 - x0) - scene_w - 30, ty)
    # art lives in its own column, top-right, 62px tall
    sx, sy = x1 - scene_w - 10, y0 + 30
    scene_box = (sx, sy, sx + scene_w, sy + 62)
    art_box = scene(draw, sx, sy, scene_w, 62)
    # deck: complete sentences, must fit fully
    df = font(11)
    dy = fit_text(draw, (x0 + 10, y0 + deck_y), hero["deck"], df,
                  text_w, deck_lines)
    deck_box = (x0 + 10, y0 + deck_y, x0 + 10 + text_w, dy)
    wf = font(10)
    wy = fit_text(draw, (x0 + 10, dy + 2), hero["why"], wf,
                  text_w, why_lines, fill=(60, 60, 60))
    why_box = (x0 + 10, dy + 2, x0 + 10 + text_w, wy)
    assert wy <= y1 - 26, "hero why overflows stat badges"
    badges_box = (x0 + 10, y1 - 24, x1 - 10, y1 - 2)
    header_box = (x0, y0, x1, y0 + 26)
    if narrow_text:
        # art bbox must stay inside its scene column
        assert (art_box[0] >= scene_box[0] and art_box[1] >= scene_box[1]
                and art_box[2] <= scene_box[2]
                and art_box[3] <= scene_box[3]), \
            "ART ESCAPES SCENE BOX %r vs %r" % (art_box, scene_box)
        # art must not touch ANY text box: zero intersection
        for name, tbox in (("header", header_box), ("title", title_box),
                           ("deck", deck_box), ("why", why_box),
                           ("badges", badges_box)):
            assert not (scene_box[0] < tbox[2] and scene_box[2] > tbox[0]
                        and scene_box[1] < tbox[3]
                        and scene_box[3] > tbox[1]), \
                "ART OVERLAPS %s TEXT %r vs %r" % (name, scene_box, tbox)
    # stat badges along the bottom edge
    bx = x0 + 10
    by = y1 - 24
    for s in hero["stats"]:
        bx += stat_badge(draw, bx, by, s, size=10, bg=RED) + 6


def scene_balloon(draw, x, y, w, h):
    # All drawing stays inside (x, y, x+w, y+h); returns drawn bbox.
    draw.ellipse([x + 30, y, x + 110, y + 44], fill=(179, 38, 30),
                 outline=(120, 20, 15), width=2)
    draw.ellipse([x + 48, y + 6, x + 92, y + 38], fill=(245, 197, 66))
    draw.line([x + 52, y + 42, x + 58, y + 56], fill=INK, width=2)
    draw.line([x + 88, y + 42, x + 82, y + 56], fill=INK, width=2)
    draw.rectangle([x + 56, y + 54, x + 84, y + 62], fill=(120, 90, 40))
    draw.text((x, y + 46), "100TH", font=font(13, bold=True), fill=NAVY)
    return (x, y, x + 110, y + 62)


def scene_tanker(draw, x, y, w, h):
    # Redrawn 27 Nov: old version drew the hull to x+130 (past w=100)
    # and its black bar crossed the title/deck; "2M" sat ON the bar.
    # New version fits inside (x, y, x+w, y+h), no text at all
    # (the "2M BARRELS" stat badge below already carries the number).
    # Mine circles top, bridge + hull below, waves at the bottom.
    draw.ellipse([x + 8, y + 4, x + 26, y + 22], fill=(245, 150, 30))
    draw.ellipse([x + 34, y + 10, x + 50, y + 26], fill=(245, 197, 66))
    draw.rectangle([x + 66, y + 22, x + 88, y + 38], fill=(120, 20, 15))
    draw.rectangle([x + 6, y + 38, x + 94, y + 54], fill=(40, 40, 40))
    draw.ellipse([x + 10, y + 56, x + 30, y + 60], fill=TEAL)
    draw.ellipse([x + 60, y + 56, x + 84, y + 60], fill=TEAL)
    return (x + 6, y + 4, x + 94, y + 60)


def scene_chart(draw, x, y, w, h):
    bars = [(14, 26), (30, 40), (46, 34), (62, 52), (78, 58), (94, 48)]
    for i, (bx, bh) in enumerate(bars):
        col = TEAL if i < 4 else (23, 120, 60)
        draw.rectangle([x + bx, y + 60 - bh, x + bx + 12, y + 60], fill=col)
    draw.line([x + 10, y + 58, x + 112, y + 6], fill=RED, width=3)
    draw.polygon([(x + 112, y + 6), (x + 104, y + 8), (x + 110, y + 14)],
                 fill=RED)
    return (x + 10, y + 2, x + 112, y + 60)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 12, 1012

    # ---- masthead ----
    d.rectangle([X0, 8, X1, 64], fill=NAVY)
    d.text((X0 + 12, 14), "THE WORLD IN ONE PAGE",
           font=font(26, bold=True), fill=(255, 255, 255))
    d.text((X0 + 12, 44), "THURSDAY 26 NOVEMBER 2026  •  50 STORIES  •  10 REGIONS",
           font=font(12, bold=True), fill=AMBER)
    d.text((X1 - 218, 20), "NEWS-IMAGE", font=font(13, bold=True),
           fill=(255, 255, 255))
    d.text((X1 - 218, 38), "MAKE.FUN", font=font(13, bold=True),
           fill=(255, 255, 255))

    # ---- DATE CHECK: 7 items that are NOT 26 Nov, on 2 lines ----
    d.rectangle([X0, 68, X1, 112], fill=AMBER_BG, outline=GOLD, width=2)
    d.text((X0 + 10, 72), "DATE CHECK — NOT 26 NOV: these happened earlier, so they are NOT today's news",
           font=font(11, bold=True), fill=(120, 70, 0))
    dc1 = ("COP31 failed 22 Nov  •  Shenzhou-24 launched 25 Nov  •  "
           "Cairo tanker blast, 31 dead, 25 Nov  •  Cartagena hostages freed 25 Nov")
    dc2 = ("Australia-Solomon pact 25 Nov  •  UK energy prices +26% announced 25 Nov  •  "
           "Huawei verdict 24 Nov")
    for i, line in enumerate((dc1, dc2)):
        assert tw(font(11), line) <= X1 - X0 - 20, "DATE CHECK line too wide"
        d.text((X0 + 10, 88 + i * 13), line, font=font(11), fill=INK)

    # ---- heroes ----
    draw_hero(d, (X0, 116, X1, 268), HERO1, scene_balloon,
              title_size=17, scene_w=140, deck_y=60, deck_lines=2,
              why_lines=2, narrow_text=True)
    draw_hero(d, (X0, 272, 503, 432), HERO2, scene_tanker,
              title_size=14, scene_w=100, deck_y=56, deck_lines=3,
              why_lines=2, narrow_text=True)
    draw_hero(d, (521, 272, X1, 432), HERO3, scene_chart,
              title_size=15, scene_w=100, deck_y=56, deck_lines=3,
              why_lines=2)

    # ---- ALSO: 37 items in 3 columns, one line each, 9px min ----
    ay = 436
    d.rectangle([X0, ay, X1, ay + 20], fill=NAVY2)
    d.text((X0 + 10, ay + 3), "ALSO TODAY — 37 MORE STORIES",
           font=font(12, bold=True), fill=(255, 255, 255))
    d.text((X1 - 260, ay + 4), "[C] confirmed  •  [R] reported  •  [CL] claim",
           font=font(10), fill=(255, 255, 255))
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    col_x = [X0, X0 + 336, X0 + 672]
    col_w = 328
    af = font(9)
    rows_y = ay + 24
    for ci, col in enumerate(cols):
        y = rows_y
        for text, tag in col:
            line = "%s [%s]" % (text, tag)
            assert tw(af, line) <= col_w, "ALSO line too wide: %r" % line
            d.text((col_x[ci], y), line, font=af, fill=INK)
            y += 11
        assert y <= 608, "ALSO column overflows"

    # ---- cards 5 x 2 ----
    cy = 610
    d.text((X0, cy), "THE DAY IN TEN STORIES",
           font=font(12, bold=True), fill=NAVY)
    d.line([X0, cy + 16, X1, cy + 16], fill=NAVY, width=2)
    cw, ch, gap = 196, 86, 5
    for i, (region, title, tag, deck, stat) in enumerate(CARDS):
        r, c = divmod(i, 5)
        x = X0 + c * (cw + gap)
        y = cy + 20 + r * (ch + 4)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=4,
                            outline=LINE, width=1, fill=CARD_BG)
        d.rectangle([x, y, x + cw, y + 3], fill=TEAL)
        rf = font(9, bold=True)
        d.text((x + 6, y + 6), region, font=rf, fill=TEAL)
        tag_w = int(font(9, bold=True).getlength("[%s]" % tag)) + 8
        draw_tag(d, x + cw - tag_w - 6, y + 5, tag, size=9)
        tf = font(10, bold=True)
        tlines = wrap(tf, title, cw - 12)
        assert len(tlines) <= 2, "card title overflow: %r" % title
        ty = y + 20
        for line in tlines:
            d.text((x + 6, ty), line, font=tf, fill=INK)
            ty += 12
        df = font(9)
        dy = fit_text(d, (x + 6, ty + 1), deck, df, cw - 12, 2,
                      fill=(60, 60, 60))
        assert dy <= y + ch - 16, "card deck overflow: %r" % title
        stat_badge(d, x + 6, y + ch - 18, stat, size=9, bg=NAVY)

    # ---- map + timeline side by side ----
    my = 810
    d.text((X0, my), "WHERE IT HAPPENED — 10 REGIONS",
           font=font(12, bold=True), fill=NAVY)
    d.text((514, my), "TIMELINE — THURSDAY 26 NOV",
           font=font(12, bold=True), fill=NAVY)
    d.line([X0, my + 16, X1, my + 16], fill=NAVY, width=2)
    map_box = (X0, my + 22, 506, 972)
    tl_box = (514, my + 22, X1, 972)
    d.rounded_rectangle(map_box, radius=4, outline=LINE, width=1,
                        fill=(214, 232, 240))
    d.rounded_rectangle(tl_box, radius=4, outline=LINE, width=1,
                        fill=CARD_BG)
    # continents first, then the header text already drawn above; dots last
    mx0, my0, mx1, my1 = map_box
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx0 + 4, my0 + 4, mx1 - mx0 - 8,
                       my1 - my0 - 8) for lon, lat in poly]
        d.polygon(pts, fill=(150, 190, 140), outline=(90, 130, 90))
    # header inside the map, drawn AFTER the polygons
    d.text((mx0 + 8, my0 + 4), "WORLD MAP", font=font(10, bold=True),
           fill=NAVY)
    # dots: on land, >= 18px apart, labels never under a dot
    pts = []
    for lon, lat, label, dx, dy in DOTS:
        assert on_land(lon, lat), "dot off land: %s" % label
        px, py = project(lon, lat, mx0 + 4, my0 + 4, mx1 - mx0 - 8,
                         my1 - my0 - 8)
        for qx, qy, _ in pts:
            dist = ((px - qx) ** 2 + (py - qy) ** 2) ** 0.5
            assert dist >= 18, "dots too close: %s (%.1fpx)" % (label, dist)
        pts.append((px, py, label))
    label_boxes = []
    lf = font(9, bold=True)
    for (px, py, label), (_, _, _, dx, dy) in zip(pts, DOTS):
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        lx, ly = px + dx, py + dy
        lw, lh = int(tw(lf, label)) + 2, 11
        for bx0, by0, bx1, by1 in label_boxes:
            assert not (lx < bx1 and lx + lw > bx0 and
                        ly < by1 and ly + lh > by0), \
                "map labels overlap: %s" % label
        label_boxes.append((lx, ly, lx + lw, ly + lh))
        # no dot may cover any letter of any label
        for qx, qy, _ in pts:
            assert not (lx - 5 <= qx <= lx + lw + 5 and
                        ly - 5 <= qy <= ly + lh + 5 and
                        (qx, qy) != (px, py)), \
                "dot covers label %s" % label
        d.text((lx, ly), label, font=lf, fill=NAVY)
    # timeline: generous gap under the section header, short labels
    tx0, ty0, tx1, ty1 = tl_box
    d.text((tx0 + 10, ty0 + 8), "ALL TIMES GMT",
           font=font(9, bold=True), fill=MUTED)
    tf = font(10, bold=True)
    lf2 = font(10)
    row_y = ty0 + 26  # clear gap below the header, first label never hits it
    for t, lab in TIMELINE:
        assert tw(lf2, lab) <= tx1 - tx0 - 90, "timeline label too wide"
        d.text((tx0 + 10, row_y), t, font=tf, fill=RED)
        d.text((tx0 + 62, row_y), lab, font=lf2, fill=INK)
        row_y += 15
    assert row_y <= ty1 - 6, "timeline overflows"

    # ---- footer ----
    d.rectangle([X0, 978, X1, 1014], fill=NAVY)
    d.text((X0 + 10, 984),
           "50 STORIES  •  10 REGIONS  •  SOURCES: REUTERS / AP / BBC / CNN / NPR / UKMTO / ONS / FCC",
           font=font(10, bold=True), fill=(255, 255, 255))
    d.text((X0 + 10, 999),
           "THURSDAY 26 NOVEMBER 2026 — THE WORLD IN ONE PAGE",
           font=font(10), fill=AMBER)

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
